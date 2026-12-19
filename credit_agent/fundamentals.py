"""Financial statement data as it was known on a given date, and the Altman Z''-score.

The numbers come from the SEC's XBRL "company facts". Every fact carries the date
it was filed, so `snapshot(facts, asof)` uses only numbers that were public on
`asof`.

Z'' (Altman's score for non-manufacturers; it needs no share price):
    Z'' = 6.56*WC/TA + 3.26*RE/TA + 6.72*EBIT/TA + 1.05*BookEquity/TotalLiabilities
    distress zone: Z'' < 1.1     grey zone: 1.1 to 2.6     safe zone: > 2.6
"""
from datetime import date

from . import sec

# For each item, the first XBRL tag that has data is used.
STOCK = {  # balance-sheet amounts on a date
    "assets": ["Assets"],
    "liabilities": ["Liabilities"],
    "current_assets": ["AssetsCurrent"],
    "current_liabilities": ["LiabilitiesCurrent"],
    "retained_earnings": ["RetainedEarningsAccumulatedDeficit"],
    "equity": ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue",
             "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
}
FLOW = {  # amounts for a full fiscal year
    "ebit": ["OperatingIncomeLoss"],
    "net_income": ["NetIncomeLoss", "ProfitLoss"],
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"],
    "interest_expense": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"],
    "cfo": ["NetCashProvidedByUsedInOperatingActivities"],
}


def load(cik):
    """All US-GAAP facts the company has reported (one request to data.sec.gov)."""
    d = sec.get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")
    return (d or {}).get("facts", {}).get("us-gaap", {})


def _days(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def _latest(facts, tags, asof, annual):
    best = None
    for tag in tags:
        for f in facts.get(tag, {}).get("units", {}).get("USD", []):
            if f.get("filed", "9999") > asof:
                continue  # not yet public on the as-of date
            if annual:
                if "start" not in f or not 340 <= _days(f["start"], f["end"]) <= 380:
                    continue
            elif "start" in f:
                continue
            # the latest period; among restatements of a period, the latest one filed by the as-of date
            key = (f["end"], f["filed"])
            if best is None or key > best[0]:
                best = (key, f["val"])
        if best:
            break
    return (best[1], best[0][0]) if best else (None, None)


def snapshot(facts, asof):
    """Statement data known on `asof` (YYYY-MM-DD), plus the Z''-score."""
    out = {"asof": asof}
    for name, tags in STOCK.items():
        out[name], end = _latest(facts, tags, asof, annual=False)
        if name == "assets":
            out["balance_sheet_date"] = end
    for name, tags in FLOW.items():
        out[name], _ = _latest(facts, tags, asof, annual=True)

    ta, tl = out["assets"], out["liabilities"]
    if tl is None and ta is not None and out["equity"] is not None:
        tl = out["liabilities"] = ta - out["equity"]
    need = [ta, tl, out["current_assets"], out["current_liabilities"], out["retained_earnings"], out["ebit"]]
    if all(v is not None for v in need) and ta > 0 and tl > 0:
        wc = out["current_assets"] - out["current_liabilities"]
        out["z2"] = round(6.56 * wc / ta + 3.26 * out["retained_earnings"] / ta
                          + 6.72 * out["ebit"] / ta + 1.05 * (ta - tl) / tl, 3)
    else:
        out["z2"] = None
    if out["balance_sheet_date"]:
        out["staleness_days"] = _days(out["balance_sheet_date"], asof)
    return out
