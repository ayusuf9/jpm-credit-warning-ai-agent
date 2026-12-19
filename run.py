"""Assess one or more companies for credit distress.

    python run.py AAPL                          a ticker, as of today
    python run.py 1819438 --asof 2026-08-13     an SEC company number (CIK), as of a past date
    python run.py AAPL F GM                     several companies, one after another
    python run.py AAPL --dry-run                fetch the data and show it; no model call, no cost

Each assessment is saved to its own folder under runs/. See README.md for the setup.
"""
import argparse
import sys
from datetime import date

from credit_agent import report, sec, settings
from credit_agent.point_in_time import EARLIEST_ASOF, PointInTime

KEY_HELP = """No working Anthropic API key was found.
Copy .env.example to .env and paste your key after ANTHROPIC_API_KEY=
(how to get a key: https://platform.claude.com/docs/en/get-api-key)."""


def dry_run(pit):
    """Show what the agents would start from, without calling the model."""
    print(f"{pit.sub['name']} (CIK {pit.cik}), {pit.industry}, as of {pit.asof}")
    listing = pit.list_filings()
    print(f"  Filings the agents can see: {len(pit.visible)} in the 24 months before that date")
    for form in ("10-K", "10-Q", "8-K"):
        latest = next((f["filed"] for f in listing if f["form"] == form), "none")
        print(f"    latest {form}: {latest}")
    statements = pit.financials()
    if statements:
        s = statements[0]
        money = lambda v: "not reported" if v is None else f"${v / 1e6:,.1f}m"
        print(f"  Latest balance sheet: {s['balance_sheet_date']}  assets {money(s['assets'])}, "
              f"liabilities {money(s['liabilities'])}, cash {money(s['cash'])}, Z''-score {s['z2']}")
    else:
        print("  No statement data in the SEC's XBRL records on that date")
    try:
        m = pit.credit_market()
        print(f"  Credit spread (Baa less 10-year Treasury) on {m['date']}: {m['spread_pct_points']} percentage points")
    except RuntimeError as e:
        print(f"  Credit spread: not available ({e})")
    print("  Dry run: the model was not called.")


def new_folder(result):
    """runs/<company>_<date>, with _run2, _run3 ... added if that company and date were run before."""
    base = settings.RUNS / report.folder_name(result)
    folder, n = base, 1
    while folder.exists():
        n += 1
        folder = base.with_name(f"{base.name}_run{n}")
    return folder


def is_key_problem(e):
    return type(e).__name__ == "AuthenticationError" or (isinstance(e, TypeError) and "authentication" in str(e))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("companies", nargs="+", metavar="COMPANY", help="a ticker or an SEC company number (CIK)")
    ap.add_argument("--asof", default=date.today().isoformat(), metavar="YYYY-MM-DD",
                    help="assess using only what was public on this date (default: today)")
    ap.add_argument("--hide-name", action="store_true",
                    help="show the model 'the Company' in place of the firm's name and ticker")
    ap.add_argument("--dry-run", action="store_true",
                    help="fetch the data and show a summary without calling the model (costs nothing)")
    args = ap.parse_args()

    try:
        date.fromisoformat(args.asof)
    except ValueError:
        sys.exit(f"--asof must be a date written as YYYY-MM-DD, not {args.asof!r}")
    if not EARLIEST_ASOF <= args.asof <= date.today().isoformat():
        sys.exit(f"--asof must be between {EARLIEST_ASOF} and today")
    try:
        sec.user_agent()
    except RuntimeError as e:
        sys.exit(str(e))

    client, failed = None, 0
    for company in args.companies:
        try:
            cik = sec.find_company(company)
            if args.dry_run:
                dry_run(PointInTime(cik, args.asof, mask=args.hide_name))
                continue
            try:
                import anthropic
                from credit_agent import agents
            except ImportError:
                sys.exit("The anthropic package is not installed. Run: pip install -r requirements.txt")
            client = client or anthropic.Anthropic(max_retries=4)
            print(f"Assessing {company} as of {args.asof} with {settings.MODEL}", flush=True)
            result = agents.assess(cik, args.asof, mask=args.hide_name, client=client,
                                   progress=lambda step: print(f"  {step} ...", flush=True))
            folder = report.save(result, new_folder(result))
            if folder.is_relative_to(settings.ROOT):
                folder = folder.relative_to(settings.ROOT)
            print(report.summary(result))
            print(f"  Saved to {folder}/ (open README.md there first)\n")
        except Exception as e:
            if is_key_problem(e):
                sys.exit(KEY_HELP)
            failed += 1
            print(f"{company}: not assessed. {type(e).__name__}: {e}", file=sys.stderr)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
