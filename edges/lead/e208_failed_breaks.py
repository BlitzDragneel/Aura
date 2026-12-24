"""E208 failed daily breaks (plan edges/plans/E208_failed_breaks.md). Usage: python -m edges.lead.e208_failed_breaks <E193 dir> <E197 dir> <E200 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e207_btc_after_nas import coin
from edges.lib import bt

PLAN = "f48c61a4a8e37541f7e8b91256042370"
V = {"L5": (1, 5), "L10": (1, 10), "S5": (-1, 5), "S10": (-1, 10)}; cut = lambda y: np.digitize(y, [2012, 2019])
MAIN = {"NAS100": ("NDX", 3, .065), "US30": ("DJI", 3, .065), "Gold": ("GCF", 4, .065), "Silver": ("SIF", 10, .065)}


def signal(c, side):
    """True on the first close back inside within 3 days of a close beyond the previous 20 closes"""
    x = side * c.values; lv = pd.Series(x).rolling(20).min().shift().values; out = np.zeros(len(x), bool); level = np.nan; age = 99
    for i in range(20, len(x)):
        if age <= 3 and x[i] > level: out[i] = True; age = 99
        elif x[i] < lv[i]:
            if age > 3: level = lv[i]                 # a deeper low within the window keeps the level first broken, but restarts the 3 days
            age = 0
        age += 1
    return out


def prep(c, cost, fin):
    r = c.pct_change(); y = cut(c.index.year); mu = np.array([r[(y == p) & (c.index.year >= 2005)].mean() for p in range(3)]); return dict(C=c.values, T=c.index, Y=np.asarray(c.index.year), sd=r.rolling(60).std().values, mu=mu, cost=cost / 1e4, fin=fin, sig={s: signal(c, s) for s in (1, -1)})


def run(m, sig, side, h):
    C, T = m["C"], m["T"]; I = []; free = 0
    for i in np.flatnonzero(sig):
        if i >= free and i + h < len(C) and m["sd"][i] > 0 and m["Y"][i] >= 2005: I.append(i); free = i + h
    I = np.array(I, int); g = side * (C[I + h] / C[I] - 1); days = (T[I + h] - T[I]).days.values; n = g - m["cost"] - (m["fin"] / 365 * days if side > 0 else 0); y = cut(m["Y"][I]); sd = m["sd"][I]
    return pd.DataFrame(dict(time=T[I], raw=n, gross=g, days=days, net=n / sd, ex=(g - side * h * m["mu"][y]) / sd, p=y))


def bar(t):
    return all(t.net[t.p == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def s(t):
    return dict(n=len(t), sd_units=round(float(t.net.mean()), 3), t=round(float(bt.tstat_weekly(t)), 2), win=round(float((t.raw > 0).mean()), 2), bp=round(float(t.raw.mean() * 1e4), 1)) if len(t) > 4 else dict(n=len(t))


def main(z, z7, zc):
    X = {k: prep(d.load(z, f).c, c, fin) for k, (f, c, fin) in MAIN.items()}; X["Bitcoin"] = prep(coin(zc, "BTC"), 14, .11)
    U = {f: prep(d.load(z, f).c, 6, .065) for f in ("GSPC", "RUT", "GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {p.stem: prep(d.load(z7, p.stem).c, 6, .065) for p in sorted(Path(z7).glob("*.csv"))} | {p.stem: prep(coin(zc, p.stem[:-4]), 14, .11) for p in sorted(Path(zc).glob("*-USD.csv")) if p.stem != "BTC-USD"}
    g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 300
    for _ in range(n):
        o = {k: int(g.integers(60, len(m["C"]) - 60)) for k, m in X.items()}; w = [v for v, (sd, h) in V.items() if bar(pd.concat([run(m, np.roll(m["sig"][sd], o[k]), sd, h) for k, m in X.items()]))]
        for v in w: hits[v] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits, luck_draws=n, second_markets=list(U)); print(hits, len(U), "second markets")
    for v, (sd, h) in V.items():
        R = {k: run(m, m["sig"][sd], sd, h) for k, m in X.items()}; t = pd.concat(R.values()); u = pd.concat([run(m, m["sig"][sd], sd, h) for m in U.values()])
        o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=t.ex)), second=s(u), second_2019on=s(u[u.p == 2]), second_excess=s(u.assign(net=u.ex)), **{k: s(r) for k, r in R.items()})
        o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E208 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E208_failed_breaks.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    c = pd.Series([10.] * 21 + [9, 8, 9.5, 10.5, 11, 9, 8, 7]); assert list(np.flatnonzero(signal(c, 1))) == [24] and list(np.flatnonzero(signal(-c, -1))) == [24]     # level 10 broken at 21, back above at 24
    main(*sys.argv[1:])
