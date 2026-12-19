# Agentic credit early warning

This is the code behind a tutorial paper on agentic AI for corporate credit early warning. It reads a US-listed company's SEC filings for signs of credit distress and returns a warning with the evidence behind it.

Three specialist "analysts" (filings, financials, events) each work through the public record with their own tools. Plain code then checks that every passage they quote is really in the filing they cite. A reviewer weighs the three findings into one warning: a level from 0 (none) to 4 (failure likely), a probability of bankruptcy within twelve months, the decisive evidence, and questions for a human analyst.

The system uses public data only (SEC EDGAR and FRED) and Claude Sonnet 5.5 through the Anthropic API. It can assess a company as of any date since 2019, because its tools refuse anything published after the date you give.

## Set up

1. With Python 3.10 or later, install the one dependency:

   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to a new file called `.env`:

   ```bash
   cp .env.example .env
   ```

3. Open `.env` and fill in two lines:

   - `ANTHROPIC_API_KEY=` followed by your Anthropic API key. This is where the key goes ([how to get one](https://platform.claude.com/docs/en/get-api-key)).
   - `SEC_USER_AGENT=` followed by your name and e-mail. The SEC asks every script that reads EDGAR to say who is running it.

   `.env` is listed in `.gitignore`, so your key stays on your computer and is not published with the code.

## Run

Check the setup first. This fetches the data for one company and prints a summary without calling the model, so it costs nothing:

```bash
python run.py AAPL --dry-run
```

Then assess a company as of today, by ticker:

```bash
python run.py AAPL
```

Other ways to call it:

```bash
python run.py 1819438 --asof 2026-08-13    # by SEC company number (CIK), as of a past date
python run.py AAPL F GM                    # several companies, one after another
python run.py --help                       # all options
```

Use the SEC company number for firms that no longer have a ticker, such as delisted or bankrupt ones. In our test in November 2026, one assessment cost about 9 cents at list prices.

## What you get

Each assessment is saved in its own folder under `runs/`:

- `README.md`: the warning, its rationale and the questions for a human analyst.
- `1_filings_analyst.md`, `2_financial_analyst.md`, `3_events_analyst.md`: everything each specialist was given (its instructions, its tools, every tool call and what came back) and the finding it returned.
- `4_credit_reviewer.md`: the three findings as the reviewer saw them, and the warning it returned.
- `context.json` and `result.json`: the same material for use in code.

## Three worked examples

[`examples/`](examples) holds three assessments from the test behind the paper, in exactly this format. They are one matched group from that test, all assessed as of 13 August 2026: a firm that went bankrupt three months later, and the two surviving firms it was matched to.

| Example | Warning | What happened next |
|---|---|---|
| [ESS Tech, Inc.](examples/ess_tech_inc_2026-08-13) | 4 (failure likely), probability 0.72 | Filed for Chapter 7 bankruptcy on 13 November 2026 |
| [AmpliTech Group, Inc.](examples/amplitech_group_inc_2026-08-13) | 0 (none), probability 0.02 | No bankruptcy reported as of 18 December 2026 |
| [Nuburu, Inc.](examples/nuburu_inc_2026-08-13) | 4 (failure likely), probability 0.55 | No bankruptcy reported as of 18 December 2026 |

The third example is a firm the system flagged that had not failed by that date. A warning is a reason for a person to look at the evidence, not a forecast.

## How the code is organised

| File | What it holds |
|---|---|
| `run.py` | The command line |
| `credit_agent/agents.py` | The system: the tools, the three specialists, the quote check and the reviewer |
| `credit_agent/prompts.py` | The instructions each model call is given, and the format of its answer |
| `credit_agent/point_in_time.py` | What was public about a company on a date; the quote check |
| `credit_agent/sec.py`, `filings.py`, `fundamentals.py` | SEC EDGAR: company lookup, filing text, statement data and the Altman Z''-score |
| `credit_agent/credit_market.py` | Credit spreads from FRED |
| `credit_agent/report.py` | Saves an assessment as the files listed above |
| `credit_agent/settings.py` | Reads `.env`; the model and the folders used |

## Notes

- This is research code, not investment advice.
- The model's answers vary from run to run, so the same company and date can give a different warning level.
- The credit-spread series comes from FRED. It is Moody's copyrighted data, so it is not included here and the program downloads it on first use. FRED sometimes refuses downloads by a script. If that happens the program tells you how to save the file by hand, and until then it runs without the credit-market backdrop.
- Downloaded filings are kept in `cache/` and your results in `runs/`. Both folders are left out of the repository.
