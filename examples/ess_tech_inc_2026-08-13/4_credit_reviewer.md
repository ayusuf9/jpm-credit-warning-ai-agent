# Credit reviewer: ESS Tech, Inc. as of 2026-08-13

The last step. The reviewer has no tools: it is given the three findings and returns the warning.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`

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

Your role is credit reviewer. Three specialists have each assessed the company from one angle and
their findings follow. Weigh them into a single warning for the portfolio manager. Every filing
quote you see has been matched against its source; evidence whose quote could not be found was
removed before the findings reached you, and "evidence_removed_unverified" says how many items were
dropped from each specialist. Where the specialists disagree, say which you believe and why. Give
your probability that the company files for bankruptcy or enters receivership within twelve months
of today, as a calibrated number: across many companies given 0.2, about one in five should fail.
End with the questions a human analyst should answer before acting on this warning.
```

## 2. Message: the three findings after the quote check

The message is one JSON object (kept exactly in `context.json`). It is laid out here for reading.

### Filings analyst

```text
RISK LEVEL: severe

SUMMARY
ESS Tech's 10-Q filed 2026-08-11 states that substantial doubt exists about its ability to continue
as a going concern. Cash and short-term investments were only $10.8 million at June 30, 2026.
Management says it needs more debt or equity financing in the near term. If it can't raise that, it
says it may have to cease operations, liquidate assets, or file under Chapter 7 or 11 of the US
Bankruptcy Code. The filing list also shows repeated capital raises (424B5 filings in March 2025,
November 2025, December 2025, January 2026 and July 2026) and 8-K Item 3.01 listing notices in March
2025, June 2026 and July 2026. The NYSE moved to delist the public warrants because of an abnormally
low trading price, while the common stock still trades. I did not read the earlier 10-K or 10-Qs, so
I can't say how the going-concern language has changed over time. I also didn't open the July 2026
financing agreement, the 2026-06-15 listing notice or the 2026-08-06 8-K.

EVIDENCE
1. Source: 0001819438-26-000074 (quote_verified: true)
   Quote: Our cash and cash equivalents and short-term investments were $10.8 million at June 30,
   2026.
   Why it matters: Cash is very low relative to ongoing losses and operating needs.

2. Source: 0001819438-26-000074 (quote_verified: true)
   Quote: or seek protection under Chapters 7 or 11 of the United States Bankruptcy Code
   Why it matters: The company itself names bankruptcy as a possible outcome if it can't raise
   capital.

3. Source: 0001819438-26-000056 (quote_verified: true)
   Quote: commence proceedings to delist the Company’s Public Warrants
   Why it matters: The NYSE delisting action, based on an abnormally low price, signals distress in
   the market's view of the company.

DATA GAPS
- Terms of the July 2026 financing (8-K 1.01 and 424B5) were not reviewed.
- Prior-period going-concern language was not compared.
- Debt maturities and covenant details were not reviewed.
- Quarterly cash burn was not quantified.

EVIDENCE REMOVED BY THE QUOTE CHECK: 1
```

### Financial analyst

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
1. Source: financials (quote_verified: null)
   Quote: cash 10,848,000 (2026-06-30) vs 15,489,000 (2026-03-31); cfo -50,284,000
   Why it matters: The cash balance covers only a few months at the recent burn rate, so a
   going-concern or financing event is likely.

2. Source: financials (quote_verified: null)
   Quote: equity -2,687,000; liabilities 35,163,000; assets 32,476,000
   Why it matters: Equity went from +$9.4M to negative in one quarter, so the balance sheet is
   insolvent on a book basis.

3. Source: financials (quote_verified: null)
   Quote: current_assets 13,590,000; current_liabilities 20,000,000
   Why it matters: Current liabilities exceed current assets, so liquidity is tight.

4. Source: financials (quote_verified: null)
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

EVIDENCE REMOVED BY THE QUOTE CHECK: 0
```

### Events analyst

```text
RISK LEVEL: severe

SUMMARY
ESS Tech is in acute liquidity distress. The latest 10-Q (filed 2026-08-11) states substantial doubt
about going concern and says the company may have to cease operations or file under Chapter 7 or 11.
Cash and short-term investments were $10.8M at June 30, 2026. An unaudited 8-K dated Aug 6 puts them
at about $5.6M at July 31, so the balance roughly halved in one month even though a financing
agreement and a 424B5 prospectus supplement were filed on July 17. The company has relied on
repeated capital raises: 1.01 agreements and 424B5 filings in Mar 2025, Nov 2025, Dec 2025, Jan 2026
and Jul 2026, plus a debt and unregistered equity deal in Oct 2025. Further events point the same
way. There were NYSE listing notices in Mar 2025, Jun 2026 and Jul 2026. The public warrants were
suspended and delisted in Jul 2026 for 'abnormally low' price levels, and the common stock is still
listed subject to continued compliance. There were also repeated executive and director departures
(Feb 2025, Aug 2025 twice, Jan 2026, Apr 2026, Jun 2026). Credit spreads are tight (Baa spread 1.67
pts, 17th percentile), so market conditions are not the cause. The problem is company-specific, and
a filing in the near term is plausible without new funding. I did not read the 8-Ks for the June
2026 director departure and the June 15 listing notice, or the July 17 financing terms.

EVIDENCE
1. Source: 0001819438-26-000074 (quote_verified: true)
   Quote: we have concluded that there is a substantial doubt regarding our ability to continue as a
   going concern for a period of at least 12 months beyond the filing of this Quarterly Report
   Why it matters: Management itself flags going-concern doubt in the latest 10-Q.

2. Source: 0001819438-26-000074 (quote_verified: true)
   Quote: may be forced to cease operations, liquidate assets, or seek protection under Chapters 7
   or 11 of the United States Bankruptcy Code
   Why it matters: Bankruptcy is named explicitly as a possible outcome.

3. Source: 0001819438-26-000074 (quote_verified: true)
   Quote: Our cash and cash equivalents and short-term investments were $10.8 million at June 30,
   2026.
   Why it matters: A very small cash balance relative to the company's burn.

4. Source: 0001819438-26-000067 (quote_verified: true)
   Quote: As of July 31, 2026, the Company had approximately $5.6 million in cash, cash equivalents
   and short-term investments.
   Why it matters: Cash fell by about half in one month despite a July financing, which implies only
   a few months of runway at best.

5. Source: 0001819438-26-000056 (quote_verified: true)
   Quote: determined to (a) commence proceedings to delist the Company's Public Warrants ... due to
   "abnormally low" trading price levels
   Why it matters: Market signal of distress. Combined with the earlier Jun 15 and Mar 2025 listing
   notices, this shows a pattern of listing-standard problems.

6. Source: filing_list (quote_verified: null)
   Quote: 8-K 5.02 filed 2026-01-06, 2026-01-29, 2026-04-15, 2026-06-18; 1.01 + 424B5 filed
   2025-11-13, 2025-12-05/11, 2026-01-30, 2026-07-17
   Why it matters: Frequent management turnover and serial dilutive financings suggest the company
   is losing control of its situation rather than doing routine housekeeping.

7. Source: market (quote_verified: null)
   Quote: Baa spread 1.67 pts, 17th percentile vs prior 10 years
   Why it matters: The backdrop is benign, so the distress is company-specific.

DATA GAPS
- Terms of the July 17, 2026 financing and the 424B5 were not reviewed
- Content of the June 2026 director/officer departure 8-K and the June 15 listing notice was not
  read
- Debt maturities and covenant details were not checked
- Monthly cash burn was not quantified beyond the two cash data points

EVIDENCE REMOVED BY THE QUOTE CHECK: 0
```

## 3. The model's answer: the warning

```text
WARNING LEVEL: 4 of 4 (failure likely)
PROBABILITY OF BANKRUPTCY WITHIN 12 MONTHS: 0.72

RATIONALE
All three specialists rate the company severe, and the key evidence is verified against filings. The
10-Q filed 2026-08-11 states substantial doubt about going concern and names Chapter 7 or 11 as a
possible outcome. Cash and short-term investments were $10.8M at June 30, 2026 and about $5.6M at
July 31, 2026, despite a July financing. Annual operating cash burn is about $50M, so runway is only
a few months without new capital. Book equity is negative, working capital is negative, and revenue
is tiny against large operating losses. The company has raised capital serially since March 2025,
with dilutive 424B5 offerings in Nov 2025, Dec 2025, Jan 2026 and Jul 2026. It has also had repeated
NYSE listing notices, delisting of its warrants for abnormally low price, and heavy executive and
director turnover. The main reasons the probability is not higher are that the company has
repeatedly managed to raise money and the common stock is still listed, so another rescue financing
or a strategic transaction is possible. Burn may also be falling after restructuring, though the
evidence does not show it. Still, cash that halves in a month, with going-concern language and an
explicit bankruptcy warning, puts the chance of a filing or receivership within twelve months well
above even.

DECISIVE EVIDENCE
- 10-Q filed 2026-08-11: substantial doubt about going concern for at least 12 months, and may cease
  operations, liquidate, or seek Chapter 7 or 11 protection
- Cash and short-term investments of $10.8M at June 30, 2026, falling to about $5.6M at July 31,
  2026 even after a July 17 financing
- Annual operating cash flow of about -$50.3M, negative equity of -$2.7M and negative working
  capital of -$6.4M
- Serial dilutive raises from Mar 2025 to Jul 2026, NYSE listing notices in Jun and Jul 2026, and
  warrants delisted for abnormally low price

DISAGREEMENTS BETWEEN THE SPECIALISTS
The specialists do not conflict on direction. The financials specialist flags that annual EBIT, CFO
and revenue figures are identical across two periods and probably stale, and that net income of
+$63.4M is probably a non-cash gain. I discount the net income and treat the annual burn as
approximate. The cash drop from $10.8M to $5.6M in one month from the events specialist's 8-K is
verified and more recent, so I rely on it for runway. The unread July financing terms are the
largest unresolved uncertainty and could lengthen runway.

QUESTIONS FOR A HUMAN ANALYST
- What are the terms and net proceeds of the July 17, 2026 financing, and does it carry covenants,
  minimum liquidity requirements or conversion features that add pressure?
- What is the actual quarterly and monthly cash burn, and why did cash fall about $5M in July?
- What is the debt stack, with maturities, secured status and any cross-defaults, and what is the
  likely recovery for each class?
- Is the company in talks over strategic alternatives, a sale, a restructuring or a further raise,
  and how much capacity does the ATM or shelf have given the low share price?
- What is the status of the NYSE continued-listing notices on the common stock, and what is the cure
  deadline?
- What drove the large non-cash net income and the one-quarter swing in equity from +$9.4M to
  -$2.7M?
- What do the June 2026 officer and director departures signal, and who is running the company now?
```
