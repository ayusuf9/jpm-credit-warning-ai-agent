"""The agentic early-warning system: three specialists and a reviewer.

    filings analyst    reads the text of annual and quarterly reports (search and read tools)
    financial analyst  reads point-in-time statement data
    events analyst     reads the flow of 8-Ks, late-filing and delisting notices, and the credit backdrop
    credit reviewer    weighs the three findings and issues the warning

Each specialist is a model in a tool loop (the Anthropic SDK's tool runner): it
decides which tool to call next, reads the result, and repeats until it is ready
to answer. The tools are local Python functions bound to one company and one
as-of date (see point_in_time.py), so the model cannot reach data from after
that date. The reviewer is a single model call with no tools.

Between the two stages, plain code checks every quote a specialist attributes
to a filing against that filing, and drops the evidence whose quote is not there.
"""
import json

import anthropic
from anthropic import beta_tool

from . import prompts
from .point_in_time import PointInTime
from .settings import EFFORT, MODEL

MAX_TOOL_ROUNDS = 12  # a specialist may go back to its tools at most this many times
# Version of the system as tested in the paper (3: the quote check ignores punctuation and
# accepts quotes shortened with an ellipsis).
SYSTEM_VERSION = 3
# If the primary model declines a request, the API reruns it on a fallback model.
# The model that actually answered is recorded with every finding ("served_by").
BETAS = ["server-side-fallback-2026-07-01"]

SPECIALISTS = ("filings", "financials", "events")


# ---- tools -------------------------------------------------------------

def make_tools(pit, role, trace):
    """The tools one specialist may call, bound to one company and date.

    The text under each function name is what the model reads to decide when to use the tool.
    Every call and what it returned is appended to `trace`. Errors go back to the model as text.
    """

    def call(name, args, fn):
        try:
            out = json.dumps(fn())
        except Exception as e:  # includes LookAheadError: a request for something not yet public
            out = f"Error: {e}"
        trace.append({"tool": name, "input": args, "output": out})
        return out

    @beta_tool
    def list_filings() -> str:
        """List the company's SEC filings from the past 24 months that were public on the as-of date, newest first.
        Returns accession number, form type, filing date and, for 8-Ks, the item codes with their meaning."""
        return call("list_filings", {}, pit.list_filings)

    @beta_tool
    def search_filing(accession: str, query: str) -> str:
        """Search inside one 10-K, 10-Q or 8-K and return the passages that best match the query words.

        Args:
            accession: Accession number from list_filings.
            query: Words to look for, e.g. "substantial doubt going concern covenant waiver".
        """
        return call("search_filing", {"accession": accession, "query": query},
                    lambda: pit.search_filing(accession, query))

    @beta_tool
    def read_filing(accession: str, offset: int = 0) -> str:
        """Read 6,000 characters of a filing starting at a character offset, to see the context around a passage.

        Args:
            accession: Accession number from list_filings.
            offset: Character position to start from (search results give offsets).
        """
        return call("read_filing", {"accession": accession, "offset": offset},
                    lambda: pit.read_filing(accession, offset))

    @beta_tool
    def get_financials() -> str:
        """Financial statement data as known on the as-of date and at earlier quarter-ends: assets, liabilities,
        current assets and liabilities, equity, cash, annual operating income, net income, revenue, interest expense,
        operating cash flow and the Altman Z''-score. Amounts are US dollars."""
        return call("get_financials", {}, pit.financials)

    @beta_tool
    def get_credit_market() -> str:
        """The investment-grade corporate credit spread on the as-of date (Moody's Baa yield minus the 10-year
        Treasury), its 3- and 12-month change and its percentile against the prior ten years."""
        return call("get_credit_market", {}, pit.credit_market)

    return {
        "filings": [list_filings, search_filing, read_filing],
        "financials": [get_financials],
        "events": [list_filings, search_filing, read_filing, get_credit_market],
    }[role]


# ---- what each model call is told ---------------------------------------

def specialist_system(pit, role):
    context = prompts.CONTEXT.format(asof=pit.asof, label=pit.label, industry=pit.industry)
    return context + "\n\n" + prompts.ROLES[role] + "\n\n" + prompts.FINISH


def reviewer_system(pit):
    context = prompts.CONTEXT.format(asof=pit.asof, label=pit.label, industry=pit.industry)
    return context + "\n\n" + prompts.REVIEWER


def first_message(pit):
    return f"Assess {pit.label} as of {pit.asof}."


# ---- the two stages ------------------------------------------------------

def run_specialist(client, pit, role, usage):
    """Run one specialist to its finding. Returns (finding, everything the model was shown)."""
    trace = []
    system, first, tools = specialist_system(pit, role), first_message(pit), make_tools(pit, role, trace)
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=16000,
        max_iterations=MAX_TOOL_ROUNDS,
        betas=BETAS,
        fallbacks="default",
        cache_control={"type": "ephemeral"},
        output_config={"effort": EFFORT, "format": {"type": "json_schema", "schema": prompts.FINDING_SCHEMA}},
        system=system,
        tools=tools,
        messages=[{"role": "user", "content": first}],
    )
    last = None
    for msg in runner:  # one message per turn of the loop; the last one holds the finding
        last = msg
        _add(usage, _usage(msg))
    finding = _final_json(last)
    check_quotes(pit, finding)
    finding["served_by"] = last.model
    return finding, specialist_context(role, system, tools, first, trace, finding)


def specialist_context(role, system, tools, first, trace, finding):
    return {"role": role, "system": system, "tools": [t.to_dict() for t in tools],
            "first_message": first, "tool_calls": trace, "finding": finding}


def check_quotes(pit, finding):
    """Mark each piece of evidence: was the quoted text found in the filing it cites?

    True or False for a quote from a filing; None for a figure from the data tools, which has no text to match.
    """
    for ev in finding["evidence"]:
        if ev["source"] in ("financials", "market", "filing_list"):
            ev["quote_verified"] = None
        else:
            ev["quote_verified"] = pit.quote_exists(ev["source"], ev["quote"])


def evidence_for_review(findings):
    """The findings as the reviewer sees them: evidence whose quote failed the check is removed."""
    out = {}
    for role, f in findings.items():
        kept = [e for e in f["evidence"] if e["quote_verified"] is not False]
        out[role] = {**f, "evidence": kept, "evidence_removed_unverified": len(f["evidence"]) - len(kept)}
    return out


def run_reviewer(client, pit, for_review, usage):
    """One model call, no tools. Returns (warning, everything the model was shown)."""
    system, message = reviewer_system(pit), json.dumps(for_review, indent=1)
    msg = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=BETAS,
        fallbacks="default",
        output_config={"effort": EFFORT, "format": {"type": "json_schema", "schema": prompts.WARNING_SCHEMA}},
        system=system,
        messages=[{"role": "user", "content": message}],
    )
    _add(usage, _usage(msg))
    warning = _final_json(msg)
    warning["served_by"] = msg.model
    return warning, {"system": system, "message": message, "warning": warning}


def assess(cik, asof, mask=False, client=None, progress=None):
    """Run the whole system for one company on one date. Returns a JSON-serialisable record.

    `cik` is the SEC's company number, `asof` a date as YYYY-MM-DD. With `mask=True` the model is shown
    "the Company" in place of the firm's name. `progress`, if given, is called with the name of each step.
    """
    client = client or anthropic.Anthropic(max_retries=4)
    step = progress or (lambda name: None)
    pit = PointInTime(cik, asof, mask=mask)
    usage, findings, contexts = {}, {}, {}
    for role in SPECIALISTS:
        step({"financials": "financial analyst"}.get(role, f"{role} analyst"))
        findings[role], contexts[role] = run_specialist(client, pit, role, usage)
    for_review = evidence_for_review(findings)
    step("credit reviewer")
    warning, contexts["reviewer"] = run_reviewer(client, pit, for_review, usage)
    return build_record(pit, findings, for_review, warning, usage, contexts)


def build_record(pit, findings, for_review, warning, usage, contexts):
    quotes = [e["quote_verified"] for f in findings.values() for e in f["evidence"] if e["quote_verified"] is not None]
    return {
        "company": pit.sub["name"], "cik": pit.cik, "asof": pit.asof, "industry": pit.industry,
        "model": MODEL, "effort": EFFORT, "system_version": SYSTEM_VERSION, "name_hidden": pit.mask,
        "warning": warning, "findings": findings, "reviewer_input": for_review,
        "quotes_checked": len(quotes), "quotes_verified": sum(quotes),
        "tool_calls": [list(c) for c in pit.calls], "usage": usage,
        "contexts": contexts,
    }


# ---- helpers -------------------------------------------------------------

def _usage(msg):
    u = msg.usage
    return {"input": u.input_tokens or 0, "output": u.output_tokens or 0,
            "cache_read": getattr(u, "cache_read_input_tokens", 0) or 0,
            "cache_write": getattr(u, "cache_creation_input_tokens", 0) or 0}


def _add(total, u):
    for k, v in u.items():
        total[k] = total.get(k, 0) + v


def _final_json(msg):
    if msg.stop_reason == "refusal":
        raise RuntimeError(f"model declined: {getattr(msg.stop_details, 'category', None)}")
    if msg.stop_reason == "max_tokens":
        raise RuntimeError("output was cut off at max_tokens")
    text = next((b.text for b in msg.content if b.type == "text"), None)
    if text is None:
        raise RuntimeError(f"no final answer (stop_reason={msg.stop_reason})")
    return json.loads(text)
