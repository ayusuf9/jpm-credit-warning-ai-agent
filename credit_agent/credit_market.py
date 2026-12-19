"""The credit-market backdrop: how wide corporate credit spreads are on a given date.

The series is Moody's Baa corporate bond yield minus the 10-year Treasury yield,
published daily by FRED (the St. Louis Fed's data service) under the code BAA10Y.
It is saved to cache/fred_baa10y.csv and refreshed when a later date is asked for.

The series is Moody's copyrighted data, so it is not distributed with this code:
each user fetches a copy from FRED. FRED sometimes refuses downloads by a script.
When that happens the program says how to save the file by hand, and the system
runs without the credit-market backdrop until the file is there.
"""
import bisect
import csv
import io
import sys
import urllib.request
from datetime import date, timedelta

from .dates import shift
from .settings import CACHE

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAA10Y"
MAX_AGE_DAYS = 7      # a saved copy is refreshed if it ends more than a week before the date asked for
HISTORY_MONTHS = 120  # the percentile compares the spread with the ten years before
BY_HAND = ("To add it by hand, open https://fred.stlouisfed.org/series/BAA10Y in a browser, click Max above "
           "the chart, then Download and CSV (data), and save the file as {path}")

_tried = False  # one download attempt per run of the program


def _download(path):
    req = urllib.request.Request(FRED_URL, headers={"User-Agent": "credit-early-warning-agent/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        text = r.read().decode("utf-8")
    if len(_parse(text)[0]) < 1000:  # the full history has about ten thousand rows
        raise RuntimeError("FRED returned an unexpected file")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def _parse(text):
    """(dates, values) from the FRED file, skipping the header and days with no observation."""
    dates, values = [], []
    for row in list(csv.reader(io.StringIO(text)))[1:]:
        if len(row) >= 2 and row[1] not in ("", "."):
            dates.append(row[0])
            values.append(float(row[1]))
    return dates, values


def series(asof):
    """The whole series as (dates, values), fetched from FRED if the saved copy is missing or too old."""
    global _tried
    path = CACHE / "fred_baa10y.csv"
    dates, values = _parse(path.read_text()) if path.exists() else ([], [])
    too_old = (date.fromisoformat(asof) - timedelta(days=MAX_AGE_DAYS)).isoformat()
    if (not dates or dates[-1] < too_old) and not _tried:
        _tried = True
        try:
            _download(path)
            dates, values = _parse(path.read_text())
        except Exception as e:
            have = (f"The saved copy, which ends on {dates[-1]}, is used as it is." if dates
                    else "The system runs without the credit-market backdrop.")
            print(f"note: FRED did not provide the credit-spread series ({e}). {have}\n"
                  f"      {BY_HAND.format(path=path)}", file=sys.stderr)
    if not dates:
        raise RuntimeError("the credit-spread series is not available")
    if dates[0] > shift(asof, -HISTORY_MONTHS):
        raise RuntimeError(f"the saved credit-spread series starts on {dates[0]}, but ten years of history "
                           f"before {asof} are needed. " + BY_HAND.format(path=path))
    return dates, values


def snapshot(asof):
    """The spread on `asof`, how it has moved, and where it sits against the prior ten years."""
    dates, vals = series(asof)

    def at(d):
        i = bisect.bisect_right(dates, d) - 1
        return (dates[i], vals[i]) if i >= 0 else (None, None)

    d0, v0 = at(asof)
    _, v3 = at(shift(asof, -3))
    _, v12 = at(shift(asof, -12))
    lo = bisect.bisect_left(dates, shift(asof, -HISTORY_MONTHS))
    hi = bisect.bisect_right(dates, asof)
    window = sorted(vals[lo:hi])
    pct = round(100 * bisect.bisect_right(window, v0) / len(window)) if window else None
    return {"series": "Moody's Baa yield minus 10-year Treasury", "date": d0, "spread_pct_points": v0,
            "change_3m": round(v0 - v3, 2), "change_12m": round(v0 - v12, 2), "percentile_vs_prior_10y": pct}
