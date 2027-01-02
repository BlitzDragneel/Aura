"""Forward paper log of the grade-C watch-list rule "OI-confirmed move" on the gold and silver perps (E143/E144).

Rule (fixed, as tested): on a closed 15-minute bar, if the 4-hour change of open interest has z >= 2 against the last
7 days AND price moved >= 2 ATR14 over those 4 hours, follow the move. Paper trade: entry at the next bar's open,
stop 1.5 ATR, target 3 ATR, closed after 4 hours. NOT a passed rule; E145 failed to replicate it on nine other markets, so treat it as unproven. Logged to see whether it holds up.
Open interest: OKX's own XAU/XAG swap only (the backtest used Binance, which GitHub's machines can rarely reach).
State: watch/oi_okx_*.csv and watch/oi_move_okx_*.json. The older oi_*.csv and oi_move_*.json mixed two venues and are kept as they were.

Usage: python -m edges.watch.oi_move <state_dir>
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import httpx
import numpy as np
import pandas as pd

from edges.alerts import plans
from edges.alerts.notify import send

ASSETS = {"XAU": ("Gold", "XAUUSDT", "XAU-USDT-SWAP", 0.0002), "XAG": ("Silver", "XAGUSDT", "XAG-USDT-SWAP", 0.0004)}
M15 = 900_000


def oi_history(c, okx, have: pd.Series) -> tuple[pd.Series, str]:
    """OKX only. Binance's open interest is several times larger; until 23 Dec 2026 the two were mixed in one series, and
    every switch looked like a jump (21 of the 22 paper trades in oi_move_XAU/XAG.json came from that)."""
    start = int(have.index[-1]) + 1 if len(have) else int(time.time() * 1000) - 8 * 86_400_000
    rows, end = [], None
    for _ in range(30):
        p = dict(instId=okx, period="5m", limit="100")
        if end:
            p["end"] = str(end)
        d = c.get("https://www.okx.com/api/v5/rubik/stat/contracts/open-interest-history", params=p).json().get("data") or []
        if not d:
            break
        rows += [(int(x[0]), float(x[2])) for x in d if float(x[2]) > 0]      # the feed sometimes answers 0
        end = int(d[-1][0]) - 1
        if end < start:
            break
        time.sleep(0.25)
    src = "okx"
    new = pd.Series(dict(rows), dtype=float)
    s = pd.concat([have, new[new.index >= start]]) if len(have) else new
    s = s[~s.index.duplicated()].sort_index()
    return s[s.index >= time.time() * 1000 - 9 * 86_400_000], src


def candles(c, okx):
    d = c.get("https://www.okx.com/api/v5/market/candles", params=dict(instId=okx, bar="15m", limit="300")).json()["data"]
    k = pd.DataFrame([[int(x[0])] + [float(v) for v in x[1:5]] + [x[8]] for x in d], columns=["t", "o", "h", "l", "c", "done"]).sort_values("t")
    return k[k.done == "1"].set_index("t")


def signal(oi: pd.Series, k: pd.DataFrame):
    """Returns dict for the last closed bar, or None when history is too short."""
    if oi.empty or len(k) < 17 or not k.index.is_unique or not oi.index.is_unique:
        return None
    t = int(k.index[-1])
    if tuple(k.index[-17:]) != tuple(range(t-16*M15,t+M15,M15)):
        return None
    if not np.isfinite(k.iloc[-17:][["o","h","l","c"]].to_numpy()).all() or (k.iloc[-17:][["o","h","l","c"]] <= 0).any().any():
        return None
    # Publication lag is modelled at 5m. For the current bar require an actual
    # observation available by its close, not a stale forward-filled OI value.
    known = oi.index + 300_000
    if not any((known >= t) & (known < t + M15)):
        return None
    g = oi.copy()
    g.index = (g.index + 300_000) // M15 * M15            # known 5 min after its stamp; bar that contains that moment
    g = np.log(g.groupby(level=0).last())
    grid = pd.RangeIndex(int(g.index[0]), int(k.index[-1]) + M15, M15)
    g = g.reindex(grid).ffill(limit=1)
    doi = g - g.shift(16)
    if doi.notna().sum() < 336:
        return None
    z = (doi - doi.rolling(672, min_periods=336).mean()) / doi.rolling(672, min_periods=336).std()
    tr = pd.concat([k.h - k.l, (k.h - k.c.shift()).abs(), (k.l - k.c.shift()).abs()], axis=1).max(axis=1)
    atr = tr.rolling(14).mean()
    t = k.index[-1]
    r4, a, zz = k.c.iloc[-1] / k.c.iloc[-17] - 1, atr.iloc[-1], z.get(t, np.nan)
    d = int(np.sign(r4)) if (zz >= 2 and abs(r4) >= 2 * a / k.c.iloc[-1]) else 0
    return dict(bar=int(t), z_oi=round(float(zz), 2) if np.isfinite(zz) else None, r4_pct=round(r4 * 100, 3), atr=float(a), close=float(k.c.iloc[-1]), dir=d)


def step(asset, root: Path, c):
    name, sym, okx, cost = ASSETS[asset]
    w = root / "watch"
    w.mkdir(parents=True, exist_ok=True)
    hf, sf = w / f"oi_okx_{asset}.csv", w / f"oi_move_okx_{asset}.json"
    have = pd.read_csv(hf, index_col=0).oi if hf.exists() else pd.Series(dtype=float)
    oi, src = oi_history(c, okx, have)
    oi.rename("oi").to_csv(hf)
    k = candles(c, okx)
    st = json.loads(sf.read_text()) if sf.exists() else dict(asset=asset, open=None, closed=[], last_bar=0)
    msgs = []
    o = st.get("open")
    if o:  # manage the paper trade on closed bars after its entry
        if o.get("entry") is None:
            nb = k[k.index == o["bar"] + M15]
            if len(nb) == 1 and np.isfinite(nb.o.iloc[0]) and nb.o.iloc[0] > 0:
                o.pop("settlement_pending", None)
                o["entry"], o["entry_t"] = float(nb.o.iloc[0]), int(nb.index[0])
                o["stop"], o["target"] = o["entry"] - o["dir"] * 1.5 * o["atr"], o["entry"] + o["dir"] * 3 * o["atr"]
            elif len(k) and int(k.index[-1]) >= o["bar"] + M15:
                o["settlement_pending"] = "missing_exact_next_bar"
        if o.get("entry") is not None:
            due = o["entry_t"] + 16 * M15
            last = min(due, int(k.index[-1])) if len(k) else o["entry_t"] - 1
            for t in range(o["entry_t"], last + 1, M15):
                if t not in k.index:
                    o["settlement_pending"] = "missing_exact_deadline_bar" if t == due else "missing_stop_path"
                    break
                b = k.loc[t]
                if not isinstance(b, pd.Series) or any(not np.isfinite(b.get(v, np.nan)) or b[v] <= 0 for v in ("o","h","l","c")):
                    o["settlement_pending"] = "missing_stop_path"
                    break
                ex = None
                # The scheduled exit occurs at the opening of this bar, before
                # that bar's subsequent extremes. Never fabricate a late fill.
                if t > due:
                    o["settlement_pending"] = "missing_exact_deadline_bar"
                    break
                if t == due:
                    ex, why = b.o, "time"
                elif (o["dir"] == 1 and b.l <= o["stop"]) or (o["dir"] == -1 and b.h >= o["stop"]):
                    ex, why = o["stop"], "stop"
                elif t > o["entry_t"] and ((o["dir"] == 1 and b.h >= o["target"]) or (o["dir"] == -1 and b.l <= o["target"])):
                    ex, why = o["target"], "target"
                if ex is not None and np.isfinite(ex) and ex > 0:
                    o.pop("settlement_pending", None)
                    o.update(exit=float(ex), exit_t=int(t), why=why, net_pct=round(float((o["dir"] * (ex - o["entry"]) / o["entry"] - 2 * cost) * 100), 3))
                    st["closed"].append(o)
                    msgs.append(f"🧪 {name} watch-list paper trade closed ({why}): {o['net_pct']:+.2f}% after costs")
                    st["open"] = None
                    break
    o = st.get("open")
    if o and o.get("settlement_pending"):
        deadline = (o["entry_t"] + 16*M15) if o.get("entry") is not None else (o["bar"] + M15)
        if int(time.time()*1000) >= deadline + 86_400_000:
            # An unfilled or unobservable path is not a win/loss. Preserve the
            # original evidence and terminal unknown status without a price.
            st.setdefault("unverified", []).append(dict(o,unverified_at=int(time.time()*1000)))
            st["open"] = None
    sg = signal(oi, k)
    st["last"] = dict(sg or {}, oi_source=src, checked=int(time.time() * 1000))
    if sg and sg["dir"] and st.get("open") is None and sg["bar"] > st.get("last_bar", 0):
        st["open"] = dict(bar=sg["bar"], dir=sg["dir"], atr=sg["atr"], z_oi=sg["z_oi"], r4_pct=sg["r4_pct"], oi_source=src, entry=None)
        at, up = sg["close"], sg["dir"]
        st["open"]["plan"] = plans.make(pd.Timestamp.now(tz="UTC").isoformat(), f"at the next 15-minute candle's first price, near {at:,.2f}",
                                        f"open bets jumped to {sg['z_oi']} times their usual change while price moved {sg['r4_pct']:+.2f}% in 4 hours. New money may keep pushing the same way", f"at {at - up * 1.5 * sg['atr']:,.2f}",
                                        f"at {at + up * 3 * sg['atr']:,.2f}, or after 4 hours", "half of what it hopes to gain, no size set", [x.get("net_pct") for x in st["closed"]], "price should go further the same way")
        way = "up" if sg["dir"] == 1 else "down"
        opened = pd.Timestamp(sg["bar"], unit="ms", tz="UTC")
        seen = opened.strftime("%d %b %H:%M UTC")
        closed = (opened + pd.Timedelta(minutes=15)).strftime("%d %b %H:%M UTC")
        observed = pd.Timestamp.now(tz="UTC").strftime("%d %b %H:%M:%S UTC")
        msgs.append(f"🧪 {name} research observation, not an entry; fill pending. Grade C, paper only, not a passed rule (it failed on other markets). "
                    f"Open interest jumped (z {sg['z_oi']}) while price moved {sg['r4_pct']:+.2f}% in 4h; the rule leans {way}. "
                    f"15m candle opened {seen}, closed {closed}; recorded observation {observed}. Reference close {sg['close']:,.2f}, source {src}, instrument {okx}. Paper-only next-bar simulation, not a live quote.")
    if sg:
        st["last_bar"] = sg["bar"]
    cl = st["closed"]
    st["record"] = dict(n=len(cl), mean_pct=round(float(np.mean([x["net_pct"] for x in cl])), 3) if cl else None,
                        wins=sum(int(x["net_pct"] > 0) for x in cl), note="grade C watch list (E143/E144); ~50 closed trades needed for a verdict")
    sf.write_text(json.dumps(st, indent=1))
    return msgs, st


def main(state_dir):
    c = httpx.Client(timeout=20, headers={"User-Agent": "omega-watch/1.0"})
    allm = []
    for a in ASSETS:
        try:
            m, st = step(a, Path(state_dir), c)
            allm += m
            print(a, st["last"], st["record"])
        except Exception as e:  # one asset failing must not stop the other
            print(a, "error", type(e).__name__, str(e)[:200])
    if allm:
        print(send("\n\n".join(allm), c), allm)


if __name__ == "__main__":
    main(sys.argv[1])
