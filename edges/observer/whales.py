"""Whale watch: spots a sudden burst of volume (a big player or news), logs it at once and scores what came next. Info only, nothing is sent.

Burst (E189, frozen): 5 minutes trade >= 8x the median 5 minutes of the previous 24h and price moves >= 3 standard deviations; first in 4h.
Tested on Bitcoin 2023-07..2026-12: the next 4h were "big" 36-40% of the time (21% normally), and price was further the same way 4h later
only 46% of the time (2020-26). So it says "something started", never "buy" or "sell". Gold and silver are recorded, their timing odds are untested.
Writes bigpicture/WHALES.md and bigpicture/whales.json. Usage: python -m edges.observer.whales <state_dir>"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import httpx
import numpy as np
import pandas as pd

MK = {"BTCUSD": ("BTC-USDT-SWAP", "Bitcoin"), "XAUUSD": ("XAU-USDT-SWAP", "Gold"), "XAGUSD": ("XAG-USDT-SWAP", "Silver")}
M = pd.Timedelta("1min")


def minutes(c, inst, end=None, need=1800):
    """last `need` closed minutes: o h l c usd volume"""
    rows, after = [], None if end is None else int(end.timestamp() * 1000)
    while len(rows) < need:
        p = dict(instId=inst, bar="1m", limit="100"); p.update({"after": after} if after else {})
        d = c.get("https://www.okx.com/api/v5/market/history-candles", params=p).json().get("data") or []
        if not d:
            break
        rows += [(int(k[0]), *map(float, k[1:5]), float(k[7])) for k in d if k[8] == "1"]; after = int(d[-1][0]); time.sleep(.11)
    x = pd.DataFrame(rows, columns=["t", "o", "h", "l", "c", "qv"]).drop_duplicates("t").sort_values("t")
    x.index = pd.to_datetime(x.pop("t"), unit="ms", utc=True)
    return x


def find(x):
    v = x.qv.rolling(5).sum(); r = x.c / x.c.shift(5) - 1
    med = v.shift(5).rolling(1440, min_periods=720).median(); sd = r.shift(5).rolling(1440, min_periods=720).std()
    b = x[(v >= 8 * med) & (r.abs() >= 3 * sd) & (med > 0)].index
    return [dict(t=str(t), side=int(np.sign(r[t])), price=float(x.c[t]), move_pct=round(float(r[t]) * 100, 2), times=round(float(v[t] / med[t]), 1), usd_m=round(float(v[t]) / 1e6, 1)) for t in b]


def score(e, bars):
    """what the 4h after the burst did, from the bot's own 15m candles"""
    t = pd.Timestamp(e["t"]); a = (t + M).ceil("15min"); g = bars[(bars.index >= a) & (bars.index < a + pd.Timedelta("4h"))]
    if len(g) < 16:
        return
    p4 = (bars.h.rolling(16).max() - bars.l.rolling(16).min()) / bars.c; need = p4[bars.index < a].iloc[-1920:].quantile(.8)
    rg = (g.h.max() - g.l.min()) / g.o.iloc[0]
    e.update(range4h_pct=round(float(rg) * 100, 2), need_pct=round(float(need) * 100, 2), big=bool(rg >= need), further4h=bool((g.c.iloc[-1] - e["price"]) * e["side"] > 0))


def main(state, now=None, get=minutes):
    live = now is None; now = now or pd.Timestamp.now(tz="UTC"); root = Path(state) / "bigpicture"; root.mkdir(parents=True, exist_ok=True)
    jf = root / "whales.json"; J = json.loads(jf.read_text()) if jf.exists() else []
    c = httpx.Client(timeout=20)
    for m, (inst, name) in MK.items():
        try:
            x = get(c, inst, None if live else now); x = x[x.index + M <= now]
        except Exception as ex:
            print("whales", m, type(ex).__name__); continue
        mine = [e for e in J if e["market"] == m]; last = pd.Timestamp(mine[-1]["t"]) if mine else None
        for e in find(x):
            t = pd.Timestamp(e["t"])
            if now - t <= pd.Timedelta("65min") and (last is None or t - last >= pd.Timedelta("4h")):    # never back-filled later than an hour
                J.append(dict(market=m, **e, seen=str(now)[:16])); last = t
        f = Path(state) / "memory" / f"{m}_bars.csv"
        if f.exists():
            b = pd.read_csv(f); b.index = pd.to_datetime(b.pop("t"), utc=True); b = b[~b.index.duplicated()].sort_index()
            for e in J:
                if e["market"] == m and "big" not in e:
                    score(e, b)
    L = ["# Whale watch", "", f"Updated {now:%Y-%m-%d %H:%M} UTC. A burst means a big player or news just hit the market. It does not say which way price goes next.", "",
         "Tested on Bitcoin: after a burst the next 4 hours were big 36-40% of the time (21% normally), but price went further the same way only 46% of the time.", "",
         "| When (UTC) | Market | Move in 5 min | Volume vs normal | Next 4h |", "|---|---|---|---|---|"]
    for e in J[::-1][:25]:
        aft = "waiting" if "big" not in e else f"{'BIG' if e['big'] else 'normal'} ({e['range4h_pct']}%), {'went further' if e['further4h'] else 'did not go further'}"
        L.append(f"| {e['t'][5:16]} | {MK[e['market']][1]} | {'UP' if e['side'] > 0 else 'DOWN'} {abs(e['move_pct'])}% | {e['times']:.0f}x (${e['usd_m']}M) | {aft} |")
    for m, (_, name) in MK.items():
        s = [e for e in J if e["market"] == m and "big" in e]
        if s:
            L += ["", f"{name} live record: {len(s)} scored, {np.mean([e['big'] for e in s]) * 100:.0f}% big, {np.mean([e['further4h'] for e in s]) * 100:.0f}% went further."]
    tmp = jf.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(jf); (root / "WHALES.md").write_text("\n".join(L) + "\n")
    print(f"whales: {len(J)} logged"); return J


if __name__ == "__main__":
    main(sys.argv[1])
