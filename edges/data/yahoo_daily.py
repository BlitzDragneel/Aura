"""Daily bars from Yahoo, politely: one request at a time, waits after a 429, never works around a limit.
Usage: python -m edges.data.yahoo_daily <dir> ^NDX ^VIX GC=F ...   (keeps files it already has; delete a file to refresh it)"""
import sys
import time
from pathlib import Path

import httpx
import pandas as pd


def name(s):
    return s.strip("^").replace("=F", "F")


def fetch(s):
    r = httpx.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{s}", params=dict(period1=0, period2=int(time.time()), interval="1d"), headers={"User-Agent": "python-httpx"}, timeout=30)
    if r.status_code != 200:
        return r.status_code, None
    j = r.json()["chart"]["result"][0]; q = j["indicators"]["quote"][0]
    x = pd.DataFrame(dict(t=pd.to_datetime(j["timestamp"], unit="s", utc=True).tz_convert(j["meta"]["exchangeTimezoneName"]).date, o=q["open"], h=q["high"], l=q["low"], c=q["close"])).dropna()
    return 200, x[~x.t.duplicated()]


def main(out, symbols):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for s in symbols:
        f = out / f"{name(s)}.csv"
        for _ in range(4):
            if f.exists():
                break
            code, x = fetch(s)
            if x is None:
                print(s, code, flush=True)
                if code != 429:
                    break
                time.sleep(30); continue
            x.to_csv(f, index=False); print(s, len(x), x.t.iloc[0], x.t.iloc[-1], flush=True); time.sleep(5)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
