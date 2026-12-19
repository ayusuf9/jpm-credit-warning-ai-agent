"""Point-in-time data access: what was public about one company on one date.

A `PointInTime` object is bound to one company and one as-of date. Every method
refuses anything filed or published after that date, so an agent cannot see the
future whatever it asks for. The agents' tools (agents.py) are thin wrappers
over this class, and the quote check at the bottom is how the system tests that
a passage an agent quotes is really in the filing it cites.
"""
import json
import re
import unicodedata
from datetime import date

from . import credit_market, filings, fundamentals, sec
from .dates import shift
from .settings import CACHE

LOOKBACK_MONTHS = 24  # the agents see filings from the two years before the as-of date
EARLIEST_ASOF = "2019-01-01"  # filing lists are fetched back to 2017

READABLE = ("10-K", "10-Q", "8-K", "10-K/A", "10-Q/A", "8-K/A")  # forms whose text the agents can open
LISTED = READABLE + ("NT 10-K", "NT 10-Q", "25", "25-NSE", "15-12G", "15-12B", "S-1", "S-3", "424B5")

ITEM_8K = {  # what the item codes on a Form 8-K mean
    "1.01": "entry into material agreement", "1.02": "termination of material agreement",
    "1.03": "bankruptcy or receivership", "2.01": "acquisition or disposition of assets",
    "2.02": "results of operations", "2.03": "new direct financial obligation",
    "2.04": "triggering event accelerating an obligation", "2.05": "exit or disposal costs",
    "2.06": "material impairment", "3.01": "delisting notice or listing-rule failure",
    "3.02": "unregistered sale of equity", "3.03": "modification of security holder rights",
    "4.01": "change of auditor", "4.02": "non-reliance on prior financial statements",
    "5.01": "change in control", "5.02": "director or officer departure/appointment",
    "5.03": "charter or bylaw amendment", "5.07": "shareholder vote", "7.01": "Regulation FD disclosure",
    "8.01": "other events", "9.01": "financial statements and exhibits",
}


class LookAheadError(Exception):
    """Raised when something asks for a filing that was not public on the as-of date."""


def load_submissions(cik, asof=None):
    """The company's name, industry and list of filings (every form type), cached on disk.

    A saved copy is reused only if it was fetched on or after `asof`; otherwise it could be
    missing filings made since it was saved.
    """
    path = CACHE / "submissions" / f"{int(cik)}.json"
    if path.exists():
        saved = json.loads(path.read_text())
        fetched = saved.get("fetched") or date.fromtimestamp(path.stat().st_mtime).isoformat()
        if asof is None or fetched >= asof:
            return saved
    sub = sec.get_json(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
    if sub is None:
        raise ValueError(f"The SEC has no company with CIK {cik}.")
    blocks = [sub["filings"]["recent"]]
    for f in sub["filings"].get("files", []):  # older filings are split across extra files
        if f.get("filingTo", "9999") >= "2017-01-01":
            blocks.append(sec.get_json("https://data.sec.gov/submissions/" + f["name"]))
    rows = []
    for b in blocks:
        for i in range(len(b["form"])):
            rows.append({k: b[k][i] for k in ("form", "filingDate", "accessionNumber", "items", "primaryDocument")})
    out = {"cik": int(cik), "name": sub.get("name"), "former_names": [n["name"] for n in sub.get("formerNames", [])],
           "tickers": sub.get("tickers") or [], "sic_desc": sub.get("sicDescription"),
           "filings": sorted(rows, key=lambda r: r["filingDate"]), "fetched": date.today().isoformat()}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out))
    return out


class PointInTime:
    def __init__(self, cik, asof, mask=False):
        self.cik, self.asof, self.mask = int(cik), asof, mask
        self.sub = load_submissions(cik, asof)
        lo = shift(asof, -LOOKBACK_MONTHS)
        self.visible = [f for f in self.sub["filings"] if lo <= f["filingDate"] <= asof and f["form"] in LISTED]
        self._by_acc = {f["accessionNumber"]: f for f in self.visible}
        self._facts = None
        self._text = {}
        self._names, self._tickers = _mask_terms(self.sub)
        self.calls = []  # audit trail of every tool call

    @property
    def label(self):
        """How the company is named to the agents."""
        return "the Company" if self.mask else self.sub["name"]

    @property
    def industry(self):
        return self.sub.get("sic_desc") or "industry not stated"

    # ---- filings -------------------------------------------------------
    def list_filings(self):
        self.calls.append(("list_filings",))
        out = []
        for f in reversed(self.visible[-60:]):
            row = {"accession": f["accessionNumber"], "form": f["form"], "filed": f["filingDate"],
                   "readable": f["form"] in READABLE}
            if f["form"].startswith("8-K") and f["items"]:
                row["items"] = [f"{i} {ITEM_8K.get(i, '')}".strip() for i in f["items"].split(",")]
            out.append(row)
        return out

    def _filing_text(self, accession):
        f = self._by_acc.get(accession)
        if f is None:
            raise LookAheadError(f"{accession} is not a filing visible on {self.asof}. Call list_filings for valid accessions.")
        if f["form"] not in READABLE:
            raise ValueError(f"{f['form']} filings can be listed but not read.")
        if accession not in self._text:
            path = filings.fetch(self.cik, f)
            self._text[accession] = self._m(filings.read(path)) if path else ""
        return self._text[accession]

    def search_filing(self, accession, query, max_passages=5):
        """Passages of one filing, ranked by how many of the query words they contain."""
        self.calls.append(("search_filing", accession, query))
        text = self._filing_text(accession)
        words = [w for w in re.findall(r"[a-z0-9]{3,}", query.lower())]
        if not words:
            return []
        size, step = 1500, 1000
        scored = []
        for start in range(0, max(len(text) - size // 3, 1), step):
            chunk = text[start:start + size]
            low = chunk.lower()
            hits = sum(low.count(w) for w in words)
            distinct = sum(w in low for w in words)
            if distinct:
                scored.append((distinct * 10 + min(hits, 30), start, chunk))
        scored.sort(key=lambda s: (-s[0], s[1]))
        return [{"accession": accession, "offset": s, "text": c} for _, s, c in scored[:max(1, min(max_passages, 8))]]

    def read_filing(self, accession, offset=0, length=6000):
        self.calls.append(("read_filing", accession, offset))
        text = self._filing_text(accession)
        length = max(500, min(length, 12000))
        return {"accession": accession, "offset": offset, "total_chars": len(text), "text": text[offset:offset + length]}

    def quote_exists(self, accession, quote):
        """Was this quote really in the filing? See `match_quote` for what counts as a match."""
        try:
            text = self._filing_text(accession)
        except Exception:
            return False
        return match_quote(quote, text)

    # ---- financial statements -----------------------------------------
    def financials(self, periods=4):
        """Statement data known on the as-of date, and at earlier quarter-ends for the trend."""
        self.calls.append(("financials",))
        if self._facts is None:
            self._facts = fundamentals.load(self.cik)
        out, seen = [], set()
        for back in range(0, 3 * max(1, min(periods, 8)), 3):
            snap = fundamentals.snapshot(self._facts, shift(self.asof, -back))
            key = snap.get("balance_sheet_date")
            if key and key not in seen:
                seen.add(key)
                snap["known_on"] = snap.pop("asof")
                out.append(snap)
        return out

    # ---- market backdrop ----------------------------------------------
    def credit_market(self):
        """Moody's Baa corporate yield minus the 10-year Treasury (percentage points)."""
        self.calls.append(("credit_market",))
        return credit_market.snapshot(self.asof)

    # ---- hiding the company's name (optional) --------------------------
    def _m(self, s):
        if not self.mask or not s:
            return s
        for t in self._names:
            s = re.sub(re.escape(t), "the Company", s, flags=re.I)
        for t in self._tickers:
            s = re.sub(rf"\b{re.escape(t)}\b", "TICKER", s)
        return s


# ---- the quote check ---------------------------------------------------

def _letters_digits(s):
    return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKC", s).lower()).strip()


def match_quote(quote, text, min_chars=15):
    """True if the quote is in the text, ignoring case, spacing and punctuation.

    The quote is split where the model marked an omission ("...", the ellipsis character, or [brackets]).
    Every piece must appear in the text, each after the one before, and the pieces together must hold
    at least `min_chars` letters and digits, so a bare number or a two-word fragment cannot pass.
    """
    # an exact match apart from case and spacing always passes
    squash = lambda t: re.sub(r"\s+", " ", t).strip().lower()
    exact = squash(quote).strip('"\u201c\u201d')
    if len(exact) >= min_chars and exact in squash(text):
        return True
    hay = " " + _letters_digits(text) + " "
    pieces = [p for p in (_letters_digits(x) for x in re.split(r"\.{3,}|\u2026|\[[^\]]*\]", quote)) if p]
    if sum(len(p.replace(" ", "")) for p in pieces) < min_chars:
        return False
    pos = 0
    for p in pieces:
        at = hay.find(" " + p + " ", pos)
        if at < 0:
            return False
        pos = at + len(p) + 1
    return True


# ---- name masking ------------------------------------------------------
# With mask=True the agents are shown "the Company" in place of the firm's name and "TICKER" in
# place of its ticker, to test how much a model leans on recognising the firm.

_WORDS = None


def _is_common_word(w):
    """Ordinary English words are left alone so masking does not garble the text."""
    global _WORDS
    if _WORDS is None:
        try:
            _WORDS = {x.strip().lower() for x in open("/usr/share/dict/words")}
        except OSError:
            _WORDS = set()
    return w.lower() in _WORDS


def _mask_terms(sub):
    """Name fragments to hide when masking: full names, the distinctive lead words, tickers."""
    terms = set()
    for name in [sub["name"]] + sub.get("former_names", []):
        if not name:
            continue
        clean = re.sub(r"\s*/[A-Z]{2,3}/?\s*$", "", name).strip()
        terms.add(clean)
        core = re.sub(r"(?i)[,.]?\s+(inc|corp|corporation|co|company|ltd|llc|lp|l\.p\.|plc|holdings?|group|trust|s\.a\.)\.?$", "", clean)
        core = re.sub(r"(?i)[,.]?\s+(inc|corp|corporation|co|company|ltd|llc|lp|plc|holdings?|group)\.?$", "", core).strip(" ,.")
        if len(core) >= 4:
            terms.add(core)
        first = re.split(r"[\s,]+", core)[0] if core else ""
        if len(first) >= 5 and not _is_common_word(first):
            terms.add(first)
    return sorted(terms, key=len, reverse=True), [t for t in sub.get("tickers", []) if len(t) >= 2]
