"""Save one assessment as files a person can read, and print a short summary.

Each assessment gets its own folder:

    README.md               the warning, in brief
    1_filings_analyst.md    what the filings analyst was given, step by step, and what it answered
    2_financial_analyst.md  the same for the financial analyst
    3_events_analyst.md     the same for the events analyst
    4_credit_reviewer.md    what the reviewer was given and the warning it returned
    context.json            everything in files 1 to 4, exactly as sent to the model
    result.json             the findings and the warning, for use in code
"""
import json
import re
import textwrap
from pathlib import Path

from .prompts import WARNING_LEVELS

WIDTH = 100  # long lines are wrapped to this width in the .md files
STEPS = [("filings", "1_filings_analyst.md", "Filings analyst"),
         ("financials", "2_financial_analyst.md", "Financial analyst"),
         ("events", "3_events_analyst.md", "Events analyst")]
REVIEWER_FILE = "4_credit_reviewer.md"
CHECK = {True: "quote found in the filing",
         False: "quote not found in the filing, so removed before the review",
         None: "a figure from the data tools, so there is no text to match"}


# ---- small text helpers ---------------------------------------------------

def wrap(text, first="", rest=None):
    """Wrap long lines for reading. `first` and `rest` are the indents of the first and later lines."""
    rest = first if rest is None else rest
    out = []
    for n, line in enumerate(str(text).splitlines() or [""]):
        lead = first if n == 0 else rest
        if not line.strip():
            out.append("")
        elif len(lead) + len(line) <= WIDTH:
            out.append(lead + line)
        else:
            out.extend(textwrap.wrap(line, width=WIDTH, initial_indent=lead, subsequent_indent=rest,
                                     break_long_words=False, break_on_hyphens=False,
                                     expand_tabs=False, replace_whitespace=False))
    return "\n".join(out)


def fence(text, lang="text"):
    """A fenced block, so nothing in the text is read as Markdown."""
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    ticks = "`" * max(3, longest + 1)
    return f"{ticks}{lang}\n{text}\n{ticks}"


def folder_name(result):
    slug = re.sub(r"[^a-z0-9]+", "_", result["company"].lower()).strip("_")
    return f"{slug}_{result['asof']}"


def level_text(warning):
    return f"{warning['warning_level']} of 4 ({WARNING_LEVELS[warning['warning_level']]})"


# ---- how findings, warnings and tool results are laid out -------------------

def finding_text(finding, raw_flags=False):
    lines = [f"RISK LEVEL: {finding['risk_level']}", "", "SUMMARY", wrap(finding["summary"]), "", "EVIDENCE"]
    for i, e in enumerate(finding["evidence"], 1):
        flag = e.get("quote_verified")
        note = f"quote_verified: {json.dumps(flag)}" if raw_flags else CHECK[flag]
        lines += [wrap(f"{i}. Source: {e['source']} ({note})", rest="   "),
                  wrap("Quote: " + e["quote"], first="   "),
                  wrap("Why it matters: " + e["why_it_matters"], first="   "), ""]
    if not finding["evidence"]:
        lines += ["(none)", ""]
    lines.append("DATA GAPS")
    lines += [wrap("- " + g, rest="  ") for g in finding["data_gaps"]] or ["(none)"]
    if "evidence_removed_unverified" in finding:
        lines += ["", f"EVIDENCE REMOVED BY THE QUOTE CHECK: {finding['evidence_removed_unverified']}"]
    return "\n".join(lines)


def warning_text(warning):
    lines = [f"WARNING LEVEL: {level_text(warning)}",
             f"PROBABILITY OF BANKRUPTCY WITHIN 12 MONTHS: {warning['prob_bankruptcy_12m']}",
             "", "RATIONALE", wrap(warning["rationale"]), "", "DECISIVE EVIDENCE"]
    lines += [wrap("- " + x, rest="  ") for x in warning["decisive_evidence"]] or ["(none)"]
    lines += ["", "DISAGREEMENTS BETWEEN THE SPECIALISTS", wrap(warning["disagreements"] or "(none)"),
              "", "QUESTIONS FOR A HUMAN ANALYST"]
    lines += [wrap("- " + x, rest="  ") for x in warning["questions_for_human_analyst"]] or ["(none)"]
    return "\n".join(lines)


def tools_text(tools):
    """The tool descriptions the model reads, one tool after another."""
    out = []
    for t in tools:
        params = t["input_schema"].get("properties", {})
        out.append(f"{t['name']}({', '.join(params)})")
        out.append(wrap(" ".join(t["description"].split()), first="    "))
        for name, p in params.items():
            out.append(wrap(f"{name}: {p.get('description', '')}", first="      ", rest="        "))
        out.append("")
    return "\n".join(out).rstrip()


def tool_result(call):
    """One tool result as Markdown. It was sent to the model as a JSON string."""
    output = call["output"]
    if output.startswith("Error:"):
        return "The tool returned an error, which the model saw as text:\n\n" + fence(wrap(output))
    data = json.loads(output)
    tool = call["tool"]
    if tool == "list_filings":
        rows = ",\n".join(" " + json.dumps(r) for r in data)
        return f"Returned {len(data)} filings, newest first.\n\n" + fence("[\n" + rows + "\n]", "json")
    if tool == "search_filing":
        if not data:
            return "Returned no passages."
        parts = [f"Returned {len(data)} passages, best match first."]
        for i, p in enumerate(data, 1):
            parts.append(f"Passage {i} of {len(data)}, starting at character {p['offset']:,}:\n\n" + fence(wrap(p["text"])))
        return "\n\n".join(parts)
    if tool == "read_filing":
        end = data["offset"] + len(data["text"])
        return (f"Characters {data['offset']:,} to {end:,} of {data['total_chars']:,}:\n\n" + fence(wrap(data["text"])))
    return fence(json.dumps(data, indent=1), "json")


def call_text(call):
    args = ", ".join(f"{k}={json.dumps(v)}" for k, v in call["input"].items())
    return f"{call['tool']}({args})"


# ---- the files --------------------------------------------------------------

def specialist_page(result, role, title):
    ctx = result["contexts"][role]
    finding, calls = ctx["finding"], ctx["tool_calls"]
    checked = [(i, e["quote_verified"]) for i, e in enumerate(finding["evidence"], 1) if e.get("quote_verified") is not None]
    missing = [str(i) for i, ok in checked if not ok]
    if not checked:
        check = "This finding quotes no filing text, so there was nothing to check."
    else:
        check = (f"Plain code then looked for each quote in the filing it cites: "
                 f"{len(checked) - len(missing)} of {len(checked)} were found.")
        if missing:
            check += (f" Evidence item {', '.join(missing)} was not found and was removed before the reviewer "
                      "saw this finding.")
    page = [
        f"# {title}: {result['company']} as of {result['asof']}",
        "One of the three specialists. This page shows, in order, everything the model was given in this step "
        "and what it answered. Tool results were sent to the model as JSON; filing text is laid out here as "
        "plain text with long lines wrapped.",
        f"- Model: `{result['model']}`, reasoning effort `{result['effort']}`, answered by `{finding.get('served_by', result['model'])}`\n"
        f"- Tool calls made: {len(calls)}",
        "## 1. System prompt", fence(wrap(ctx["system"])),
        "## 2. Tools the model could call", fence(tools_text(ctx["tools"])),
        "## 3. First message", fence(wrap(ctx["first_message"])),
        "## 4. Tool calls, in the order the model made them",
    ]
    if not calls:
        page.append("The model answered without calling a tool.")
    for i, call in enumerate(calls, 1):
        page += [f"### Call {i} of {len(calls)}: `{call_text(call)}`", tool_result(call)]
    page += ["## 5. The model's answer: its finding", fence(finding_text(finding)), "## 6. Quote check", check]
    return "\n\n".join(page) + "\n"


def reviewer_page(result):
    ctx = result["contexts"]["reviewer"]
    page = [
        f"# Credit reviewer: {result['company']} as of {result['asof']}",
        "The last step. The reviewer has no tools: it is given the three findings and returns the warning.",
        f"- Model: `{result['model']}`, reasoning effort `{result['effort']}`, answered by `{ctx['warning'].get('served_by', result['model'])}`",
        "## 1. System prompt", fence(wrap(ctx["system"])),
        "## 2. Message: the three findings after the quote check",
        "The message is one JSON object (kept exactly in `context.json`). It is laid out here for reading.",
    ]
    for role, _, title in STEPS:
        page += [f"### {title}", fence(finding_text(json.loads(ctx["message"])[role], raw_flags=True))]
    page += ["## 3. The model's answer: the warning", fence(warning_text(ctx["warning"]))]
    return "\n\n".join(page) + "\n"


def summary_page(result, note=None):
    w, u = result["warning"], result["usage"]
    page = [
        f"# {result['company']}: credit warning as of {result['asof']}",
        f"- Warning level: **{level_text(w)}**\n"
        f"- Probability of bankruptcy within 12 months, as the model put it: **{w['prob_bankruptcy_12m']}**\n"
        f"- Industry: {result['industry']}\n"
        f"- Model: `{result['model']}`, reasoning effort `{result['effort']}`"
        + (" (company name hidden from the model)" if result.get("name_hidden") else "") + "\n"
        f"- Quotes found in the filings they cite: {result['quotes_verified']} of {result['quotes_checked']} checked\n"
        f"- Tool calls: {len(result['tool_calls'])}\n"
        f"- Tokens: {u.get('input', 0):,} input, {u.get('output', 0):,} output, "
        f"{u.get('cache_read', 0):,} read from cache, {u.get('cache_write', 0):,} written to cache",
    ]
    if note:
        page.append(note)
    page += [
        "## Rationale", fence(wrap(w["rationale"])),
        "## Decisive evidence", fence("\n".join(wrap("- " + x, rest="  ") for x in w["decisive_evidence"]) or "(none)"),
        "## Disagreements between the specialists", fence(wrap(w["disagreements"] or "(none)")),
        "## Questions for a human analyst",
        fence("\n".join(wrap("- " + x, rest="  ") for x in w["questions_for_human_analyst"]) or "(none)"),
        "## Files in this folder",
        "\n".join(f"- [`{name}`]({name}): what the {title.lower()} was given, step by step, and what it answered"
                  for _, name, title in STEPS)
        + f"\n- [`{REVIEWER_FILE}`]({REVIEWER_FILE}): what the reviewer was given and the warning it returned\n"
        "- [`context.json`](context.json): everything in the four pages above, exactly as sent to the model\n"
        "- [`result.json`](result.json): the findings and the warning, for use in code",
    ]
    return "\n\n".join(page) + "\n"


def save(result, folder, note=None):
    """Write the files for one assessment into `folder` and return it."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for role, name, title in STEPS:
        (folder / name).write_text(specialist_page(result, role, title))
    (folder / REVIEWER_FILE).write_text(reviewer_page(result))
    (folder / "README.md").write_text(summary_page(result, note))
    (folder / "context.json").write_text(json.dumps(result["contexts"], indent=1) + "\n")
    slim = {k: v for k, v in result.items() if k != "contexts"}
    (folder / "result.json").write_text(json.dumps(slim, indent=1) + "\n")
    return folder


def summary(result):
    """A few lines for the terminal."""
    w = result["warning"]
    return "\n".join([
        f"{result['company']} as of {result['asof']}",
        f"  Warning level {level_text(w)}",
        f"  Probability of bankruptcy within 12 months: {w['prob_bankruptcy_12m']}",
        f"  Quotes found in the filings they cite: {result['quotes_verified']} of {result['quotes_checked']} checked",
        wrap("Rationale: " + w["rationale"], first="  "),
    ])
