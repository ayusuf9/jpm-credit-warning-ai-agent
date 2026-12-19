"""Small client for SEC EDGAR (standard library only).

The SEC asks every automated client to say who it is. Put your name and e-mail
in SEC_USER_AGENT (see `.env.example`); the SEC refuses scripts that do not.
The client stays under the SEC's limit of 10 requests a second.
"""
import gzip
import json
import os
import threading
import time
import urllib.error
import urllib.request

MAX_PER_SEC = 8  # the SEC's fair-access limit is 10 requests a second

_lock = threading.Lock()
_last = [0.0]


def user_agent():
    ua = os.environ.get("SEC_USER_AGENT", "").strip()
    if not ua:
        raise RuntimeError("SEC_USER_AGENT is not set. Put your name and e-mail in the .env file "
                           "(see .env.example); the SEC asks for them before it serves filings.")
    return ua


def _throttle():
    with _lock:
        wait = _last[0] + 1.0 / MAX_PER_SEC - time.time()
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()


def get(url, retries=4):
    """Return the response body as bytes, or None if the page does not exist (404)."""
    headers = {"User-Agent": user_agent(), "Accept-Encoding": "gzip"}
    for attempt in range(retries):
        _throttle()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                body = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    body = gzip.decompress(body)
                return body
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 403 and "data.sec.gov" not in url:
                raise RuntimeError("The SEC refused the request. Check that SEC_USER_AGENT in .env holds "
                                   "a real name and e-mail, then run again.") from e
            time.sleep(2 ** attempt * 2)
        except Exception:
            time.sleep(2 ** attempt * 2)
    raise RuntimeError(f"failed after {retries} tries: {url}")


def get_json(url):
    body = get(url)
    return None if body is None else json.loads(body)


def find_company(query):
    """Turn a ticker (AAPL) or an SEC company number (320193) into the company number, called the CIK."""
    q = str(query).strip()
    if q.isdigit():
        return int(q)
    table = get_json("https://www.sec.gov/files/company_tickers.json") or {}
    for row in table.values():
        if str(row.get("ticker", "")).upper() == q.upper():
            return int(row["cik_str"])
    raise ValueError(f"No company with ticker {q!r} in the SEC's ticker list. Delisted firms are often missing "
                     "from it; use the company's CIK number instead (the company search on sec.gov shows it).")
