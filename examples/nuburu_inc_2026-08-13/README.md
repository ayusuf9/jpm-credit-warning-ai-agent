# Nuburu, Inc.: credit warning as of 2026-08-13

- Warning level: **4 of 4 (failure likely)**
- Probability of bankruptcy within 12 months, as the model put it: **0.55**
- Industry: Miscellaneous Electrical Machinery, Equipment & Supplies
- Model: `claude-sonnet-5-5`, reasoning effort `medium`
- Quotes found in the filings they cite: 8 of 8 checked
- Tool calls: 8
- Tokens: 4,862 input, 4,883 output, 17,736 read from cache, 25,740 written to cache

**About this example.** A stored result from the test behind the paper: run 1 of 5 for this company, dated 3 months before the bankruptcy of the failed firm it was matched to. The system prompts, the model's findings and the warning are as stored. The tool results were rebuilt by replaying the recorded tool calls against the same data, and the model's own messages between tool calls were not kept. Across the 5 runs the warning level was 4, 3, 3, 3, 3.

**What happened next.** Nuburu, Inc. was a matched surviving firm in the test. It had reported no bankruptcy (no Form 8-K with Item 1.03) on EDGAR as of 18 December 2026. In the test it counts as a flagged survivor. The twelve months that the model's probability refers to had not yet passed on that date.

## Rationale

```text
All three specialists agree on severe distress. The Q1 2026 10-Q still carries substantial
going-concern doubt, and management itself names sale, liquidation or dissolution as possible
outcomes. There is no revenue, and cash fell from $24.7M to $8.3M in one quarter despite about $12M
raised. Working capital is about -$27.7M, and equity is only barely positive at $2.2M after a
deficit of $15.2M at year-end, so it depends on financing events. NYSE American began delisting
proceedings on 2026-07-17 because the stock traded below $0.10. The company has relied on a long
string of toxic, dilutive financings. These include convertible debentures, an equity line and
Series B preferred priced at the lower of recent closing bids. It also has a 2025 non-reliance
restatement and late filings. About $15.5M of debenture matures in December 2026 and the July 2026
raise is meant to redeem it, which relieves near-term pressure. Offsetting this, the company has so
far kept access to capital markets, and a reverse split and NYSE appeal could buy time. Another
dilutive raise or a restructuring is also possible without a formal bankruptcy filing. The odds of a
bankruptcy or receivership within 12 months are therefore high but not certain.
```

## Decisive evidence

```text
- Q1 2026 10-Q: substantial doubt about going concern remains, and management names sale,
  liquidation or dissolution as alternatives
- NYSE American commenced delisting proceedings on 2026-07-17 because the stock traded below $0.10
- Cash fell from $24,661,284 to $8,267,110 in Q1 2026 despite about $12M raised; working capital
  about -$27.7M
- About $15.5M of the December 2025 debenture matures December 2026, with the July 2026 offering
  meant to redeem it via dilutive variable-price preferred
- Repeated listing notices, more than 15 financing 8-Ks, a 2025 non-reliance restatement and late
  10-Qs
```

## Disagreements between the specialists

```text
There is no real conflict. The financials specialist rates risk 'high' and the other two 'severe'. I
side with the severe view because the delisting, going-concern language and toxic financing pattern
are concrete. The financials specialist's data are stale and its flow figures look like repeated
annual numbers. Its quarterly burn is therefore unclear, though the Q1 cash drop is confirmed by the
filing. The July 2026 refinancing lowers near-term default risk, so I stop short of a very high
probability.
```

## Questions for a human analyst

```text
- What were the size and net proceeds of the July 2026 offering, and did it actually redeem the
  $15.5M debenture?
- What is the cash position and burn rate in the Q2 2026 10-Q, and what did the 10-K auditor opinion
  say?
- What explains the swing in equity from -$15.2M to +$2.2M in Q1 2026, and are the acquisitions
  (Lyocon, Maddox) consuming cash or adding value?
- What are the NYSE American appeal and reverse split timelines, and what happens to financing
  access if the stock is delisted?
- What are the terms and conversion mechanics of the Series B preferred, and what is the remaining
  share capacity and dilution?
- Are there other debt obligations, covenants or cross-defaults that could trigger acceleration?
```

## Files in this folder

- [`1_filings_analyst.md`](1_filings_analyst.md): what the filings analyst was given, step by step, and what it answered
- [`2_financial_analyst.md`](2_financial_analyst.md): what the financial analyst was given, step by step, and what it answered
- [`3_events_analyst.md`](3_events_analyst.md): what the events analyst was given, step by step, and what it answered
- [`4_credit_reviewer.md`](4_credit_reviewer.md): what the reviewer was given and the warning it returned
- [`context.json`](context.json): everything in the four pages above, exactly as sent to the model
- [`result.json`](result.json): the findings and the warning, for use in code
