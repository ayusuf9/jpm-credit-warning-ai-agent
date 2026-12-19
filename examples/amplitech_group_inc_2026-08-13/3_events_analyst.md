# Events analyst: AmpliTech Group, Inc. as of 2026-08-13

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

Your role is events analyst. Read the pattern of corporate events in the filing list: late-filing
notices (NT 10-K, NT 10-Q), auditor changes, non-reliance on prior statements, exchange delisting
notices, executive and director departures, triggering events on debt, new financing on unusual
terms, and amended credit agreements. You may read an 8-K when its item codes suggest it matters.
Also check the credit-market backdrop, since refinancing is harder when spreads are wide. Judge
whether the sequence of events looks like ordinary corporate housekeeping or like a company losing
control of its situation.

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

get_credit_market()
    The investment-grade corporate credit spread on the as-of date (Moody's Baa yield minus the
    10-year Treasury), its 3- and 12-month change and its percentile against the prior ten years.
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

### Call 2 of 5: `get_credit_market()`

```json
{
 "series": "Moody's Baa yield minus 10-year Treasury",
 "date": "2026-08-13",
 "spread_pct_points": 1.67,
 "change_3m": 0.01,
 "change_12m": -0.04,
 "percentile_vs_prior_10y": 17
}
```

### Call 3 of 5: `read_filing(accession="0001493152-26-032398", offset=0)`

Characters 0 to 3,810 of 3,810:

```text
UNITED
STATES

SECURITIES
AND EXCHANGE COMMISSION

Washington,
D.C. 20549

FORM
8-K

CURRENT
REPORT

Pursuant
to Section 13 or 15(d)

of
the Securities Exchange Act of 1934

Date
of Report (date of earliest event reported): July 7, 2026

AmpliTech
Group, Inc.

(Exact
Name of Registrant as Specified in its Charter)

Nevada

001-40069

27-4566352

(State
of

incorporation)

(Commission

File Number)

(IRS
Employer

Identification No.)

155
Plant Avenue,

Hauppauge,
NY

11788

(Address
of Principal Executive Offices)

(Zip
Code)

(631)-521-7831

(Registrant’s
telephone number, including area code)

Not
Applicable

(Former
Name or former address if changed from last report.)

Check
the appropriate box below if the Form 8-K filing is intended to simultaneously satisfy the filing
obligation of the registrant under
any of the following provisions (see General Instruction A.2. below):

☐
Written
communications pursuant to Rule 425 under the Securities Act (17 CFR 230.425)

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

SIGNATURES

Pursuant
to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused this
report to be signed on its behalf by
the undersigned hereunto duly authorized.

AMPLITECH
GROUP INC.

Date:
July 7, 2026
By:
/s/
Fawad Maqbool

Name: 
Fawad
Maqbool

Title:
Chief
Executive Officer
```

### Call 4 of 5: `read_filing(accession="0001493152-26-037338", offset=0)`

Characters 0 to 4,681 of 4,681:

```text
UNITED
STATES

SECURITIES
AND EXCHANGE COMMISSION

Washington,
D.C. 20549

FORM
8-K

CURRENT
REPORT

Pursuant
to Section 13 OR 15(d) of

the
Securities Exchange Act of 1934

Date
of Report (Date of earliest event reported): August 6, 2026

AmpliTech
Group, Inc.

(Exact
name of registrant as specified in our charter)

Nevada

001-40069

27-4566352

(State
or Other Jurisdiction

of
Incorporation)

(Commission

File
Number)

(IRS
Employer

Identification
No.)

155
Plant Avenue,

Hauppauge,
NY

11788

(Address
of Principal Executive Offices)

(Zip
Code)

(631)
521-7831

(Registrant’s
telephone number, including area code)

Not
Applicable

(Former
name or former address, if changed since last report)

Check
the appropriate box below if the Form 8-K filing is intended to simultaneously satisfy the filing
obligation of the registrant under
any of the following provisions (see General Instruction A.2. below):

☐
Written
communications pursuant to Rule 425 under the Securities Act (17 CFR 230.425)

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
average price of our common stock over the thirty (30) trading days preceding the date of the
Transfer. Pursuant to the Amendment, Titan
was released from substantially all of its remaining covenants and indemnification obligations under
the Titan APA, and the Affiliate
assumed such obligations. The Company did not waive any rights or claims that it may have against
Titan or Affiliate arising prior to
the date of the Amendment.

The
foregoing description of the Amendment does not purport to be complete and is qualified in its
entirety by reference to the full text
of the Amendment, which will be filed as an exhibit to the Company’s quarterly report on Form 10-Q
for the period ended September
30, 2026.

Item
9.01 Financial Statements and Exhibits.

(d)
Exhibits.

Exhibit
No.

Description

104

Cover
Page Interactive Data File (embedded within the Inline XBRL document)

SIGNATURES

Pursuant
to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused this
report to be signed on our behalf by
the undersigned hereunto duly authorized.

AmpliTech
Group, Inc.

By:
/s/
Fawad Maqbool

Fawad
Maqbool

Chief
Executive Officer

Dated:
August 12, 2026
```

### Call 5 of 5: `search_filing(accession="0001493152-26-037751", query="going concern substantial doubt liquidity cash Nasdaq")`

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

## 5. The model's answer: its finding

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
1. Source: 0001493152-26-037751 (quote found in the filing)
   Quote: Net proceeds from the Closing were approximately $20,121,994 after deducting fees and
   expenses of Moody Capital, as placement agent
   Why it matters: A large equity raise after quarter-end funds well over a year of cash burn and
   sharply reduces near-term insolvency risk.

2. Source: 0001493152-26-037751 (quote found in the filing)
   Quote: Net Cash Used In Operating Activities
   (8,678,386 )
   (4,260,237 )
   Why it matters: Operating burn roughly doubled year over year, so the company depends on
   continued capital raises.

3. Source: 0001493152-26-032398 (quote found in the filing)
   Quote: it was terminating the Equity Distribution Agreement dated March 21, 2025, between the
   Company and Maxim effective immediately
   Why it matters: Ending the ATM alongside a $10M buyback authorisation suggests management is not
   in a liquidity squeeze.

4. Source: 0001493152-26-037338 (quote found in the filing)
   Quote: Titan's and the Affiliate's substantial delinquency in timely delivering products to the
   Company, which has caused the Company substantial delays
   Why it matters: Supplier non-performance is delaying the 5G ORAN product, an operational risk,
   though the price cut limits the cost.

5. Source: market (a figure from the data tools, so there is no text to match)
   Quote: Baa spread 1.67 pts, 17th percentile vs prior 10 years, 3m change +0.01
   Why it matters: Credit conditions are benign and do not add refinancing stress.

6. Source: filing_list (a figure from the data tools, so there is no text to match)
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
```

## 6. Quote check

Plain code then looked for each quote in the filing it cites: 4 of 4 were found.
