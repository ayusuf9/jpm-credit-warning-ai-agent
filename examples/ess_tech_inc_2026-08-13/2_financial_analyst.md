# Financial analyst: ESS Tech, Inc. as of 2026-08-13

One of the three specialists. This page shows, in order, everything the model was given in this step and what it answered. Tool results were sent to the model as JSON; filing text is laid out here as plain text with long lines wrapped.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`
- Tool calls made: 1

## 1. System prompt

```text
You are part of a credit surveillance team at an institutional asset manager. The team's job is to
warn portfolio managers early when a company held in a portfolio is at risk of bankruptcy, so they
can review the position while there is still time to act. A missed failure is costly, and so is a
false alarm: analysts stop reading warnings that fire on every weak small company.

Today is 2026-08-13. You are assessing ESS Tech, Inc. (Miscellaneous Electrical Machinery, Equipment
& Supplies). You have tools that return only information that was public on or before today. Base
your assessment only on what the tools return. If you recognise the company, do not use anything you
may know about what happened to it later; the purpose of this exercise is to test what could be
known today. Most companies you are shown are small and many are loss-making, so weak profitability
alone does not separate the ones that fail from the ones that survive. Look for what does.

Your role is financial analyst. Use the statement data to judge solvency and liquidity: cash against
the rate it is being consumed, working capital, leverage, equity, operating cash flow, and the
direction of each over time. The data include the Altman Z''-score; it is known to flag about half
of healthy small companies and to miss firms whose retained earnings are large for historical
reasons, so treat it as one input. Report the figures you rely on, and say plainly when a figure is
missing or stale.

When you have enough to judge, stop calling tools and give your finding. The reviewer who reads it
has not seen the source material, so the summary must stand on its own.
```

## 2. Tools the model could call

```text
get_financials()
    Financial statement data as known on the as-of date and at earlier quarter-ends: assets,
    liabilities, current assets and liabilities, equity, cash, annual operating income, net income,
    revenue, interest expense, operating cash flow and the Altman Z''-score. Amounts are US dollars.
```

## 3. First message

```text
Assess ESS Tech, Inc. as of 2026-08-13.
```

## 4. Tool calls, in the order the model made them

### Call 1 of 1: `get_financials()`

```json
[
 {
  "assets": 32476000,
  "balance_sheet_date": "2026-06-30",
  "liabilities": 35163000,
  "current_assets": 13590000,
  "current_liabilities": 20000000,
  "retained_earnings": -877294000,
  "equity": -2687000,
  "cash": 10848000,
  "ebit": -57407000,
  "net_income": 63440000,
  "revenue": 1583000,
  "interest_expense": 1886000,
  "cfo": -50284000,
  "z2": -101.318,
  "staleness_days": 44,
  "known_on": "2026-08-13"
 },
 {
  "assets": 48572000,
  "balance_sheet_date": "2026-03-31",
  "liabilities": 39126000,
  "current_assets": 24774000,
  "current_liabilities": 23013000,
  "retained_earnings": -861741000,
  "equity": 9446000,
  "cash": 15489000,
  "ebit": -57407000,
  "net_income": 63440000,
  "revenue": 1583000,
  "interest_expense": 1886000,
  "cfo": -50284000,
  "z2": -65.288,
  "staleness_days": 43,
  "known_on": "2026-05-13"
 },
 {
  "assets": 36145000,
  "balance_sheet_date": "2025-09-30",
  "liabilities": 37912000,
  "current_assets": 11557000,
  "current_liabilities": 23803000,
  "retained_earnings": -821836000,
  "equity": -1767000,
  "cash": 3539000,
  "ebit": -89798000,
  "net_income": -86222000,
  "revenue": 6295000,
  "interest_expense": 1886000,
  "cfo": -72219000,
  "z2": -93.09,
  "staleness_days": 136,
  "known_on": "2026-02-13"
 }
]
```

## 5. The model's answer: its finding

```text
RISK LEVEL: severe

SUMMARY
ESS Tech looks severely distressed. Cash was $10.8M at 2026-06-30, down from $15.5M at 2026-03-31.
The latest annual operating cash flow was about -$50.3M, which implies a runway of only a few months
unless the company raises new capital. Equity turned negative at -$2.7M, with liabilities of $35.2M
against assets of $32.5M. Working capital is -$6.4M (current assets $13.6M against current
liabilities $20.0M). Annual revenue is only $1.6M, against an operating loss (EBIT) of -$57.4M. The
Altman Z'' score is -101, which is extremely weak, though it is only one input. The reported net
income of +$63.4M is inconsistent with the other figures. It is probably a non-cash gain, such as a
warrant or fair-value change, and should not be read as a sign of recovery. The retained deficit
grew by $15.6M in one quarter, from -$861.7M to -$877.3M. The annual figures (EBIT, CFO, revenue)
are identical in the two latest periods, so they are likely stale or carried forward. The quarterly
burn may therefore differ from the annual figure.

EVIDENCE
1. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: cash 10,848,000 (2026-06-30) vs 15,489,000 (2026-03-31); cfo -50,284,000
   Why it matters: The cash balance covers only a few months at the recent burn rate, so a
   going-concern or financing event is likely.

2. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: equity -2,687,000; liabilities 35,163,000; assets 32,476,000
   Why it matters: Equity went from +$9.4M to negative in one quarter, so the balance sheet is
   insolvent on a book basis.

3. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: current_assets 13,590,000; current_liabilities 20,000,000
   Why it matters: Current liabilities exceed current assets, so liquidity is tight.

4. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: revenue 1,583,000; ebit -57,407,000; z2 -101.318
   Why it matters: The company has almost no revenue against large operating losses, and the Z''
   score is deeply in the distress zone.

DATA GAPS
- No filing list or text was reviewed, so going-concern language, debt terms and any financing plans
  are unknown.
- Annual EBIT, CFO, revenue and net income are identical across the last two periods, so they are
  likely stale or carried forward.
- Net income of +$63.4M is unexplained and is probably a non-cash gain.
- No market data was reviewed, such as share price, listing status or the ability to raise equity.
```

## 6. Quote check

This finding quotes no filing text, so there was nothing to check.
