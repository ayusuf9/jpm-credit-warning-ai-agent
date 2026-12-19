"""Agentic credit early warning: three specialist readers and a reviewer over a company's SEC filings.

    settings.py        keys (.env), model, folders
    prompts.py         the instructions each model call is given and the answer format
    agents.py          the system: tools, specialists, quote check, reviewer
    point_in_time.py   what was public about a company on a date; the quote check
    sec.py             SEC EDGAR client
    filings.py         filing text
    fundamentals.py    statement data and the Altman Z''-score
    credit_market.py   credit spreads from FRED
    report.py          saves an assessment as readable files
"""
from . import settings  # noqa: F401  (reads .env before anything else needs it)
