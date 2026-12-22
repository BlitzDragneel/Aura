"""E183 volume-confirmed range breaks and volume pressure (plan edges/plans/E183_volume_accum_dist.md).
Usage: python -m edges.lead.e183_volume_accum_dist <dir of Binance monthly kline zips>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt

ROOT = Path(__file__).resolve().parents[1]
PLAN = "04943a21b4dc69e035f312faaeee188b"
SPREAD = dict(BTCUSD=10.0, XAUUSD=0.20, XAGUSD=0.03, NAS100=1.5, US30=2.0)


def perp(d, s, tf):
    out = []
    for f in sorted(Path(d).glob(f"{s}-{tf}-*.zip")):
        x = pd.read_csv(f, header=None, usecols=range(6), dtype=str)
        out.append(x[x[0].str.isdigit()].astype(float))
    x = pd.concat(out); x.columns = list("tohlcv")
    x.index = pd.to_datetime(x.t, unit="ms", utc=True)
    return x


def yahoo(k):
    x = pd.read_csv(ROOT / "data" / f"yahoo_1h_{k}.csv")
    x.index = pd.DatetimeIndex(pd.to_datetime(x["t"], utc=True))
    return x


def clean(x):
    x = x[list("ohlcv")].dropna().sort_index()
    return x[(x.v > 0) & ~x.index.duplicated()]


def signals(x):
    o, h, l, c, v = (x[k] for k in "ohlcv")
    pc = c.shift()
    atr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1).rolling(14).mean()
    a = atr.shift(9)                                   # known before the range began
    hi, lo = h.shift().rolling(8).max(), l.shift().rolling(8).min()
    trend = (c.shift(9) - c.shift(17)) / a
    ratio = v / v.shift().rolling(8).mean()
    ok = (hi - lo) <= 3 * a
    brk = np.where(ok & (c > hi), 1, np.where(ok & (c < lo), -1, 0))
    rev = (brk != 0) & (np.sign(trend) == -brk) & (trend.abs() >= 1.5)
    far = np.where(brk == 1, np.minimum(lo, c - .5 * a), np.maximum(hi, c + .5 * a))
    up, dn = c > o, c < o
    p = (v.where(up).rolling(24, min_periods=5).mean() / v.where(dn).rolling(24, min_periods=5).mean())
    st = np.where(p > 1.3, 1, np.where(p < 1 / 1.3, -1, 0))
    flip = np.where(st != np.r_[0, st[:-1]], st, 0)
    return {"A1": (np.where(rev & (ratio >= 2), brk, 0), far, 2, 24), "A2": (np.where(ratio >= 2, brk, 0), far, 2, 24),
            "A0": (np.where(rev & (ratio < 1.2), brk, 0), far, 2, 24), "B": (flip, (c - 2 * atr * flip).values, None, 8)}


def trades(x, sig, stop, rr, hold, spread):
    O, H, L, C = (x[k].values for k in "ohlc")
    rows, free = [], 0
    for i in np.flatnonzero(sig):
        j = i + 1
        if j < free or j + hold >= len(x) or not np.isfinite(stop[i]):
            continue
        d, e, s = sig[i], O[j], stop[i]
        risk = (e - s) * d
        if risk <= 0:
            continue
        tg = e + d * rr * risk if rr else None
        px, k = O[j + hold], j + hold
        for q in range(j, j + hold):
            if (L[q] <= s) if d == 1 else (H[q] >= s):
                px, k = (min(s, O[q]) if d == 1 else max(s, O[q])), q; break
            if tg and ((H[q] >= tg) if d == 1 else (L[q] <= tg)):
                px, k = tg, q; break
        free = k + 1
        rows.append((x.index[i], d, ((px - e) * d - spread) / risk, (px - e) * d / risk))
    return pd.DataFrame(rows, columns=["time", "d", "net", "gross"])


def st(t):
    return dict(n=len(t), R=round(float(t.net.mean()), 3), gross=round(float(t.gross.mean()), 3), win=round(float((t.net > 0).mean()), 3), t=round(float(bt.tstat_weekly(t)), 2)) if len(t) > 9 else dict(n=len(t))


def main(d):
    sets = {tf: {n: clean(perp(d, s, tf)) for n, s in (("BTCUSD", "BTCUSDT"), ("XAUUSD", "XAUUSDT"), ("XAGUSD", "XAGUSDT"))} for tf in ("15m", "1h")}
    sets["1h"].update(NAS100=clean(yahoo("NQ")), US30=clean(yahoo("YM")))
    out = {}
    for tf, mk in sets.items():
        T = []
        for m, x in mk.items():
            print(tf, m, len(x), x.index[0], x.index[-1])
            for r, (sig, stop, rr, hold) in signals(x).items():
                t = trades(x, sig, np.asarray(stop), rr, hold, SPREAD[m]).assign(m=m, r=r)
                if m == "BTCUSD":
                    t["p"] = np.where(t.time < "2024", "20-23", np.where(t.time < "2026", "24-25", "26"))
                else:
                    t["p"] = np.where(t.time < x.index[len(x) // 2], "h1", "h2")
                T.append(t)
        T = pd.concat(T)
        for r, g in T.groupby("r"):
            e = dict(all=st(g), markets={m: st(q) for m, q in g.groupby("m")}, periods={f"{m} {p}": st(q) for (m, p), q in g.groupby(["m", "p"])})
            out[f"{r} {tf}"] = e
            bt.log_attempt(PLAN, f"E183 {r} {tf}", "all", e["all"])
    for k, e in out.items():
        ok = e["all"]["R"] > 0 and e["all"]["t"] >= 2.5 and sum(q.get("R", -1) > 0 for q in e["markets"].values()) >= 3 and all(q.get("R", -1) > 0 for n, q in e["periods"].items() if n.startswith("BTC"))
        e["PASS"] = bool(ok and (not k.startswith("A1") or e["all"]["R"] > out[k.replace("A1", "A0")]["all"]["R"]))
        print("\n", k, "PASS" if e["PASS"] else "FAIL", e["all"])
        for n, q in {**e["markets"], **e["periods"]}.items():
            print("   ", n, q)
    (ROOT / "results" / "E183_volume_accum_dist.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
