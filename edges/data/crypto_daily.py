"""Daily crypto closes from two free public sources: Bitstamp candles for BTC, Binance's archive for other coins (against USDT).
Usage: python -m edges.data.crypto_daily <dir> BTC ETH LTC ...   writes <dir>/<COIN>-USD.csv with t,c"""
import io
import sys
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx
import pandas as pd


def bitstamp(pair="btcusd", start="2014-09-17"):
    t, out = int(pd.Timestamp(start, tz="UTC").timestamp()), []
    while True:
        r = httpx.get(f"https://www.bitstamp.net/api/v2/ohlc/{pair}/", params=dict(step=86400, limit=1000, start=t), timeout=30); r.raise_for_status(); q = r.json()["data"]["ohlc"]
        out += [(int(k["timestamp"]), float(k["close"])) for k in q]
        if len(q) < 1000:
            break
        t = out[-1][0] + 86400; time.sleep(.5)
    x = pd.DataFrame(out, columns=["t", "c"]).drop_duplicates("t"); x["t"] = pd.to_datetime(x.t, unit="s"); return x


def binance(coin, start="2017-08"):
    def one(m):
        for _ in range(3):
            r = httpx.get(f"https://data.binance.vision/data/spot/monthly/klines/{coin}USDT/1d/{coin}USDT-1d-{m}.zip", timeout=30)
            if r.status_code == 404:
                return None
            if r.status_code == 200:
                z = zipfile.ZipFile(io.BytesIO(r.content)); q = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4]); q.columns = ["t", "c"]; q = q[pd.to_numeric(q.t, errors="coerce").notna()].astype(float)
                q["t"] = pd.to_datetime(q.t.where(q.t < 1e14, q.t / 1000), unit="ms"); return q
            time.sleep(2)
        raise RuntimeError(f"{coin} {m} {r.status_code}")
    months = pd.period_range(start, pd.Timestamp.now(), freq="M").astype(str)
    with ThreadPoolExecutor(4) as ex:
        q = [v for v in ex.map(one, months) if v is not None]
    return pd.concat(q).drop_duplicates("t").sort_values("t")


def main(out, coins):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for c in coins:
        x = bitstamp() if c == "BTC" else binance(c); x.to_csv(out / f"{c}-USD.csv", index=False); d = x.t.diff().dt.days
        print(c, len(x), x.t.iloc[0].date(), x.t.iloc[-1].date(), "gaps", int((d > 1).sum()), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
