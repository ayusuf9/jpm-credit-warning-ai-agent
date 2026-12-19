"""Download a filing's main document from EDGAR and turn it into plain text.

Each filing is downloaded once and kept under cache/filings/<cik>/.
"""
import gzip
import html
import re

from . import sec
from .settings import CACHE


def to_text(raw):
    """Strip the HTML from a filing, keeping paragraph breaks and table cells apart."""
    s = raw.decode("utf-8", errors="replace")
    s = re.sub(r"(?is)<(script|style|ix:header)\b.*?</\1>", " ", s)
    s = re.sub(r"(?i)<br\s*/?>|</(p|div|tr|li|h\d|table)>", "\n", s)
    s = re.sub(r"(?i)</t[dh]>", "\t", s)
    s = re.sub(r"(?s)<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" ?\n ?", "\n", s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def fetch(cik, filing):
    """`filing` is one row of the company's filing list. Returns the path of the cached text, or None."""
    acc = filing["accessionNumber"]
    form = filing["form"].replace("/", "")
    path = CACHE / "filings" / str(cik) / f"{filing['filingDate']}_{form}_{acc}.txt.gz"
    if path.exists():
        return path
    url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{filing['primaryDocument']}"
    raw = sec.get(url)
    if raw is None:
        return None
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as fh:
        fh.write(to_text(raw))
    return path


def read(path):
    with gzip.open(path, "rt") as fh:
        return fh.read()
