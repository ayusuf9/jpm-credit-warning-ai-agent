# Financial analyst: AmpliTech Group, Inc. as of 2026-08-13

One of the three specialists. This page shows, in order, everything the model was given in this step and what it answered. Tool results were sent to the model as JSON; filing text is laid out here as plain text with long lines wrapped.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`
- Tool calls made: 1

## 1. System prompt

```text
You are part of a credit surveillance team at an institutional asset manager. The team's job is to
warn portfolio managers early when a company held in a portfolio is at risk of bankruptcy, so they
can review the position while there is still time to act. A missed failure is costly, and so is a
false alarm: analysts stop reading warnings that fire on every weak small company.

Today is 2026-08-13. You are assessing AmpliTech Group, Inc. (Communications Equipment, NEC). You
have tools that return only information that was public on or before today. Base your assessment
only on what the tools return. If you recognise the company, do not use anything you may know about
what happened to it later; the purpose of this exercise is to test what could be known today. Most
companies you are shown are small and many are loss-making, so weak profitability alone does not
separate the ones that fail from the ones that survive. Look for what does.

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
Assess AmpliTech Group, Inc. as of 2026-08-13.
```

## 4. Tool calls, in the order the model made them

### Call 1 of 1: `get_financials()`

```json
[
 {
  "assets": 58508754,
  "balance_sheet_date": "2026-06-30",
  "liabilities": 11754872,
  "current_assets": 31249341,
  "current_liabilities": 8317161,
  "retained_earnings": -32629501,
  "equity": 46753882,
  "cash": 8892838,
  "ebit": -7319904,
  "net_income": -7007155,
  "revenue": 25195930,
  "interest_expense": 13013,
  "cfo": -8683707,
  "z2": 4.089,
  "staleness_days": 44,
  "known_on": "2026-08-13"
 },
 {
  "assets": 59743739,
  "balance_sheet_date": "2026-03-31",
  "liabilities": 11383029,
  "current_assets": 33186922,
  "current_liabilities": 7805284,
  "retained_earnings": -29540989,
  "equity": 48360710,
  "cash": 11807881,
  "ebit": -7319904,
  "net_income": -7007155,
  "revenue": 25195930,
  "interest_expense": 13013,
  "cfo": -8683707,
  "z2": 4.813,
  "staleness_days": 43,
  "known_on": "2026-05-13"
 },
 {
  "assets": 47239387,
  "balance_sheet_date": "2025-09-30",
  "liabilities": 11420772,
  "current_assets": 21604641,
  "current_liabilities": 7587000,
  "retained_earnings": -24812646,
  "equity": 35818615,
  "cash": 8387194,
  "ebit": -8429987,
  "net_income": -11242404,
  "revenue": 9508372,
  "interest_expense": 13013,
  "cfo": -5295714,
  "z2": 2.328,
  "staleness_days": 136,
  "known_on": "2026-02-13"
 },
 {
  "assets": 48643670,
  "balance_sheet_date": "2025-06-30",
  "liabilities": 12831136,
  "current_assets": 25028665,
  "current_liabilities": 8864955,
  "retained_earnings": -24624273,
  "equity": 35812534,
  "cash": 11057755,
  "ebit": -8429987,
  "net_income": -11242404,
  "revenue": 9508372,
  "interest_expense": 13013,
  "cfo": -5295714,
  "z2": 2.296,
  "staleness_days": 136,
  "known_on": "2025-11-13"
 }
]
```

## 5. The model's answer: its finding

```text
RISK LEVEL: moderate

SUMMARY
AmpliTech's solvency looks adequate, but it is burning cash. At 2026-06-30 it had cash of $8.9M,
total liabilities of $11.8M against assets of $58.5M, and equity of $46.8M. The current ratio was
3.8 (current assets $31.2M against current liabilities $8.3M). Interest expense is negligible at
about $13K, so debt is not a concern. Cash fell from $11.8M at 2026-03-31, a drop of about $2.9M in
one quarter. The latest annual figures show operating cash flow of -$8.7M and net income of -$7.0M
on revenue of $25.2M, so cash alone covers roughly 12 months at the annual burn rate. Revenue grew
from $9.5M to $25.2M, and the loss narrowed from -$11.2M to -$7.0M. Equity rose from $35.8M to
$46.8M, which suggests new capital was raised, so it has been able to access equity markets. The
Altman Z'' score is 4.09, in the safe zone, though it is a weak signal for a small company. The main
risk is that continued burn will force another raise. Much of the current assets (about $22M beyond
cash) is probably receivables and inventory, and their quality is unverified.

EVIDENCE
1. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: cash 8,892,838 (2026-06-30) vs 11,807,881 (2026-03-31); cfo -8,683,707
   Why it matters: Cash is falling by about $2.9M a quarter, which gives roughly a year of runway
   without new funding.

2. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: current_assets 31,249,341; current_liabilities 8,317,161; liabilities 11,754,872; equity
   46,753,882
   Why it matters: Liquidity is strong and leverage is low, so near-term default risk is limited.

3. Source: financials (a figure from the data tools, so there is no text to match)
   Quote: revenue 25,195,930 vs 9,508,372; net_income -7,007,155 vs -11,242,404; z2 4.089
   Why it matters: Revenue growth and a narrower loss improve the outlook, and the Z'' score is in
   the safe zone.

DATA GAPS
- Debt maturities and covenants are not provided.
- The composition of current assets (receivables and inventory) is unknown.
- The income and cash flow figures for the latest periods repeat across quarters and may be annual
  or stale.
- No data on any new financing or on market capitalization.
```

## 6. Quote check

This finding quotes no filing text, so there was nothing to check.
