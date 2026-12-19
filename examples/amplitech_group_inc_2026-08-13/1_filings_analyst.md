# Filings analyst: AmpliTech Group, Inc. as of 2026-08-13

One of the three specialists. This page shows, in order, everything the model was given in this step and what it answered. Tool results were sent to the model as JSON; filing text is laid out here as plain text with long lines wrapped.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`
- Tool calls made: 5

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
Assess AmpliTech Group, Inc. as of 2026-08-13.
```

## 4. Tool calls, in the order the model made them

### Call 1 of 5: `list_filings()`

Returned 60 filings, newest first.

```json
[
 {"accession": "0001493152-26-037751", "form": "10-Q", "filed": "2026-08-13", "readable": true},
 {"accession": "0001493152-26-037776", "form": "8-K", "filed": "2026-08-13", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-037338", "form": "8-K", "filed": "2026-08-12", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-034262", "form": "8-K", "filed": "2026-07-22", "readable": true, "items": ["8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001354457-26-000707", "form": "25-NSE", "filed": "2026-07-20", "readable": false},
 {"accession": "0001493152-26-032398", "form": "8-K", "filed": "2026-07-08", "readable": true, "items": ["1.02 termination of material agreement", "8.01 other events"]},
 {"accession": "0001493152-26-029585", "form": "8-K", "filed": "2026-06-22", "readable": true, "items": ["8.01 other events"]},
 {"accession": "0001493152-26-022715", "form": "10-Q", "filed": "2026-05-13", "readable": true},
 {"accession": "0001493152-26-022731", "form": "8-K", "filed": "2026-05-13", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-012914", "form": "10-K", "filed": "2026-03-26", "readable": true},
 {"accession": "0001493152-26-010260", "form": "8-K", "filed": "2026-03-16", "readable": true, "items": ["5.02 director or officer departure/appointment"]},
 {"accession": "0001354457-26-000196", "form": "25-NSE", "filed": "2026-02-18", "readable": false},
 {"accession": "0001493152-26-004629", "form": "8-K", "filed": "2026-02-02", "readable": true, "items": ["1.01 entry into material agreement", "5.02 director or officer departure/appointment", "7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-003533", "form": "8-K", "filed": "2026-01-26", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-003618", "form": "424B5", "filed": "2026-01-26", "readable": false},
 {"accession": "0001493152-26-003631", "form": "8-K", "filed": "2026-01-26", "readable": true, "items": ["1.01 entry into material agreement", "5.02 director or officer departure/appointment", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-001229", "form": "8-K", "filed": "2026-01-12", "readable": true, "items": ["8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-26-000266", "form": "8-K", "filed": "2026-01-05", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-027624", "form": "8-K", "filed": "2025-12-15", "readable": true, "items": ["5.02 director or officer departure/appointment", "5.07 shareholder vote", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-027138", "form": "8-K", "filed": "2025-12-11", "readable": true, "items": ["8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-022459", "form": "10-Q", "filed": "2025-11-14", "readable": true},
 {"accession": "0001493152-25-022508", "form": "8-K", "filed": "2025-11-14", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-021710", "form": "8-K", "filed": "2025-11-12", "readable": true, "items": ["5.02 director or officer departure/appointment", "7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-020631", "form": "8-K", "filed": "2025-11-03", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-020135", "form": "424B5", "filed": "2025-10-30", "readable": false},
 {"accession": "0001493152-25-020141", "form": "8-K", "filed": "2025-10-30", "readable": true, "items": ["1.01 entry into material agreement", "7.01 Regulation FD disclosure", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-019392", "form": "8-K", "filed": "2025-10-27", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-011972", "form": "10-Q", "filed": "2025-08-14", "readable": true},
 {"accession": "0001641172-25-024050", "form": "8-K", "filed": "2025-08-14", "readable": true, "items": ["2.02 results of operations", "7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-011583", "form": "424B5", "filed": "2025-08-05", "readable": false},
 {"accession": "0001493152-25-011333", "form": "S-3", "filed": "2025-07-22", "readable": false},
 {"accession": "0001641172-25-020599", "form": "8-K", "filed": "2025-07-22", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-011268", "form": "8-K", "filed": "2025-07-17", "readable": true, "items": ["2.02 results of operations", "9.01 financial statements and exhibits"]},
 {"accession": "0001641172-25-010523", "form": "10-Q", "filed": "2025-05-15", "readable": true},
 {"accession": "0001641172-25-007751", "form": "8-K", "filed": "2025-04-30", "readable": true, "items": ["3.02 unregistered sale of equity"]},
 {"accession": "0001641172-25-001715", "form": "10-K", "filed": "2025-03-31", "readable": true},
 {"accession": "0001641172-25-001724", "form": "8-K", "filed": "2025-03-31", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "9.01 financial statements and exhibits"]},
 {"accession": "0001641172-25-000178", "form": "8-K", "filed": "2025-03-24", "readable": true, "items": ["1.01 entry into material agreement", "2.02 results of operations", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001641172-25-000215", "form": "424B5", "filed": "2025-03-24", "readable": false},
 {"accession": "0001493152-25-002942", "form": "8-K", "filed": "2025-01-21", "readable": true, "items": ["1.01 entry into material agreement", "5.02 director or officer departure/appointment", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-25-000087", "form": "8-K", "filed": "2025-01-02", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-052358", "form": "8-K", "filed": "2024-12-30", "readable": true, "items": ["8.01 other events"]},
 {"accession": "0001493152-24-052409", "form": "8-K", "filed": "2024-12-30", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-052413", "form": "8-K", "filed": "2024-12-30", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-052534", "form": "424B5", "filed": "2024-12-30", "readable": false},
 {"accession": "0001493152-24-052027", "form": "8-K", "filed": "2024-12-26", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-052154", "form": "424B5", "filed": "2024-12-26", "readable": false},
 {"accession": "0001493152-24-052158", "form": "8-K", "filed": "2024-12-26", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-050857", "form": "8-K", "filed": "2024-12-20", "readable": true, "items": ["5.07 shareholder vote", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-050896", "form": "8-K", "filed": "2024-12-20", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-050345", "form": "8-K", "filed": "2024-12-17", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-050444", "form": "424B5", "filed": "2024-12-17", "readable": false},
 {"accession": "0001493152-24-050463", "form": "8-K", "filed": "2024-12-17", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-049849", "form": "8-K", "filed": "2024-12-13", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-049848", "form": "424B5", "filed": "2024-12-13", "readable": false},
 {"accession": "0001493152-24-049725", "form": "8-K", "filed": "2024-12-12", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-047722", "form": "424B5", "filed": "2024-11-26", "readable": false},
 {"accession": "0001493152-24-047732", "form": "8-K", "filed": "2024-11-26", "readable": true, "items": ["1.01 entry into material agreement", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-047556", "form": "8-K", "filed": "2024-11-25", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001493152-24-045943", "form": "10-Q", "filed": "2024-11-14", "readable": true}
]
```

### Call 2 of 5: `search_filing(accession="0001493152-26-037751", query="substantial doubt going concern liquidity cash default Nasdaq delisting")`

Returned 5 passages, best match first.

Passage 1 of 5, starting at character 14,000:

```text
,108,759 )

Inventories
(948,831 )
(266,907 )

Prepaid expenses and other
(1,394,460 )
(579,842 )

Long-term deposits
(1,611,432 )
(660,000 )

Accounts payable and accrued expenses
81,254
4,410,090

Operating lease obligations
(243,685 )
(220,768 )

Customer deposits
186,265
(104,235 )

Net Cash Used In Operating Activities
(8,678,386 )
(4,260,237 )

Cash Flows from Investing Activities

Purchases of property and equipment
(557,276 )
(487,492 )

Cash paid for intangible asset acquisition
–
(3,500,000 )

Net investment in marketable securities
(3,973,007 )
–

Net Cash Used In Investing Activities
(4,530,283 )
(3,987,492 )

Cash Flows from Financing Activities

Net proceeds from rights offering
1,637,004
–

Net proceeds from registered direct offering
8,323,748
–

Proceeds from exercise of stock options, net of subscription receivable
533,924
–

Proceeds from cancelled stock option exercise, to be refunded
43,125
–

Repayment of finance lease obligations
(8,686 )
(10,500 )

Net Cash Provided By (Used In) Financing Activities
10,529,115
(10,500 )

Net change in cash and cash equivalents
(2,679,554 )
(8,258,229 )

Cash, Cash Equivalents, and Restricted Cash

Beginning of the Period
11,685,395
19,315,984

End of the
Period
$ 9,005,841
$ 11,057,755

Reconciliation to Consolidated Balance Sheets

Cash and cash equivalents

8,892,838

4,981,091

Rights offering subscription proceeds in escrow

113,003

6,704,304

Total Cash, Cash equivalents, and Restricted Cash

$
9,005,841

$
11,05
```

Passage 2 of 5, starting at character 53,000:

```text
 A Rights and issued 4,384,163 shares of common stock. Gross proceeds include $113,003
received and held in escrow as of June 30, 2026, at which date a corresponding rights offering
subscription liability was recorded. Net
proceeds from the Closing were approximately $20,121,994 after deducting fees and expenses of Moody
Capital, as placement agent, and the
Company’s other offering expenses. The Series A Rights ceased trading on Nasdaq following their
expiration. The Series B Rights,
exercisable at $6.00 per share, remain outstanding and continue to trade on Nasdaq under the symbol
“AMPGZ” until their expiration
on November 20, 2026.

Amendment
No. 2 to Titan APA

On
August 6, 2026, the Company entered into Amendment No. 2 to the Titan APA (the “Amendment”) with
Titan and Titan’s
affiliate (the “Affiliate”). The Amendment was entered into as a result of Titan’s and the
Affiliate’s substantial
delinquency in timely delivering products to the Company, which has caused the Company substantial
delays in developing its products,
including the delivery of documentation and drawing packages for the 5G ORAN radio products.
Pursuant to the Amendment, the parties agreed,
among other things, to (i) decrease the aggregate purchase price from $8,000,000 to $7,000,000 and
(ii) amend the form of payment of
the remaining purchase price. Subject to the transfer of the fully developed design package for the
5G ORAN radio technology (the “Transfer”)
and acknowledgment by the Company’s manufactu
```

Passage 3 of 5, starting at character 62,000:

```text
cancelled. We received approximately
$21,920,815 in gross proceeds from the exercise of the Series A Rights and issued 4,384,163 shares
of common stock. Gross proceeds include
$113,003 received and held in escrow as of June 30, 2026, at which date a corresponding rights
offering subscription liability was recorded.
Net proceeds from the Closing were approximately $20,121,994 after deducting fees and expenses of
Moody Capital, as placement agent, and
our other offering expenses. The Series A Rights ceased trading on Nasdaq following their
expiration. The Series B Rights, exercisable
at $6.00 per share, remain outstanding and continue to trade on Nasdaq under the symbol “AMPGZ”
until their expiration on
November 20, 2026.

Amendment
No. 2 to Titan APA

On
August 6, 2026, we entered into Amendment No. 2 to the Titan APA (the “Amendment”) with Titan and
Titan’s affiliate
(the “Affiliate”). The Amendment was entered into as a result of Titan’s and the Affiliate’s
substantial delinquency
in timely delivering products to us, which has caused us substantial delays in developing our
products, including the delivery of documentation
and drawing packages for the 5G ORAN radio products. Pursuant to the Amendment, the parties agreed,
among other things, to (i) decrease
the aggregate purchase price from $8,000,000 to $7,000,000 and (ii) amend the form of payment of the
remaining purchase price. Subject
to the transfer of the fully developed design package for the 5G ORAN radio technology (
```

Passage 4 of 5, starting at character 5,000:

```text
 and unknown risks, uncertainties and other factors that may cause our actual results, level
of activity, performance or achievement to be materially different from the results of operations or
plans expressed or implied by such
forward-looking statements.

We
cannot predict all the risks and uncertainties. Accordingly, such information should not be regarded
as representations that the results
or conditions described in such statements or that our objectives and plans will be achieved, and we
do not assume any responsibility
for the accuracy or completeness of any of these forward-looking statements. These forward-looking
statements are found at various places
throughout this Quarterly Report on Form 10-Q and include information concerning possible or assumed
future results of our operations,
including statements about potential acquisition or merger targets; business strategies; future cash
flows; financing plans; plans and
objectives of management; any other statements regarding future acquisitions, future cash needs,
future operations, business plans and
future financial results, and any other statements that are not historical facts.

These
forward-looking statements represent our intentions, plans, expectations, assumptions and beliefs
about future events and are subject
to risks, uncertainties and other factors. Many of those factors are outside of our control and
could cause actual results to differ
materially from the results expressed or implied by those forward-loo
```

Passage 5 of 5, starting at character 15,000:

```text
ided By (Used In) Financing Activities
10,529,115
(10,500 )

Net change in cash and cash equivalents
(2,679,554 )
(8,258,229 )

Cash, Cash Equivalents, and Restricted Cash

Beginning of the Period
11,685,395
19,315,984

End of the
Period
$ 9,005,841
$ 11,057,755

Reconciliation to Consolidated Balance Sheets

Cash and cash equivalents

8,892,838

4,981,091

Rights offering subscription proceeds in escrow

113,003

6,704,304

Total Cash, Cash equivalents, and Restricted Cash

$
9,005,841

$
11,057,755

Supplemental disclosures

Cash paid for interest
$ 4,900

$ 14,746

Cash paid for income taxes
$ 2,414

$ 10,856

Non-Cash Investing and Financing Activities

Common Stock issued upon vesting of RSUs
$ 273
$ 2

Contingent liability consideration from intangible asset
acquisition
$ –
$ 3,000,000

Fair value of common stock issued in intangible asset
acquisition
$ –
$ 1,710,367

Subscription receivable from exercise of stock options
$ 27,884
$ –

Financed purchases of property and equipment
$ –
$ 26,868

Reclassification of subscription liability to
stockholders’ equity upon closing of rights offering
$ 6,591,301
$ –

Reclassification of deferred offering costs to additional paid-in-capital upon
closing of rights offering
$ 164,807
$ –

See
accompanying notes to the condensed consolidated financial statements

8

AmpliTech
Group, Inc.

Notes
To Condensed Consolidated Financial Statements

For
the Six Months Ended June 30, 2026 and 2025

(Unaudited)

(1)
Basis of Presentation and O
```

### Call 3 of 5: `search_filing(accession="0001493152-26-032398", query="termination agreement")`

Returned 2 passages, best match first.

Passage 1 of 2, starting at character 1,000:

```text
l pursuant to Rule 14a-12 under the Exchange Act (17 CFR 240.14a-12)

☐
Pre-commencement
communications pursuant to Rule 14d-2(b) under the Exchange Act (17 CFR 240.14d-2(b))

☐
Pre-commencement
communications pursuant to Rule 13e-4(c) under the Exchange Act (17 CFR 240.13e-4(c))

Securities
registered pursuant to Section 12(b) of the Act:

Title
of each class

Trading
Symbol(s)

Name
of each exchange on which registered

Common
Stock, par value $0.001 per share

AMPG

The
Nasdaq Stock Market LLC

Warrants
to Purchase Common Stock

AMPGW

The
Nasdaq Stock Market LLC

Indicate
by check mark whether the registrant is an emerging growth company as defined in Rule 405 of the
Securities Act of 1933 (§ 230.405
of this chapter) or Rule 12b-2 of the Securities Exchange Act of 1934 (§ 240.12b-2 of this chapter).

Emerging
growth company ☐

If
an emerging growth company, indicate by check mark if the registrant has elected not to use the
extended transition period for complying
with any new or revised financial accounting standards provided pursuant to Section 13(a) of the
Exchange Act. ☐

Item
1.02 Termination of a Material Definitive Agreement.

On
July 7, 2026, AmpliTech Group, Inc., a Nevada corporation (the “Company”) provided notice to Maxim
Group LLC (“Maxim”),
as Agent, that it was terminating the Equity Distribution Agreement dated March 21, 2025, between
the Company and Maxim effective immediately.

Item
8.01 Other Events.

On
July 7, 2026, the Company announced that its Boar
```

Passage 2 of 2, starting at character 2,000:

```text
evised financial accounting standards provided pursuant to Section 13(a) of the Exchange Act. ☐

Item
1.02 Termination of a Material Definitive Agreement.

On
July 7, 2026, AmpliTech Group, Inc., a Nevada corporation (the “Company”) provided notice to Maxim
Group LLC (“Maxim”),
as Agent, that it was terminating the Equity Distribution Agreement dated March 21, 2025, between
the Company and Maxim effective immediately.

Item
8.01 Other Events.

On
July 7, 2026, the Company announced that its Board of Directors has authorized a stock repurchase
program under which the Company may
repurchase up to $10 million of its outstanding common stock over the next 24 months. Under the
program, repurchases may be made from
time to time through open market purchases, privately negotiated transactions, block trades, or
other means in accordance with applicable
federal securities laws, including Rule 10b-18 under the Securities Exchange Act of 1934, as
amended. The Company may also enter into
a trading plan under Rule 10b5-1. The timing, manner, price, and amount of any repurchases will be
determined by the Company at its discretion
and will depend on a variety of factors, including market conditions, the trading price of the
Company’s common stock, applicable
legal and regulatory requirements, and other considerations. The program does not obligate the
Company to acquire any particular number
of shares, and it may be suspended, modified, or discontinued at any time without prior notice.

SIG
```

### Call 4 of 5: `search_filing(accession="0001493152-26-037338", query="agreement entered")`

Returned 2 passages, best match first.

Passage 1 of 2, starting at character 2,000:

```text
ion period for complying
with any new or revised financial accounting standards provided pursuant to Section 13(a) of the
Exchange Act. ☐

Item
1.01 - Entry into a Material Definitive Agreement

On
August 6, 2026, AmpliTech Group, Inc (the “Company”) entered into Amendment No. 2 to the Asset
Purchase Agreement (the “Amendment”)
with Titan Crest, LLC (“Titan”) and its affiliate (the “Affiliate”), which amended certain terms to
the Asset
Purchase Agreement dated March 26, 2025, as amended on April 15, 2025 (the “Titan APA”). The
Amendment was entered into as
a result of Titan’s and the Affiliate’s substantial delinquency in timely delivering products to the
Company, which has caused
the Company substantial delays in developing its products, including the delivery of documentation
and drawing packages for the 5G ORAN
radio products. Pursuant to the Amendment, the parties agreed, among other things, to (i) decrease
the aggregate purchase price from
$8,000,000 to $7,000,000 and (ii) amend the form of payment of the remaining purchase price. Subject
to the transfer of the fully developed
design package for the 5G ORAN radio technology (the “Transfer”) and acknowledgment by the Company’s
manufacturing
partner that the documentation and drawing package is suitable for full production purposes, the
remaining unpaid purchase price of $2,000,000
will be paid as follows: (i) $1,000,000 in cash and (ii) $1,000,000 in the Company’s restricted
common stock based on the volume-weighted
avera
```

Passage 2 of 2, starting at character 1,000:

```text
25)

☐
Soliciting
material pursuant to Rule 14a-12 under the Exchange Act (17 CFR 240.14a-12)

☐
Pre-commencement
communications pursuant to Rule 14d-2(b) under the Exchange Act (17 CFR 240.14d-2(b))

☐
Pre-commencement
communications pursuant to Rule 13e-4(c) under the Exchange Act (17 CFR 240.13e-4(c))

Securities
registered pursuant to Section 12(b) of the Act:

Title
of each class

Trading
Symbol(s)

Name
of each exchange on which registered

Common
Stock, par value $0.001 per share

AMPG

The
Nasdaq Stock Market LLC

Series
B Right to purchase one share of common stock

AMPGZ

The
Nasdaq Stock Market LLC

Indicate
by check mark whether the registrant is an emerging growth company as defined in Rule 405 of the
Securities Act of 1933 (§230.405
of this chapter) or Rule 12b-2 of the Securities Exchange Act of 1934 (§240.12b-2 of this chapter).

Emerging
growth company ☐

If
an emerging growth company, indicate by check mark if the registrant has elected not to use the
extended transition period for complying
with any new or revised financial accounting standards provided pursuant to Section 13(a) of the
Exchange Act. ☐

Item
1.01 - Entry into a Material Definitive Agreement

On
August 6, 2026, AmpliTech Group, Inc (the “Company”) entered into Amendment No. 2 to the Asset
Purchase Agreement (the “Amendment”)
with Titan Crest, LLC (“Titan”) and its affiliate (the “Affiliate”), which amended certain terms to
the Asset
Purchase Agreement dated March 26, 2025, as amended on April
```

### Call 5 of 5: `search_filing(accession="0001493152-26-037751", query="sufficient to fund operations twelve months going concern working capital")`

Returned 5 passages, best match first.

Passage 1 of 5, starting at character 74,000:

```text
e rights offering, the registered direct offering and proceeds received from the exercise of stock
options.

The
net cash used in financing activities for the six months ended June 30, 2025, was $10,500 resulting
primarily from the repayments of
financing lease obligations.

As
of June 30, 2026, we had cash and cash equivalents of $8,892,838, rights offering subscription
proceeds in escrow of $113,003, working
capital of $22,932,180 and an accumulated deficit of $32,629,501.

As
of December 31, 2025, we had cash and cash equivalents of $4,981,091, rights offering subscription
proceeds in escrow of $6,704,304,
working capital of $10,157,641 and an accumulated deficit of $28,019,282.

Operating
Capital and Capital Expenditure Requirements

As
of June 30, 2026, we had cash and cash equivalents of $8,892,838. Based on our existing cash and
cash equivalents, our working capital,
our current and forecasted level of operations, and our forecasted cash flows, we believe that we
will be able to meet our obligations
and pay our liabilities arising from normal business operations when they come due and to provide
for our capital requirements for the
next 12 months.

27

Critical
Accounting Policies, Estimates and Assumptions

The
SEC defines critical accounting policies as those that are, in management’s view, most important to
the portrayal of our financial
condition and results of operations and those that require significant judgment and estimates.

The
discussion and analysis of our
```

Passage 2 of 5, starting at character 75,000:

```text
 meet our obligations
and pay our liabilities arising from normal business operations when they come due and to provide
for our capital requirements for the
next 12 months.

27

Critical
Accounting Policies, Estimates and Assumptions

The
SEC defines critical accounting policies as those that are, in management’s view, most important to
the portrayal of our financial
condition and results of operations and those that require significant judgment and estimates.

The
discussion and analysis of our financial condition and results of operations is based upon financial
statements which have been prepared
in accordance with accounting principles generally accepted in the United States. The preparation of
these financial statements requires
us to make estimates and judgments that affect the reported amounts of assets and liabilities. On an
on-going basis, we evaluate our
estimates, including the allowance for doubtful accounts, the salability and recoverability of
inventory, income taxes and contingencies.
We base our estimates on historical experience and on other assumptions that we believe to be
reasonable under the circumstances, the
results of which form our basis for making judgments about the carrying values of assets and
liabilities that are not readily apparent
from other sources. Actual results may differ from these estimates under different assumptions or
conditions. The Company believes there
have been no significant changes during the three month period ended June 30, 2
```

Passage 3 of 5, starting at character 19,000:

```text
egated disclosure of
specific expense categories, including purchases of inventory, employee compensation, depreciation,
and amortization included in each
relevant expense caption presented on the statement of operations. The standard also requires
disclosure of qualitative description of
the amounts remaining in relevant expense captions that are not separately disaggregated
quantitatively, as well as the total amount
of selling expenses and an entity’s definition of selling expenses. ASU 2024-03 is effective for
annual periods beginning after
December 15, 2026, and interim periods beginning after December 15, 2027. The Company is currently
evaluating the impact this standard
will have on its condensed consolidated financial statements.

9

AmpliTech
Group, Inc.

Notes
To Condensed Consolidated Financial Statements

For
the Six Months Ended June 30, 2026 and 2025

(Unaudited)

In
September 2025, the FASB issued ASU 2025-06, “Intangibles – Goodwill and Other – Internal-Use
Software (Subtopic
350-40): Targeted Improvements to the Accounting for Internal-Use Software”. This guidance removes
all references to project
stages throughout ASC 350-40 and clarifies the threshold entities apply to begin capitalizing costs.
Under the new standard, cost capitalization
should only commence when an entity has committed to funding a software project and it is probable
the project will be completed, and
the software will be used for its intended function. The amendments are effective for ann
```

Passage 4 of 5, starting at character 67,000:

```text
gagement, and support business growth. The increase also reflects the engagement of two consultants
to expand marketing and business development efforts for the Company’s 5G product portfolio.

Research
and Development Expenses

Research
and development expenditures are charged to operations as incurred. The major components of research
and development costs include salaries
and benefits, consultants, outside service, and supplies.

Research
and development expenses increased to $1,374,405 for the three months ended June 30, 2026, from
$658,795 for the three months ended June
30, 2025, an increase of $715,610, or approximately 108.62%. The increase was primarily attributable
to expanded 5G product development
activities, including higher prototype and testing costs, as well as increased consulting expenses
to support ongoing product innovation
and development efforts.

Loss
From Operations

As
a result of the above, the Company reported a loss from operations of $3,195,920 and $1,925,059 for
the three months ended June 30, 2026,
and 2025, respectively.

Other
Income (Expenses)

Other
income consists of $88,222 of realized gain on foreign currency exchange rates for the three months
ended June 30, 2025.

Due
to market fluctuations, the Company recorded an unrealized loss on investments of $13,363 for the
three months ended June 30, 2026 and
$62,499 and $36,019 of realized gains on investments for the three months ended June 30, 2026 and
2025, respectively.

The
Company recorde
```

Passage 5 of 5, starting at character 71,000:

```text
X trade shows, expanded promotional initiatives to enhance brand awareness and customer engagement,
and the engagement of two consultants to support the marketing and business development of the
Company’s 5G product portfolio.

Research
and Development Expenses

Research
and development expenditures are charged to operations as incurred. The major components of research
and development costs include salaries
and benefits, consultants, outside service, and supplies.

Research
and development costs for the six months ended June 30, 2026, and 2025, were $1,877,451 and
$1,398,468, respectively, an increase of
$478,983, or 34.25%. The increase was primarily attributable to continued investment in 5G product
development, including higher prototype
and testing costs and increased consulting expenses to support ongoing research, product innovation,
and development activities.

Loss
From Operations

As
a result of the above, the Company reported a loss from operations of $4,815,028 and $3,815,077 for
the six months ended June 30, 2026,
and 2025, respectively.

26

Other
Income (Expenses)

Other
income consists of $88,222 of realized gain on foreign currency exchange rates for the six months
ended June 30, 2025.

Due
to market fluctuations, the Company recorded an unrealized gain on investments of $24,601 for the
six months ended June 30, 2026 and
$62,499 and $36,019 of realized gains on investments for the six months ended June 30, 2026 and
2025, respectively.

The
Company recorded in
```

## 5. The model's answer: its finding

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
1. Source: 0001493152-26-037751 (quote found in the filing)
   Quote: Based on our existing cash and cash equivalents, our working capital, our current and
   forecasted level of operations, and our forecasted cash flows, we believe that we will be able to
   meet our obligations and pay our liabilities arising from normal business operations when they
   come due and to provide for our capital requirements for the
   next 12 months.
   Why it matters: Management asserts adequate liquidity for 12 months, with no substantial-doubt
   language.

2. Source: 0001493152-26-037751 (quote found in the filing)
   Quote: Net
   proceeds from the Closing were approximately $20,121,994 after deducting fees and expenses of
   Moody Capital, as placement agent
   Why it matters: A large post-quarter equity raise greatly extends the runway against a burn of
   about $8.7M per half-year.

3. Source: 0001493152-26-037751 (quote found in the filing)
   Quote: Net Cash Used In Operating Activities
   (8,678,386 )
   (4,260,237 )
   Why it matters: Operating cash burn roughly doubled year on year, so the company relies on
   repeated equity raises.

4. Source: 0001493152-26-037338 (quote found in the filing)
   Quote: Titan’s and the Affiliate’s substantial delinquency in timely delivering products to the
   Company
   Why it matters: Supplier delays are slowing the 5G ORAN product roadmap, which is an execution
   risk rather than a near-term liquidity risk.

DATA GAPS
- I did not read the 10-K auditor's report for 2025, so I did not check the going-concern language
  across successive reports.
- The 25-NSE filings are unreadable.
- I did not review the balance-sheet debt detail or any covenant terms.
```

## 6. Quote check

Plain code then looked for each quote in the filing it cites: 4 of 4 were found.
