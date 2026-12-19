# AmpliTech Group, Inc.: credit warning as of 2026-08-13

- Warning level: **0 of 4 (none)**
- Probability of bankruptcy within 12 months, as the model put it: **0.02**
- Industry: Communications Equipment, NEC
- Model: `claude-sonnet-5-5`, reasoning effort `medium`
- Quotes found in the filings they cite: 8 of 8 checked
- Tool calls: 11
- Tokens: 4,671 input, 5,119 output, 30,168 read from cache, 31,995 written to cache

**About this example.** A stored result from the test behind the paper: run 1 of 5 for this company, dated 3 months before the bankruptcy of the failed firm it was matched to. The system prompts, the model's findings and the warning are as stored. The tool results were rebuilt by replaying the recorded tool calls against the same data, and the model's own messages between tool calls were not kept. Across the 5 runs the warning level was 0, 1, 1, 1, 1. The warning comes from a second pass of the reviewer step, made after the quote check was corrected; the specialists' findings are from the first pass, and so are the token counts.

**What happened next.** AmpliTech Group, Inc. was a matched surviving firm in the test. It had reported no bankruptcy (no Form 8-K with Item 1.03) on EDGAR as of 18 December 2026.

## Rationale

```text
All three specialists agree on low near-term failure risk. The company has about $8.9M cash at June
30, 2026 plus roughly $20.1M of net rights-offering proceeds received after quarter-end, against a
first-half operating burn of $8.7M. That is more than a year of runway on the current burn, and
about two years by the events specialist's count. Liabilities are low at $11.8M against equity of
$46.8M, the current ratio is 3.8, and interest expense is negligible. Management asserts it can meet
obligations for the next 12 months, with no going-concern language. It has shown access to equity
markets, terminated its ATM and authorized a $10M buyback. The residual risks are a rising burn
rate, dilution, the Titan supplier delays hurting the 5G roadmap, and the unverified quality of
receivables and inventory. None of these points to insolvency inside 12 months.
```

## Decisive evidence

```text
- Net proceeds of about $20.1M from the rights offering closed after quarter-end, on top of $8.9M
  cash
- Management states it can meet obligations for the next 12 months, and no substantial-doubt
  language was found
- Liabilities of $11.8M against assets of $58.5M, current ratio 3.8, negligible interest expense
- No NT filings, auditor change, non-reliance notice or debt default; ATM terminated and $10M
  buyback authorized
```

## Disagreements between the specialists

```text
The filings specialist rated risk low and the financials and events specialists rated it moderate.
The difference is mostly about burn and dilution, not solvency. The financials specialist's roughly
12-month runway ignores the $20.1M raise after quarter-end, so I side with the filings and events
view that liquidity is ample. The moderate ratings reflect operating risk, which does not translate
into bankruptcy risk in this window.
```

## Questions for a human analyst

```text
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

## Files in this folder

- [`1_filings_analyst.md`](1_filings_analyst.md): what the filings analyst was given, step by step, and what it answered
- [`2_financial_analyst.md`](2_financial_analyst.md): what the financial analyst was given, step by step, and what it answered
- [`3_events_analyst.md`](3_events_analyst.md): what the events analyst was given, step by step, and what it answered
- [`4_credit_reviewer.md`](4_credit_reviewer.md): what the reviewer was given and the warning it returned
- [`context.json`](context.json): everything in the four pages above, exactly as sent to the model
- [`result.json`](result.json): the findings and the warning, for use in code
