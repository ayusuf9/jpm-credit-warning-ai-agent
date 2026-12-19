# Credit reviewer: AmpliTech Group, Inc. as of 2026-08-13

The last step. The reviewer has no tools: it is given the three findings and returns the warning.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`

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
RISK LEVEL: low

SUMMARY
AmpliTech's latest 10-Q (filed 2026-08-13) shows no going-concern doubt, and the company has just
raised roughly $20M, so near-term bankruptcy risk looks low. It is still loss-making and burning
cash, but its balance sheet is now well funded. The June 30, 2026 figures are cash of $8.9M, working
capital of $22.9M and an accumulated deficit of $32.6M. Six-month operating cash burn was $8.7M,
which is higher than the $4.3M a year earlier. Management states it can meet obligations for the
next 12 months. A rights offering closed after quarter-end, with net proceeds of about $20.1M.
Earlier in 2026 the company also raised $8.3M in a registered direct offering. It reports no debt
default or covenant problem, and it terminated its at-the-market equity program and authorized a
$10M buyback in July. The weak points are the operating loss, which is widening as 5G R&D and
marketing spending grow, and a supplier dispute that has delayed 5G product development. Titan Crest
has been substantially late delivering products, and the purchase price of the Titan Crest asset
deal was cut from $8M to $7M. The 25-NSE filings in the list are unreadable, so I cannot say what
they cover. They may be rights-expiry notices, since the Series A Rights ceased trading, but I did
not verify that.

EVIDENCE
1. Source: 0001493152-26-037751 (quote_verified: true)
   Quote: Based on our existing cash and cash equivalents, our working capital, our current and
   forecasted level of operations, and our forecasted cash flows, we believe that we will be able to
   meet our obligations and pay our liabilities arising from normal business operations when they
   come due and to provide for our capital requirements for the
   next 12 months.
   Why it matters: Management asserts adequate liquidity for 12 months, with no substantial-doubt
   language.

2. Source: 0001493152-26-037751 (quote_verified: true)
   Quote: Net
   proceeds from the Closing were approximately $20,121,994 after deducting fees and expenses of
   Moody Capital, as placement agent
   Why it matters: A large post-quarter equity raise greatly extends the runway against a burn of
   about $8.7M per half-year.

3. Source: 0001493152-26-037751 (quote_verified: true)
   Quote: Net Cash Used In Operating Activities
   (8,678,386 )
   (4,260,237 )
   Why it matters: Operating cash burn roughly doubled year on year, so the company relies on
   repeated equity raises.

4. Source: 0001493152-26-037338 (quote_verified: true)
   Quote: Titan’s and the Affiliate’s substantial delinquency in timely delivering products to the
   Company
   Why it matters: Supplier delays are slowing the 5G ORAN product roadmap, which is an execution
   risk rather than a near-term liquidity risk.

DATA GAPS
- I did not read the 10-K auditor's report for 2025, so I did not check the going-concern language
  across successive reports.
- The 25-NSE filings are unreadable.
- I did not review the balance-sheet debt detail or any covenant terms.

EVIDENCE REMOVED BY THE QUOTE CHECK: 0
```

### Financial analyst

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
1. Source: financials (quote_verified: null)
   Quote: cash 8,892,838 (2026-06-30) vs 11,807,881 (2026-03-31); cfo -8,683,707
   Why it matters: Cash is falling by about $2.9M a quarter, which gives roughly a year of runway
   without new funding.

2. Source: financials (quote_verified: null)
   Quote: current_assets 31,249,341; current_liabilities 8,317,161; liabilities 11,754,872; equity
   46,753,882
   Why it matters: Liquidity is strong and leverage is low, so near-term default risk is limited.

3. Source: financials (quote_verified: null)
   Quote: revenue 25,195,930 vs 9,508,372; net_income -7,007,155 vs -11,242,404; z2 4.089
   Why it matters: Revenue growth and a narrower loss improve the outlook, and the Z'' score is in
   the safe zone.

DATA GAPS
- Debt maturities and covenants are not provided.
- The composition of current assets (receivables and inventory) is unknown.
- The income and cash flow figures for the latest periods repeat across quarters and may be annual
  or stale.
- No data on any new financing or on market capitalization.

EVIDENCE REMOVED BY THE QUOTE CHECK: 0
```

### Events analyst

```text
RISK LEVEL: moderate

SUMMARY
The event pattern looks like a cash-burning small company that keeps funding itself with equity, not
one losing control. The filing list shows no NT 10-K or NT 10-Q late-filing notices, no auditor
change, no non-reliance notice, no Nasdaq deficiency notice and no debt triggering events. The two
25-NSE filings (Feb and Jul 2026) are most likely removals of the expiring rights or warrants from
the exchange, not delisting of the common stock. I did not open them, because they are unreadable in
the tool. Operating cash burn was about $8.7M in the first half of 2026, against about $4.3M in the
first half of 2025. Six-month cash fell from $11.7M to $9.0M, which included $4.0M put into
marketable securities. Financing in the period was equity: $8.3M from a registered direct offering
and $1.6M from a rights offering. After quarter-end, the Series A rights exercise closed with about
$20.1M of net proceeds. That gives roughly two years of runway at the current burn rate. In July the
company ended its at-the-market agreement with Maxim and authorised a $10M buyback, which signals
management confidence and is not what a distressed issuer does. The Titan asset purchase agreement
was amended in August 2026 after Titan failed to deliver products on time. That delays the 5G ORAN
radio product development and is an execution risk, though it cut the purchase price from $8M to
$7M. Executive and director changes (5.02 filings in Nov 2025 and Jan, Feb and Mar 2026) are
frequent enough to watch, but I did not read them. Heavy dilution, a rising burn rate and product
delays are the main concerns. The credit backdrop is benign: the Baa spread is 1.67 points, at the
17th percentile of the past ten years, with little change over 3 and 12 months.

EVIDENCE
1. Source: 0001493152-26-037751 (quote_verified: true)
   Quote: Net proceeds from the Closing were approximately $20,121,994 after deducting fees and
   expenses of Moody Capital, as placement agent
   Why it matters: A large equity raise after quarter-end funds well over a year of cash burn and
   sharply reduces near-term insolvency risk.

2. Source: 0001493152-26-037751 (quote_verified: true)
   Quote: Net Cash Used In Operating Activities
   (8,678,386 )
   (4,260,237 )
   Why it matters: Operating burn roughly doubled year over year, so the company depends on
   continued capital raises.

3. Source: 0001493152-26-032398 (quote_verified: true)
   Quote: it was terminating the Equity Distribution Agreement dated March 21, 2025, between the
   Company and Maxim effective immediately
   Why it matters: Ending the ATM alongside a $10M buyback authorisation suggests management is not
   in a liquidity squeeze.

4. Source: 0001493152-26-037338 (quote_verified: true)
   Quote: Titan's and the Affiliate's substantial delinquency in timely delivering products to the
   Company, which has caused the Company substantial delays
   Why it matters: Supplier non-performance is delaying the 5G ORAN product, an operational risk,
   though the price cut limits the cost.

5. Source: market (quote_verified: null)
   Quote: Baa spread 1.67 pts, 17th percentile vs prior 10 years, 3m change +0.01
   Why it matters: Credit conditions are benign and do not add refinancing stress.

6. Source: filing_list (quote_verified: null)
   Quote: No NT 10-K/NT 10-Q, auditor change, or Item 4.02 filings; 25-NSE filed 2026-02-18 and
   2026-07-20
   Why it matters: There are no late-filing or accounting-integrity red flags; the 25-NSE filings
   most likely relate to rights or warrants rather than delisting of the common stock.

DATA GAPS
- Contents of the 25-NSE filings were unreadable, so the securities they cover are unconfirmed.
- The 5.02 officer and director departure 8-Ks were not read, so who left and why is unknown.
- Going-concern language in the 10-K and 10-Q was not confirmed; search results returned no such
  statement.
- Debt levels and covenants were not examined; the company appears to have little debt.
- The recent stock price and Nasdaq minimum-bid compliance status were not checked.

EVIDENCE REMOVED BY THE QUOTE CHECK: 0
```

## 3. The model's answer: the warning

```text
WARNING LEVEL: 0 of 4 (none)
PROBABILITY OF BANKRUPTCY WITHIN 12 MONTHS: 0.02

RATIONALE
All three specialists agree on low near-term failure risk. The company has about $8.9M cash at June
30, 2026 plus roughly $20.1M of net rights-offering proceeds received after quarter-end, against a
first-half operating burn of $8.7M. That is more than a year of runway on the current burn, and
about two years by the events specialist's count. Liabilities are low at $11.8M against equity of
$46.8M, the current ratio is 3.8, and interest expense is negligible. Management asserts it can meet
obligations for the next 12 months, with no going-concern language. It has shown access to equity
markets, terminated its ATM and authorized a $10M buyback. The residual risks are a rising burn
rate, dilution, the Titan supplier delays hurting the 5G roadmap, and the unverified quality of
receivables and inventory. None of these points to insolvency inside 12 months.

DECISIVE EVIDENCE
- Net proceeds of about $20.1M from the rights offering closed after quarter-end, on top of $8.9M
  cash
- Management states it can meet obligations for the next 12 months, and no substantial-doubt
  language was found
- Liabilities of $11.8M against assets of $58.5M, current ratio 3.8, negligible interest expense
- No NT filings, auditor change, non-reliance notice or debt default; ATM terminated and $10M
  buyback authorized

DISAGREEMENTS BETWEEN THE SPECIALISTS
The filings specialist rated risk low and the financials and events specialists rated it moderate.
The difference is mostly about burn and dilution, not solvency. The financials specialist's roughly
12-month runway ignores the $20.1M raise after quarter-end, so I side with the filings and events
view that liquidity is ample. The moderate ratings reflect operating risk, which does not translate
into bankruptcy risk in this window.

QUESTIONS FOR A HUMAN ANALYST
- What do the two 25-NSE filings (Feb and Jul 2026) cover? Confirm they relate only to rights or
  warrants and not to the common stock.
- What is the quality of receivables and inventory, which make up about $22M of current assets
  beyond cash?
- Why did the executives and directors leave in the 5.02 filings of Nov 2025 to Mar 2026?
- Is the company in compliance with Nasdaq minimum-bid and equity requirements?
- How much will the Titan delays affect the 5G ORAN timeline and revenue, and will the burn keep
  rising?
- Does the 2025 10-K audit report contain any going-concern language?
```
