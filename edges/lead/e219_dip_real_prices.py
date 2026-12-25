"""E219 the dip signal at tradable CFD prices and an early call (plan edges/plans/E219_dip_real_prices.md). Usage: python -m edges.lead.e219_dip_real_prices <E193 dir> <NSXUSD minutes parquet>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "618f9936f0900a59c265836c20872e9f"
MIN = np.timedelta64(1, "m")


class Book:
    def __init__(s, z, f):
        x = pd.read_parquet(f); s.T, s.O, s.L, s.C = x.index.values.astype("datetime64[m]"), x.o.values, x.l.values, x.c.values
        s.x = d.load(z, "NDX"); s.D = np.array(s.x.index.strftime("%Y-%m-%d").tolist(), "datetime64[D]"); s.half = np.array([s.count(D, 14, 15) == 0 and s.count(D, 10, 12) > 60 for D in s.D])

    def at(s, D, hm): return D.astype("datetime64[m]") + (hm // 100 * 60 + hm % 100) * MIN
    def count(s, D, a, b): return np.searchsorted(s.T, s.at(D, b * 100)) - np.searchsorted(s.T, s.at(D, a * 100))

    def bar(s, t, slack=20):
        """index of the first bar at or after t, or None"""
        i = np.searchsorted(s.T, t); return i if i < len(s.T) and s.T[i] - t <= slack * MIN else None

    def close(s, i, hm=1559): D = s.D[i]; t = s.at(D, hm) - (180 * MIN if s.half[i] else 0 * MIN); k = np.searchsorted(s.T, t, side="right") - 1; return s.C[k] if k >= 0 and t - s.T[k] <= 5 * MIN else np.nan

    def entry(s, i, w):
        D = s.D[i]; back = 180 * MIN if s.half[i] else 0 * MIN
        if w == "1559": return s.at(D, 1559) - back
        if w == "1610": return s.at(D, 1610) - back
        if w in ("1805", "2000"): return s.at(D + (2 if D.astype(object).weekday() == 4 else 0), int(w))
        if w in ("0300n", "0931n"): return s.at(s.D[i + 1], int(w[:4]))
        return s.at(D, int(w)) - back + MIN                           # early calls buy one minute later

    def trade(s, i, w, atr, first=1):
        c, m = s.x.c.values, s.x.s5.values; e = s.bar(s.entry(i, w), 65 if w in ("1805", "2000") else 20)
        if e is None: return None
        px, stop = s.O[e], s.O[e] - 3 * atr
        for k in range(i + 1, min(i + 11, len(c))):
            if c[k] > m[k]: break
        q = s.bar(s.entry(k, "1610"), 5 * 1440)   # corrected 25 Dec 2026: the first price after the close, never 15:59, which is before the close is known
        if q is None or s.T[q] <= s.T[e]: return None
        hit = np.flatnonzero(s.L[e:q] <= stop); out, end = (min(s.O[e + hit[0]], stop), s.T[e + hit[0]]) if len(hit) else (s.O[q], s.T[q])
        days = (end.astype("datetime64[D]") - s.T[e].astype("datetime64[D]")).astype(int); g = out / px - 1; return dict(time=pd.Timestamp(s.D[i], tz="UTC"), gross=g, days=days, net=g - d.COST - d.FIN * days, k=k, stopped=bool(len(hit)))


def main(z, f):
    b = Book(z, f); x = b.x; c, s200, atr = x.c.values, x.s200.values, x.atr.values; lo, hi = np.searchsorted(b.D, np.datetime64("2010-11-16")), np.searchsorted(b.D, np.datetime64("2026-11-13"))
    m = d.rules(x)["D3"][0].values; per = {"2010-18": lambda t: t.dt.year < 2019, "2019-26": lambda t: t.dt.year > 2018}; out = {}; st = lambda q: dict(n=len(q), bp=round(q.net.mean() * 1e4, 1), t=round(float(bt.tstat_weekly(q)), 2), win=round(float((q.net > 0).mean()), 2), worst=round(q.net.min() * 100, 1), stopped=int(q.stopped.sum()))
    def sim(days, w, lag=0):
        R = []; free = 0
        for i in days:
            if i >= free:
                t = b.trade(i, w, atr[i - lag])
                if t: R.append(dict(t, i=i)); free = t["k"]
        return pd.DataFrame(R)
    off = [i for i in range(lo, hi) if m[i]]; base = sim(off, "1559"); keep = set(base.i)
    W = {w: sim(off, w) for w in ("1559", "1610", "1805", "2000", "0300n", "0931n")}
    common = set.intersection(*(set(r.i) for r in W.values())); print("signals", len(off), "trades", len(base), "with every entry time", len(common), "half days", int(b.half[lo:hi].sum()))
    for w, r in W.items(): r = r[r.i.isin(common)]; out[f"A {w}"] = {p: st(r[g(r.time)]) for p, g in per.items()}
    for w in ("1530", "1545", "1555"):
        calls = []
        for i in range(lo + 1, hi):
            a, y = b.close(i, int(w)), b.close(i - 1)
            if not (a > 0 and y > 0) or not (c[i - 1] < c[i - 2] < c[i - 3]): continue
            e = c[i - 1] * a / y
            if e < c[i - 1] and e > (s200[i] * 200 - c[i] + e) / 200: calls.append(i)
        r = sim(calls, w, 1); C = pd.Series(pd.to_datetime(b.D[calls])); F = pd.Series(pd.to_datetime(b.D[off])); o = out[f"B {w}"] = {}
        for p, g in per.items():
            A = {i for i, q in zip(calls, g(C)) if q}; B = {i for i, q in zip(off, g(F)) if q}; o[p] = dict(st(r[g(r.time)]), calls=len(A), confirmed=round(len(A & B) / len(A), 3), signals=len(B), caught=round(len(A & B) / len(B), 3))
    out["official 1559, all trades"] = {p: st(base[g(base.time)]) for p, g in per.items()}
    for k, v in out.items(): print(k); [print("   ", p, q) for p, q in v.items()]
    bt.log_attempt(PLAN, "E219 timing study", "all", out); (d.ROOT / "results" / "E219_dip_real_prices.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
