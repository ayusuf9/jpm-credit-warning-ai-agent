# ESS Tech, Inc.: credit warning as of 2026-08-13

- Warning level: **4 of 4 (failure likely)**
- Probability of bankruptcy within 12 months, as the model put it: **0.72**
- Industry: Miscellaneous Electrical Machinery, Equipment & Supplies
- Model: `claude-sonnet-5-5`, reasoning effort `medium`
- Quotes found in the filings they cite: 8 of 9 checked
- Tool calls: 9
- Tokens: 4,397 input, 4,800 output, 16,470 read from cache, 22,871 written to cache

**About this example.** A stored result from the test behind the paper: run 1 of 5 for this company, dated 3 months before it went bankrupt. The system prompts, the model's findings and the warning are as stored. The tool results were rebuilt by replaying the recorded tool calls against the same data, and the model's own messages between tool calls were not kept. Across the 5 runs the warning level was 4, 4, 4, 4, 4. The warning comes from a second pass of the reviewer step, made after the quote check was corrected; the specialists' findings are from the first pass, and so are the token counts.

**What happened next.** ESS Tech, Inc. reported its bankruptcy (Chapter 7) in a Form 8-K filed on 13 November 2026, 3 months after the date of this assessment.

## Rationale

```text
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
```

## Decisive evidence

```text
- 10-Q filed 2026-08-11: substantial doubt about going concern for at least 12 months, and may cease
  operations, liquidate, or seek Chapter 7 or 11 protection
- Cash and short-term investments of $10.8M at June 30, 2026, falling to about $5.6M at July 31,
  2026 even after a July 17 financing
- Annual operating cash flow of about -$50.3M, negative equity of -$2.7M and negative working
  capital of -$6.4M
- Serial dilutive raises from Mar 2025 to Jul 2026, NYSE listing notices in Jun and Jul 2026, and
  warrants delisted for abnormally low price
```

## Disagreements between the specialists

```text
The specialists do not conflict on direction. The financials specialist flags that annual EBIT, CFO
and revenue figures are identical across two periods and probably stale, and that net income of
+$63.4M is probably a non-cash gain. I discount the net income and treat the annual burn as
approximate. The cash drop from $10.8M to $5.6M in one month from the events specialist's 8-K is
verified and more recent, so I rely on it for runway. The unread July financing terms are the
largest unresolved uncertainty and could lengthen runway.
```

## Questions for a human analyst

```text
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

## Files in this folder

- [`1_filings_analyst.md`](1_filings_analyst.md): what the filings analyst was given, step by step, and what it answered
- [`2_financial_analyst.md`](2_financial_analyst.md): what the financial analyst was given, step by step, and what it answered
- [`3_events_analyst.md`](3_events_analyst.md): what the events analyst was given, step by step, and what it answered
- [`4_credit_reviewer.md`](4_credit_reviewer.md): what the reviewer was given and the warning it returned
- [`context.json`](context.json): everything in the four pages above, exactly as sent to the model
- [`result.json`](result.json): the findings and the warning, for use in code
