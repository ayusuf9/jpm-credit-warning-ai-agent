# Events analyst: Nuburu, Inc. as of 2026-08-13

One of the three specialists. This page shows, in order, everything the model was given in this step and what it answered. Tool results were sent to the model as JSON; filing text is laid out here as plain text with long lines wrapped.

- Model: `claude-sonnet-5-5`, reasoning effort `medium`, answered by `claude-sonnet-5-5`
- Tool calls made: 4

## 1. System prompt

```text
You are part of a credit surveillance team at an institutional asset manager. The team's job is to
warn portfolio managers early when a company held in a portfolio is at risk of bankruptcy, so they
can review the position while there is still time to act. A missed failure is costly, and so is a
false alarm: analysts stop reading warnings that fire on every weak small company.

Today is 2026-08-13. You are assessing Nuburu, Inc. (Miscellaneous Electrical Machinery, Equipment &
Supplies). You have tools that return only information that was public on or before today. Base your
assessment only on what the tools return. If you recognise the company, do not use anything you may
know about what happened to it later; the purpose of this exercise is to test what could be known
today. Most companies you are shown are small and many are loss-making, so weak profitability alone
does not separate the ones that fail from the ones that survive. Look for what does.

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
Assess Nuburu, Inc. as of 2026-08-13.
```

## 4. Tool calls, in the order the model made them

### Call 1 of 4: `list_filings()`

Returned 60 filings, newest first.

```json
[
 {"accession": "0001193125-26-310537", "form": "8-K", "filed": "2026-07-21", "readable": true, "items": ["1.01 entry into material agreement", "3.01 delisting notice or listing-rule failure", "3.03 modification of security holder rights", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-26-301451", "form": "S-1", "filed": "2026-07-13", "readable": false},
 {"accession": "0001193125-26-264013", "form": "8-K", "filed": "2026-06-09", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-251719", "form": "8-K", "filed": "2026-06-01", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-232836", "form": "10-Q", "filed": "2026-05-20", "readable": true},
 {"accession": "0001193125-26-229124", "form": "NT 10-Q", "filed": "2026-05-18", "readable": false},
 {"accession": "0001193125-26-227202", "form": "8-K", "filed": "2026-05-15", "readable": true, "items": ["1.01 entry into material agreement", "3.01 delisting notice or listing-rule failure", "3.02 unregistered sale of equity"]},
 {"accession": "0001193125-26-187721", "form": "10-K/A", "filed": "2026-04-28", "readable": true},
 {"accession": "0001193125-26-177669", "form": "S-3", "filed": "2026-04-24", "readable": false},
 {"accession": "0001193125-26-134922", "form": "10-K", "filed": "2026-03-31", "readable": true},
 {"accession": "0001193125-26-126578", "form": "8-K/A", "filed": "2026-03-26", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-124344", "form": "8-K", "filed": "2026-03-25", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-117903", "form": "8-K", "filed": "2026-03-20", "readable": true, "items": ["5.02 director or officer departure/appointment", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-26-114287", "form": "8-K", "filed": "2026-03-18", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-106393", "form": "8-K", "filed": "2026-03-13", "readable": true, "items": ["5.07 shareholder vote"]},
 {"accession": "0001193125-26-094232", "form": "8-K", "filed": "2026-03-05", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-083154", "form": "8-K", "filed": "2026-02-27", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-26-083155", "form": "8-K", "filed": "2026-02-27", "readable": true, "items": ["3.03 modification of security holder rights", "5.03 charter or bylaw amendment", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-26-057419", "form": "8-K", "filed": "2026-02-18", "readable": true, "items": ["1.01 entry into material agreement", "3.01 delisting notice or listing-rule failure", "3.03 modification of security holder rights", "5.03 charter or bylaw amendment", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-26-049000", "form": "8-K", "filed": "2026-02-12", "readable": true, "items": ["1.01 entry into material agreement", "2.01 acquisition or disposition of assets", "2.03 new direct financial obligation", "3.02 unregistered sale of equity"]},
 {"accession": "0001193125-26-044061", "form": "S-1", "filed": "2026-02-10", "readable": false},
 {"accession": "0001193125-26-016802", "form": "8-K", "filed": "2026-01-20", "readable": true, "items": ["1.01 entry into material agreement", "2.01 acquisition or disposition of assets", "2.03 new direct financial obligation", "3.02 unregistered sale of equity"]},
 {"accession": "0001193125-26-007512", "form": "424B5", "filed": "2026-01-08", "readable": false},
 {"accession": "0001193125-26-004748", "form": "424B5", "filed": "2026-01-06", "readable": false},
 {"accession": "0001193125-25-331124", "form": "S-1", "filed": "2025-12-23", "readable": false},
 {"accession": "0001193125-25-325078", "form": "8-K", "filed": "2025-12-18", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-25-317753", "form": "S-1", "filed": "2025-12-12", "readable": false},
 {"accession": "0001193125-25-308216", "form": "8-K", "filed": "2025-12-04", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0001193125-25-283285", "form": "10-Q", "filed": "2025-11-14", "readable": true},
 {"accession": "0001193125-25-270080", "form": "8-K", "filed": "2025-11-06", "readable": true, "items": ["1.01 entry into material agreement", "2.01 acquisition or disposition of assets", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-25-253918", "form": "8-K", "filed": "2025-10-29", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-25-233623", "form": "8-K", "filed": "2025-10-07", "readable": true, "items": ["1.01 entry into material agreement", "3.01 delisting notice or listing-rule failure", "5.02 director or officer departure/appointment"]},
 {"accession": "0001193125-25-215637", "form": "424B5", "filed": "2025-09-24", "readable": false},
 {"accession": "0001193125-25-215638", "form": "424B5", "filed": "2025-09-24", "readable": false},
 {"accession": "0001193125-25-205238", "form": "8-K", "filed": "2025-09-17", "readable": true, "items": ["1.01 entry into material agreement", "8.01 other events", "9.01 financial statements and exhibits"]},
 {"accession": "0001193125-25-199650", "form": "S-1", "filed": "2025-09-10", "readable": false},
 {"accession": "0000950170-25-113607", "form": "8-K", "filed": "2025-09-08", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-112553", "form": "8-K", "filed": "2025-09-02", "readable": true, "items": ["1.01 entry into material agreement"]},
 {"accession": "0000950170-25-112268", "form": "S-1", "filed": "2025-08-29", "readable": false},
 {"accession": "0000950170-25-112269", "form": "S-1", "filed": "2025-08-29", "readable": false},
 {"accession": "0000950170-25-110481", "form": "8-K", "filed": "2025-08-20", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-109054", "form": "10-Q", "filed": "2025-08-14", "readable": true},
 {"accession": "0000950170-25-101001", "form": "424B5", "filed": "2025-07-31", "readable": false},
 {"accession": "0000950170-25-101002", "form": "424B5", "filed": "2025-07-31", "readable": false},
 {"accession": "0000950170-25-101000", "form": "8-K", "filed": "2025-07-31", "readable": true, "items": ["1.01 entry into material agreement", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-099248", "form": "8-K", "filed": "2025-07-28", "readable": true, "items": ["3.01 delisting notice or listing-rule failure", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-097608", "form": "8-K", "filed": "2025-07-22", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-095629", "form": "8-K", "filed": "2025-07-14", "readable": true, "items": ["5.07 shareholder vote"]},
 {"accession": "0000950170-25-093986", "form": "10-Q/A", "filed": "2025-07-03", "readable": true},
 {"accession": "0000950170-25-092326", "form": "8-K", "filed": "2025-07-01", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-092338", "form": "8-K", "filed": "2025-07-01", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-090023", "form": "8-K", "filed": "2025-06-25", "readable": true, "items": ["4.02 non-reliance on prior financial statements"]},
 {"accession": "0000950170-25-089535", "form": "8-K", "filed": "2025-06-24", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-087957", "form": "8-K", "filed": "2025-06-18", "readable": true, "items": ["7.01 Regulation FD disclosure", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-086869", "form": "S-1", "filed": "2025-06-16", "readable": false},
 {"accession": "0000950170-25-083330", "form": "S-1", "filed": "2025-06-09", "readable": false},
 {"accession": "0000950170-25-083843", "form": "8-K", "filed": "2025-06-09", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-081743", "form": "8-K", "filed": "2025-06-04", "readable": true, "items": ["1.01 entry into material agreement", "2.03 new direct financial obligation", "3.02 unregistered sale of equity", "9.01 financial statements and exhibits"]},
 {"accession": "0000950170-25-075392", "form": "10-Q", "filed": "2025-05-20", "readable": true},
 {"accession": "0000950170-25-073695", "form": "NT 10-Q", "filed": "2025-05-16", "readable": false}
]
```

### Call 2 of 4: `get_credit_market()`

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

### Call 3 of 4: `search_filing(accession="0001193125-26-310537", query="delisting notice stockholders' equity minimum bid agreement")`

Returned 5 passages, best match first.

Passage 1 of 5, starting at character 15,000:

```text
 Placement Agency Agreement, form of Placement Agent Warrant and form of Registration Rights
Agreement, copies of which are filed as exhibits to this Current Report and are incorporated herein
by reference.

This Current Report does not constitute an offer to sell any securities or a solicitation of an
offer to buy any securities, nor shall there be any sale of any securities in any state or
jurisdiction in which such an offer, solicitation or sale would be unlawful prior to registration or
qualification under the securities laws of any such state or jurisdiction.

Item 3.01 Notice of Delisting or Failure to Satisfy a Continued Listing Rule or Standard; Transfer
of Listing.

On July 17, 2026, the Company’s Common Stock traded below $0.10 during the trading day. As a result,
on July 17, 2026, the Company received a letter from the NYSE American stating that it had commenced
proceedings to delist the Company’s Common Stock from the NYSE American because the Company was not
in compliance with Section 1003(f)(v) of the NYSE American Company Guide due to the low selling
price of the Company’s Common Stock.

Under NYSE American delisting procedures, the Company has the right to a review of NYSE American’s
determination by the Listings Qualifications Panel of the NYSE American. The Company intends to
request a review hearing and appeal the decision as well as implement a reverse stock split to
regain compliance, for which it has already obtained stockholder approval.

Item 8.01 Othe
```

Passage 2 of 5, starting at character 4,000:

```text
nd the other closing conditions; (ii) to redeem the approximately $15.5 million remaining principal
amount of the outstanding December 2025 debenture, which matures in December 2026, and pay $1.25
million of convertible notes issued in connection with the acquisition of Lyocon S.r.l.; (iii) to
eliminate the recurring monthly amortization and related equity-line share-issuance pressure
associated with the outstanding debenture and halt use of the Company's equity line for at least 90
days, subject to the terms and exceptions in the definitive offering agreements; and (iv) to support
acquisition, working-capital and near-term execution requirements for the Company's integrated
Defense & Security platform.

The Purchase Agreement

In connection with the Offering, the Company entered into a Securities Purchase Agreement (the
“Purchase Agreement”) with certain institutional and retail investors (the “Purchasers”). Pursuant
to the Purchase Agreement, the Company agreed not to issue, offer, sell, grant or dispose of (or
announce any issuance, offer, sale, grant or other disposition of) any shares of Common Stock or
file any new registration statement, subject to certain exceptions, until the 90th day after the
later of (i) the date on which an amendment to the Company’s Certificate of Incorporation is filed
with the Secretary of State of the State of Delaware and becomes effective that increases the number
of authorized shares of Common Stock following receipt of stockholder approva
```

Passage 3 of 5, starting at character 7,000:

```text
ovenants contained in the Purchase Agreement were made only for the purposes of such agreement and
as of specific dates, were solely for the benefit of the parties to such agreement and may be
subject to limitations agreed upon by the contracting parties.

Pre-Funded Warrants

The Pre-Funded Warrants have an exercise price of $0.0001 per share, are exercisable immediately,
expire when exercised in full, and may be exercised by cashless exercise. Subject to the beneficial
ownership limitations set forth in the Pre-Funded Warrants, a holder is entitled to vote on an
as-exercised basis at any meeting of the stockholders of the Company while the Pre-Funded Warrant
(or any portion thereof) remains outstanding. A holder will be entitled to vote, together with the
holders of Common Stock as a single class, the number of votes equal to the number of Pre-Funded
Warrant Shares the holder would be entitled to receive upon valid exercise of the Pre-Funded Warrant
as of the record date. A holder will not have the right to exercise any portion of the Pre-Funded
Warrants if the holder (together with its affiliates) would beneficially own in excess of 9.99% of
the number of shares of Common Stock outstanding immediately after giving effect to the exercise, as
such percentage ownership is determined in accordance with the terms of the Pre-Funded Warrants.

The Certificate of Designations and Terms of the Series B Preferred Stock

Ranking. The Series B Preferred Stock, with respect to the paym
```

Passage 4 of 5, starting at character 9,000:

```text
untary or Mandatory Conversion; Mandatory Conversion Payment. Pursuant to the Certificate of
Designations, beginning on the 45th day after the date of issuance of shares of Series B Preferred
Stock, each share of Series B Preferred Stock will be convertible into shares of Common Stock
determined by dividing the stated value of $100 per share of Series B Preferred Stock (subject to
certain adjustments as set forth in the Certificate of Designations) by the lower of the two closing
bid prices of the Common Stock in the two days prior to the date of such conversion. Beginning on
the 45th day after the date of issuance of shares of Series B Preferred Stock, the Company has the
option to require a holder to convert such holder’s shares of Series B Preferred Stock and, at the
time of any mandatory conversion at the Company’s election or voluntary conversion, pay the Company
a mandatory conversion payment in an amount equal to the number of Conversion Shares being issued
multiplied by the per unit subscription amount if the following conditions are met: (i) registration
statements covering all securities issued or issuable pursuant to the Purchase Agreement, including
all Pre-Funded Warrant Shares and Conversion Shares, are effective and available for the resale of
all of such shares, (ii) there are available a sufficient number of authorized and unissued shares
of Common Stock necessary for issuance upon conversion of all outstanding shares of Series B
Preferred Stock or exercise o
```

Passage 5 of 5, starting at character 16,000:

```text
with Section 1003(f)(v) of the NYSE American Company Guide due to the low selling price of the
Company’s Common Stock.

Under NYSE American delisting procedures, the Company has the right to a review of NYSE American’s
determination by the Listings Qualifications Panel of the NYSE American. The Company intends to
request a review hearing and appeal the decision as well as implement a reverse stock split to
regain compliance, for which it has already obtained stockholder approval.

Item 8.01 Other Events.
The Company issued a press release for the closing of the Offering on July 17, 2026, a copy of which
is furnished as Exhibit 99.1 hereto and is incorporated by reference.

Item 9.01 Financial Statements and Exhibits.
(d) Exhibits.

Exhibit
No.

Description

1.1

Form of Placement Agency Agreement, between the Registrant and Joseph Gunnar & Co., LLC (filed as
Exhibit 1.1 to the Registrant’s Registration Statement on Form S-1 filed on July 13, 2026 (No.
333-297408) and incorporated herein by reference)

3.1*

Certificate of Designations of Series B Preferred Stock of the Company

4.1

Form of Pre-Funded Common Stock Purchase Warrant (filed as Exhibit 4.24 to the Registrant’s
Registration Statement on Form S-1 filed on July 13, 2026 (No. 333-297408) and incorporated herein
by reference)

4.2

Form of Placement Agent’s Purchase Warrant (filed as Exhibit 4.25 to the Registrant’s Registration
Statement on Form S-1 filed on July 13, 2026 (No. 333-297408) and incorporated herein by r
```

### Call 4 of 4: `search_filing(accession="0001193125-26-232836", query="substantial doubt going concern cash working capital")`

Returned 5 passages, best match first.

Passage 1 of 5, starting at character 296,000:

```text
included herein.
We anticipate that we will incur net losses for the foreseeable future and, even if we generate
revenue, there is no guarantee that we will ever become profitable. While we are pursuing a
Transformation Plan intended to address aspects of our financial condition and operations, there can
be no assurance that these efforts will be successful or that they will alleviate the substantial
doubt regarding our ability to continue as a going concern. For additional information, refer to
Note 1 to the condensed consolidated financial statements included herein, for the Company’s
evaluation of the events and conditions and its plans regarding the going concern matter.
Until we can generate sufficient revenue, we plan to finance our business with the proceeds from the
issuance and sale of debt or equity securities, including sales pursuant to the SEPA, or borrowings
under credit facilities. There is no assurance our management's plans to obtain additional debt or
equity financing or credit facilities will be successfully implemented or implemented on terms
favorable to us.
The further development of our products, commencement of commercial operations and expansion of our
business will require a significant amount of cash for expenditures. Our ability to successfully
manage this growth will depend on many factors, including our working capital needs, the
availability of equity or debt financing and, over time, our ability to generate cash flows from
operations.

57

Tabl
```

Passage 2 of 5, starting at character 295,000:

```text
tions are not sufficient to fund our current operating model and expansion plans. As of January 31,
2025, we were also required to redeem the Preferred Stock as permitted by law in cash at an amount
equal to $10.00 per share. Notwithstanding the foregoing, we are not required to redeem any shares
of Preferred Stock to the extent we do not have legally available funds to effect such redemption.
From inception through March 31, 2026, we have incurred operating losses and negative cash flows
from operating activities. For the three months ended March 31, 2026 and 2025, we have incurred net
losses of $459,898 and $16,611,425, respectively, and we have an accumulated deficit of $200,939,729
as of March 31, 2026. The net loss for the three months ended March 31, 2025 included $10,398,050 of
non-cash interest expense recognized on remeasurement of the preferred stock liability. For
additional information on this interest expense, see Note 11 to the condensed consolidated financial
statements included herein.
We anticipate that we will incur net losses for the foreseeable future and, even if we generate
revenue, there is no guarantee that we will ever become profitable. While we are pursuing a
Transformation Plan intended to address aspects of our financial condition and operations, there can
be no assurance that these efforts will be successful or that they will alleviate the substantial
doubt regarding our ability to continue as a going concern. For additional information, refer to
```

Passage 3 of 5, starting at character 28,000:

```text
ing into complementary domains such as defense-tech, security, and operational resilience solutions.
The Company anticipates that it will incur net losses for the foreseeable future and, even if it
increases its revenue, there is no guarantee that it will ever become profitable.
Until the Company can generate sufficient revenue, it plans to finance its business with the
proceeds from the issuance and sale of debt or equity securities and borrowings under credit
facilities, including sales pursuant to its standby equity purchase agreement (“SEPA”) with the SEPA
Investor, each defined and further described in Note 13. There is no assurance that management's
plans to obtain additional debt or equity financing or credit facilities will be successfully
implemented or implemented on terms favorable to the Company.
The Company has identified conditions that raise substantial doubt about its ability to continue as
a going concern within 12 months from the issuance of these condensed consolidated financial
statements, including historical operating losses, negative cash flows from operations, significant
debt service obligations, and reliance on external financing.
Management's plans to address these conditions involve a combination of available liquidity
resources and financing strategies, including existing cash, potential monetization of financial
assets, and access to financing arrangements. Execution of these plans depends on various
assumptions and external factors, including ma
```

Passage 4 of 5, starting at character 294,000:

```text
ity of a company to generate sufficient cash flows to meet the cash requirements of its business
operations, including working capital needs, debt service, acquisitions, contractual obligations,
and other commitments. As of the date of this Quarterly Report, we have yet to generate meaningful
revenue from our business operations and have funded capital expenditure and working capital
requirements through debt and equity financing.
As of March 31, 2026, we had cash and cash equivalents of $8,267,110 as compared to $24,661,284 as
of December 31, 2025. During the three months ended March 31, 2026, our principal sources of
liquidity were gross cash proceeds of (i) $11,994,929 related to the February 2026 Offering, as
further described in Note 11 to the condensed consolidated financial statements, (ii) $2,172,771
under the SEPA, as further described in Note 13 to the condensed consolidated financial statements,
and (iii) $764,018 of proceeds from warrant exercises. Our cash flows from operations are not
sufficient to fund our current operating model and expansion plans. As of January 31, 2025, we were
also required to redeem the Preferred Stock as permitted by law in cash at an amount equal to $10.00
per share. Notwithstanding the foregoing, we are not required to redeem any shares of Preferred
Stock to the extent we do not have legally available funds to effect such redemption.
From inception through March 31, 2026, we have incurred operating losses and negative cash flows
from o
```

Passage 5 of 5, starting at character 31,000:

```text
t, the acquisition of Lyocon and the expansion of the Company's laser business and the development
and commercialization of capabilities with Maddox under the Maddox Agreement (as defined in Note
4)—would establish a scaled, integrated operating platform capable of generating sustainable
revenues and improved liquidity, aligned with market demand.

8

Table of Contents

Management believes that the actions described above could significantly reduce the conditions that
raise substantial doubt of the Company’s ability to continue as a going concern. However,
substantial doubt about the Company's ability to continue as a going concern remains.
NYSE Regulation Notice of Noncompliance
On April 29, 2025, the Company received a Notice of Noncompliance from NYSE Regulation indicating
that the Company was not in compliance with Section 1003(a)(i) of the NYSE American LLC Company
Guide (the “Company Guide”), which requires a company to maintain stockholders’ equity of $2,000,000
or more if it has reported losses from continuing operations or net losses in two of its three most
recent fiscal years. As of March 31, 2026 and December 31, 2025, total stockholders’ equity
(deficit) was $2,172,572 and $(15,182,173), respectively.
As required by the Company Guide, the Company submitted a detailed plan on May 29, 2025. The
detailed plan advised NYSE Regulation of actions the Company has taken or will take to regain
compliance with the continued listing standards by the compliance deadline of O
```

## 5. The model's answer: its finding

```text
RISK LEVEL: severe

SUMMARY
Nuburu shows a company that has lost control of its situation. Over the past 15 months it has done a
continuous string of dilutive financings, received repeated NYSE American listing notices, and is
now facing delisting proceedings. The credit backdrop is benign, so the stress comes from the
company itself. The Baa spread is 1.67 points, at the 17th percentile of the last ten years.

Key facts:
- **Going concern:** The Q1 2026 10-Q, filed 2026-05-20 after an NT 10-Q on 2026-05-18, says
substantial doubt remains. It cites operating losses, negative operating cash flow, significant debt
service and reliance on external financing.
- **Cash:** Cash fell from $24.7M at year-end 2025 to $8.3M at 2026-03-31, even after about $12M
raised in the February 2026 offering. Q1 stockholders' equity was only $2.2M, against a deficit of
$15.2M at year-end.
- **Financing:** There were more than 15 financing 8-Ks since mid-2025, many with item 2.03 debt
obligations and 3.02 unregistered equity sales. There were also repeated S-1 and 424B5 filings, a
standby equity purchase agreement (SEPA, an equity line), and convertible debentures with monthly
amortization.
- **July 2026 raise:** A July 2026 offering used Series B preferred convertible at the lower of two
recent closing bids, with a 90-day issuance lockup. It was partly meant to redeem about $15.5M of
debenture and halt use of the equity line.
- **Listing:** On 2026-07-17 NYSE American started delisting proceedings because the stock traded
below $0.10. The company plans to appeal and do a reverse split. There were earlier 3.01 notices in
July 2025, October 2025, February 2026 and May 2026.
- **Accounting:** An 8-K Item 4.02 non-reliance notice in June 2025 and a 10-Q/A in July 2025 point
to restatement. There were also NT 10-Q filings in both May 2025 and May 2026.
- **Other:** There was a March 2026 5.02 officer or director departure, and the company is acquiring
businesses (Lyocon, Maddox) while distressed.

The pattern is survival financing with toxic, dilutive terms, which is not routine housekeeping.

EVIDENCE
1. Source: 0001193125-26-310537 (quote found in the filing)
   Quote: the Company received a letter from the NYSE American stating that it had commenced
   proceedings to delist the Company’s Common Stock from the NYSE American because the Company was
   not in compliance with Section 1003(f)(v)
   Why it matters: Delisting proceedings started because the stock traded below $0.10. That signals
   extreme dilution and collapsed equity value.

2. Source: 0001193125-26-232836 (quote found in the filing)
   Quote: substantial doubt about the Company's ability to continue as a going concern remains.
   Why it matters: Management itself acknowledges going-concern doubt.

3. Source: 0001193125-26-232836 (quote found in the filing)
   Quote: we had cash and cash equivalents of $8,267,110 as compared to $24,661,284 as of December
   31, 2025
   Why it matters: Cash fell by two-thirds in one quarter despite new capital raised.

4. Source: 0001193125-26-310537 (quote found in the filing)
   Quote: to redeem the approximately $15.5 million remaining principal amount of the outstanding
   December 2025 debenture
   Why it matters: The company is using a dilutive raise to refinance debt, with variable-price
   convertible preferred and a halt to the equity line.

5. Source: filing_list (a figure from the data tools, so there is no text to match)
   Quote: 8-K 2025-06-25 item 4.02 non-reliance; NT 10-Q 2025-05-16 and 2026-05-18
   Why it matters: Non-reliance and repeated late filings point to weak financial controls.

6. Source: market (a figure from the data tools, so there is no text to match)
   Quote: Baa spread 1.67 pts, 17th percentile
   Why it matters: The credit backdrop is benign, so the distress is company-specific.

DATA GAPS
- Q2 2026 10-Q not yet filed, so no June 30 cash figure
- Did not read the 10-K auditor opinion or the details of the debenture terms
- Reverse split and NYSE appeal outcomes unknown
```

## 6. Quote check

Plain code then looked for each quote in the filing it cites: 4 of 4 were found.
