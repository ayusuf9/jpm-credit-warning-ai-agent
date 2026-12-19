# Filings analyst: ESS Tech, Inc. as of 2026-08-13

One of the three specialists. This page shows, in order, everything the model was given in this step and what it answered. Tool results were sent to the model as JSON; filing text is laid out here as plain text with long lines wrapped.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`
- Tool calls made: 3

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

Your role is filings analyst. Read the company's recent annual and quarterly reports for what
management and the auditor say about liquidity, debt maturities, covenant compliance, waivers and
forbearance, going-concern doubt, and plans to raise capital or restructure. Distinguish a filing
that raises substantial doubt from one that says doubt was considered and alleviated, and note how
the language changes from one report to the next. Start with list_filings, then search the most
recent reports. When you cite a filing, copy the words exactly, because every quote is checked
against the source and a quote that cannot be found is discarded.

When you have enough to judge, stop calling tools and give your finding. The reviewer who reads it
has not seen the source material, so the summary must stand on its own.
```

## 2. Tools the model could call

```text
list_filings()
    List the company's SEC filings from the past 24 months that were public on the as-of date,
    newest first. Returns accession number, form type, filing date and, for 8-Ks, the item codes
    with their meaning.

search_filing(accession, query)
    Search inside one 10-K, 10-Q or 8-K and return the passages that best match the query words.
      accession: Accession number from list_filings.
      query: Words to look for, e.g. "substantial doubt going concern covenant waiver".

read_filing(accession, offset)
    Read 6,000 characters of a filing starting at a character offset, to see the context around a
    passage.
      accession: Accession number from list_filings.
      offset: Character position to start from (search results give offsets).
```

## 3. First message

```text
Assess ESS Tech, Inc. as of 2026-08-13.
```

## 4. Tool calls, in the order the model made them

### Call 1 of 3: `list_filings()`

Returned 52 filings, newest first.

```json
[
 {"accession": "0001819438-26-000072", "form": "8-K", "filed": "2026-08-11", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-26-000074", "form": "10-Q", "filed": "2026-08-11", "readable": true},
 {"accession": "0001819438-26-000067", "form": "8-K", "filed": "2026-08-06", "readable": true, "items": ["2.02 results of operations", "8.01 other events"]},
 {"accession": "0001819438-26-000064", "form": "424B5", "filed": "2026-07-17", "readable": false},
 {"accession": "0001819438-26-000065", "form": "8-K", "filed": "2026-07-17", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0000876661-26-000595", "form": "25-NSE", "filed": "2026-07-02", "readable": false},
 {"accession": "0001819438-26-000056", "form": "8-K", "filed": "2026-07-01", "readable": true, "items": ["3.01 delisting notice or listing-rule failure"]},
 {"accession": "0001819438-26-000053", "form": "8-K", "filed": "2026-06-23", "readable": true, "items": ["2.02 results of operations", "7.01 Regulation FD disclosure", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-26-000049", "form": "8-K", "filed": "2026-06-18", "readable": true, "items": ["5.02 director or officer departure/appointment"]},
 {"accession": "0001819438-26-000044", "form": "8-K", "filed": "2026-06-15", "readable": true, "items": ["3.01 delisting notice or listing-rule failure", "7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-26-000039", "form": "8-K", "filed": "2026-05-29", "readable": true, "items": ["5.07 shareholder vote"]},
 {"accession": "0001819438-26-000032", "form": "8-K", "filed": "2026-05-07", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-26-000034", "form": "10-Q", "filed": "2026-05-07", "readable": true},
 {"accession": "0001819438-26-000022", "form": "8-K", "filed": "2026-04-15", "readable": true, "items": ["5.02 director or officer departure/appointment"]},
 {"accession": "0001819438-26-000011", "form": "8-K", "filed": "2026-03-05", "readable": true, "items": ["2.02 results of operations", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-26-000012", "form": "10-K", "filed": "2026-03-05", "readable": true},
 {"accession": "0001628280-26-004261", "form": "424B5", "filed": "2026-01-30", "readable": false},
 {"accession": "0001628280-26-004263", "form": "8-K", "filed": "2026-01-30", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-26-003973", "form": "8-K", "filed": "2026-01-29", "readable": true, "items": ["2.02 results of operations", "5.02 director or officer departure/appointment", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-26-000003", "form": "8-K", "filed": "2026-01-06", "readable": true, "items": ["5.02 director or officer departure/appointment", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-056591", "form": "424B5", "filed": "2025-12-11", "readable": false},
 {"accession": "0001819438-25-000079", "form": "8-K", "filed": "2025-12-05", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-25-000076", "form": "10-Q", "filed": "2025-11-13", "readable": true},
 {"accession": "0001628280-25-052031", "form": "424B5", "filed": "2025-11-13", "readable": false},
 {"accession": "0001628280-25-052045", "form": "8-K", "filed": "2025-11-13", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-052058", "form": "S-3", "filed": "2025-11-13", "readable": false},
 {"accession": "0001819438-25-000077", "form": "8-K", "filed": "2025-11-13", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-25-000057", "form": "8-K", "filed": "2025-10-14", "readable": true, "items": ["5.07 shareholder vote"]},
 {"accession": "0001819438-25-000065", "form": "8-K", "filed": "2025-10-14", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-25-000027", "form": "8-K", "filed": "2025-08-29", "readable": true, "items": ["8.01 other events"]},
 {"accession": "0001819438-25-000019", "form": "8-K", "filed": "2025-08-18", "readable": true, "items": ["5.02 director or officer departure/appointment"]},
 {"accession": "0001819438-25-000012", "form": "8-K", "filed": "2025-08-14", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001819438-25-000014", "form": "10-Q", "filed": "2025-08-14", "readable": true},
 {"accession": "0001819438-25-000007", "form": "8-K", "filed": "2025-08-07", "readable": true, "items": ["5.02 director or officer departure/appointment"]},
 {"accession": "0001628280-25-034769", "form": "8-K", "filed": "2025-07-11", "readable": true, "items": ["1.01 entry into material agreement", "2.01 acquisition or disposition of assets", "2.02 results of operations", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-029215", "form": "8-K", "filed": "2025-06-04", "readable": true, "items": ["8.01 other events"]},
 {"accession": "0001628280-25-028027", "form": "8-K", "filed": "2025-05-28", "readable": true, "items": ["8.01 other events"]},
 {"accession": "0001628280-25-025903", "form": "8-K", "filed": "2025-05-15", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-026025", "form": "10-Q", "filed": "2025-05-15", "readable": true},
 {"accession": "0001628280-25-015647", "form": "8-K", "filed": "2025-03-31", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-015649", "form": "10-K", "filed": "2025-03-31", "readable": true},
 {"accession": "0001628280-25-015699", "form": "424B5", "filed": "2025-03-31", "readable": false},
 {"accession": "0001628280-25-015704", "form": "8-K", "filed": "2025-03-31", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-015467", "form": "8-K", "filed": "2025-03-28", "readable": true, "items": ["3.01 delisting notice or listing-rule failure", "7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-25-005510", "form": "8-K", "filed": "2025-02-14", "readable": true, "items": ["5.02 director or officer departure/appointment", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-24-047692", "form": "10-Q", "filed": "2024-11-14", "readable": true},
 {"accession": "0001628280-24-047577", "form": "8-K", "filed": "2024-11-13", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-24-045278", "form": "8-K", "filed": "2024-11-05", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation"]},
 {"accession": "0001628280-24-038379", "form": "8-K/A", "filed": "2024-08-26", "readable": true, "items": ["5.07 shareholder vote"]},
 {"accession": "0001628280-24-038349", "form": "8-K", "filed": "2024-08-23", "readable": true, "items": ["3.03 modification of security holder rights", "5.03 charter or bylaw amendment", "5.07 shareholder vote", "7.01 Regulation FD disclosure", "8.01 other events"]},
 {"accession": "0001628280-24-037187", "form": "8-K", "filed": "2024-08-14", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001628280-24-037276", "form": "10-Q", "filed": "2024-08-14", "readable": true}
]
```

### Call 2 of 3: `search_filing(accession="0001819438-26-000074", query="substantial doubt going concern liquidity cash delisting")`

Returned 5 passages, best match first.

Passage 1 of 5, starting at character 157,000:

```text
uity financing in the near term in order to meet our near-term operating cash flow requirements, and
accordingly substantial doubt exists as to our ability to continue as a going concern for 12 months
from the issuance of the condensed consolidated financial statements included in this Quarterly
Report on Form 10-Q. We will also require substantial additional funds to continue our
- 39 -

operations. Our cash and cash equivalents and short-term investments were $10.8 million at June 30,
2026. Given our recurring history of losses and an insufficient amount of cash available to fund our
ongoing operations for the next year, we have concluded that there is a substantial doubt regarding
our ability to continue as a going concern for a period of at least 12 months beyond the filing of
this Quarterly Report on Form 10-Q. Any such inability to continue as a going concern may result in
our stockholders losing their entire investment and the cessation of business. There is no guarantee
that we will become profitable or secure additional financing on acceptable terms and conditions, on
the timeline required or at all. Further, the inclusion of disclosures expressing substantial doubt
about our ability to continue as a going concern could materially adversely affect our stock price
and our ability to raise new capital or enter into partnerships or other agreements.
If we are unable to raise sufficient capital in the near term, or if financing terms not desirable,
we will not have suffi
```

Passage 2 of 5, starting at character 93,000:

```text
sh conservation measures, we will need additional debt or equity financing in the near term in order
to meet our near-term operating cash flow requirements, and accordingly substantial doubt exists as
to our ability to continue as a going concern for 12 months from the issuance of the condensed
consolidated financial statements included in this Quarterly Report on Form 10-Q. We have based our
near-term operating cash flow requirements on certain assumptions, including that cash usage in the
latter half of 2025 and first half of 2026 is predictive of needs in the 12 months following the
date of this report, and no other significant unanticipated contingencies will arise. These
assumptions may be inaccurate, and we may use our available capital resources sooner than we
currently expect. In addition, we may not be successful in raising additional funds on acceptable
terms and conditions, or at all.
Management has taken a variety of steps to mitigate costs, reduce operating expenses and extend our
runway while we are evaluating various strategies to obtain additional funding, which may include
additional offerings of equity, issuance of debt, or other capital sources. If we are unable to
raise sufficient capital in the near term, or if financing terms are not desirable, we will not have
sufficient cash and liquidity to finance our business operations and make required payments. As a
result, we may be required to delay, reduce the scope of, limit, curtail or terminate our business
```

Passage 3 of 5, starting at character 23,000:

```text
rofits or obtain such financings on acceptable terms and conditions, on the timeline required, or at
all. Any such financing activities are subject to market conditions and accordingly involve factors
that are outside the Company’s control. If the Company is unable to raise sufficient capital in the
near term, or if financing terms are not desirable, it will not have sufficient cash and liquidity
to finance its business operations and make required payments. As a result, the Company may be
required to delay, reduce the scope of, limit, curtail or terminate its business activities and
product development, or may be forced to cease operations, liquidate assets, or seek protection
under Chapters 7 or 11 of the United States Bankruptcy Code. These uncertainties cause substantial
doubt to exist as to the Company’s ability to continue as a going concern for 12 months from the
issuance of these financial statements. The accompanying condensed consolidated financial statements
have been prepared on a going concern basis, which
- 9 -

contemplates the realization of assets and satisfaction of liabilities in the normal course of
business. The condensed consolidated financial statements do not reflect any adjustments that might
result from the outcome of this uncertainty.

2.SIGNIFICANT ACCOUNTING POLICIES
The Company’s significant accounting policies have not changed from those disclosed in the annual
audited financial statements and accompanying notes in the Annual Report on Form 10-K
```

Passage 4 of 5, starting at character 158,000:

```text
 will become profitable or secure additional financing on acceptable terms and conditions, on the
timeline required or at all. Further, the inclusion of disclosures expressing substantial doubt
about our ability to continue as a going concern could materially adversely affect our stock price
and our ability to raise new capital or enter into partnerships or other agreements.
If we are unable to raise sufficient capital in the near term, or if financing terms not desirable,
we will not have sufficient cash and liquidity to finance our business operations and make required
payments and may be required to delay, limit, curtail or terminate our product development or may be
forced to cease operations or file for bankruptcy protection. In addition, we will have to delay,
reduce the scope of, or eliminate some of our business activities, including related operating
expenses, which would adversely affect our business prospects and our ability to continue our
operations and would have a negative impact on our financial condition and ability to pursue our
business strategies. We may also have to liquidate our assets and may receive less than the value at
which those assets are carried on our financial statements, and/or seek protection under Chapters 7
or 11 of the United States Bankruptcy Code which could potentially cause us to cease operations and
result in a complete or partial loss for our investors.
As a result of these conditions, we have concluded that there is substantial dou
```

Passage 5 of 5, starting at character 94,000:

```text
tend our runway while we are evaluating various strategies to obtain additional funding, which may
include additional offerings of equity, issuance of debt, or other capital sources. If we are unable
to raise sufficient capital in the near term, or if financing terms are not desirable, we will not
have sufficient cash and liquidity to finance our business operations and make required payments. As
a result, we may be required to delay, reduce the scope of, limit, curtail or terminate our business
activities and product development or may be forced to cease operations or file for bankruptcy
protection. In addition, we will have to delay, reduce the scope of, or eliminate some of our
business activities, including related operating expenses, which would adversely affect our business
prospects and our ability to continue our operations and would have a negative impact on our
financial condition and ability to pursue our business strategies. We may also have to liquidate our
assets and may receive less than the value at which those assets are carried on our financial
statements, and/or seek protection under Chapters 7 or 11 of the United States Bankruptcy Code which
could potentially cause us to cease operations and result in a complete or partial loss for our
investors.
As a result of these conditions, we have concluded that there is substantial doubt over our ability
to continue as a going concern as conditions and events, considered in the aggregate, indicate that
we are curren
```

### Call 3 of 3: `search_filing(accession="0001819438-26-000056", query="delisting NYSE notice")`

Returned 2 passages, best match first.

Passage 1 of 2, starting at character 2,000:

```text
tended transition period for complying with any new or revised financial accounting standards
provided pursuant to Section 13(a) of the Exchange Act. ☐

Item 3.01 Notice of Delisting or Failure to Satisfy a Continued Listing Rule or Standard; Transfer
of Listing.
On June 30, 2026, the New York Stock Exchange (the “NYSE”) notified ESS Tech, Inc. (the “Company”),
and, on July 1, 2026, the NYSE publicly announced that it has determined to (a) commence proceedings
to delist the Company’s Public Warrants which were previously issued in connection with ACON S2
Acquisition Corp.’s initial public offering (the “Public Warrants”) (each fifteen Public Warrants is
exercisable for one share of the Company’s common stock at a price of $172.50 per share) and listed
to trade on the NYSE under the symbol “GWH.W” and (b) immediately suspend trading of the Public
Warrants due to “abnormally low” trading price levels pursuant to Section 802.01D of the NYSE Listed
Company Manual.

Trading in the Company’s common stock will be unaffected and will continue on the NYSE under the
symbol “GWH,” subject to the Company's continued compliance with the NYSE’s other continued listing
requirements.

SIGNATURE
Pursuant to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused
this report to be signed on its behalf by the undersigned, hereunto duly authorized.
Dated: July 1, 2026

ESS TECH, INC.

By: /s/ Kate Suhadolnik
Name: Kate Suhadolnik
Title: Chief Financial Officer
```

Passage 2 of 2, starting at character 1,000:

```text
rsuant to Rule 14a-12 under the Exchange Act (17 CFR 240.14a-12)

☐ Pre-commencement communications pursuant to Rule 14d-2(b) under the Exchange Act (17 CFR
240.14d-2(b))

☐ Pre-commencement communications pursuant to Rule 13e-4(c) under the Exchange Act (17 CFR
240.13e-4(c))

Securities registered pursuant to Section 12(b) of the Act:

Title of each class Trading
Symbol(s)
Name of each exchange
on which registered

Common Stock, $0.0001 par value per share GWH The New York Stock Exchange
Warrants, each whole warrant exercisable for one share of common stock at an exercise price of
$172.50 GWH.W The New York Stock Exchange

Indicate by check mark whether the registrant is an emerging growth company as defined in Rule 405
of the Securities Act of 1933 (§ 230.405 of this chapter) or Rule 12b-2 of the Securities Exchange
Act of 1934 (§ 240.12b-2 of this chapter).
Emerging growth company ☐
If an emerging growth company, indicate by check mark if the registrant has elected not to use the
extended transition period for complying with any new or revised financial accounting standards
provided pursuant to Section 13(a) of the Exchange Act. ☐

Item 3.01 Notice of Delisting or Failure to Satisfy a Continued Listing Rule or Standard; Transfer
of Listing.
On June 30, 2026, the New York Stock Exchange (the “NYSE”) notified ESS Tech, Inc. (the “Company”),
and, on July 1, 2026, the NYSE publicly announced that it has determined to (a) commence proceedings
to delist the Company’s Public Warr
```

## 5. The model's answer: its finding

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
1. Source: 0001819438-26-000074 (quote found in the filing)
   Quote: Our cash and cash equivalents and short-term investments were $10.8 million at June 30,
   2026.
   Why it matters: Cash is very low relative to ongoing losses and operating needs.

2. Source: 0001819438-26-000074 (quote not found in the filing, so removed before the review)
   Quote: we have concluded that there is substantial doubt regarding our ability to continue as a
   going concern for a period of at least 12 months
   Why it matters: Management has expressly concluded there is substantial doubt, and has not said
   the doubt was alleviated.

3. Source: 0001819438-26-000074 (quote found in the filing)
   Quote: or seek protection under Chapters 7 or 11 of the United States Bankruptcy Code
   Why it matters: The company itself names bankruptcy as a possible outcome if it can't raise
   capital.

4. Source: 0001819438-26-000056 (quote found in the filing)
   Quote: commence proceedings to delist the Company’s Public Warrants
   Why it matters: The NYSE delisting action, based on an abnormally low price, signals distress in
   the market's view of the company.

DATA GAPS
- Terms of the July 2026 financing (8-K 1.01 and 424B5) were not reviewed.
- Prior-period going-concern language was not compared.
- Debt maturities and covenant details were not reviewed.
- Quarterly cash burn was not quantified.
```

## 6. Quote check

Plain code then looked for each quote in the filing it cites: 3 of 4 were found. Evidence item 2 was not found and was removed before the reviewer saw this finding.
