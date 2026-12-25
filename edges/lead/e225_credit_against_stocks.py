"""E225 junk bonds against stocks (plan edges/plans/E225_credit_against_stocks.md). Usage: python -m edges.lead.e225_credit_against_stocks <Yahoo json dir: HYG IEI JNK> <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "b75dea3390fc5db2e775a863b766bac1"
V = {"WARN": (-1, 10), "EASE": (1, 10), "LAG+": (1, 5), "LAG-": (-1, 5)}; END = "2026-12-25"; cut = lambda T: np.digitize(T.year, [2014, 2020]); s = lambda q: {k: float(v) for k, v in d.st(q).items() if k in ("n", "bp", "t", "win", "worst")}


def fund(z, k):
    r = json.load(open(Path(z) / f"{k}.json"))["chart"]["result"][0]; i = (pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York")).strftime("%Y-%m-%d"); x = pd.Series(r["indicators"]["adjclose"][0]["adjclose"], pd.DatetimeIndex(i.tolist())).dropna(); return x[~x.index.duplicated()]
def index(z, k): c = d.load(z, k).c; c.index = pd.DatetimeIndex(c.index.strftime("%Y-%m-%d").tolist()); return c[~c.index.duplicated()]


def signals(lc, li):
    """boolean arrays per version from log credit and log index on the same days"""
    n = pd.Series(li); k = pd.Series(lc); c20 = k.diff(20); a, b = k.diff(5), n.diff(5); A, B = a.shift(5), b.shift(5); r = lambda x: x.rolling(250).mean(); slope = (r(A * B) - r(A) * r(B)) / (r(B * B) - r(B) ** 2); u = a - r(A) - slope * (b - r(B)); q = u.shift(1).rolling(250)
    return {"WARN": ((n >= n.rolling(100).max() + np.log(.98)) & (c20 < 0)).values, "EASE": ((n.diff(20) < 0) & (c20 > 0)).values, "LAG+": (u > q.quantile(.9)).values, "LAG-": (u < q.quantile(.1)).values}


def book(T, c, m, v):
    side, h = V[v]; R = []; free = 0
    for i in np.flatnonzero(m):
        if i >= free and i + h < len(c): R.append((T[i], i, side * (c[i + h] / c[i] - 1), (T[i + h] - T[i]).days)); free = i + h
    return finish(pd.DataFrame(R, columns=["day", "i", "gross", "days"]), side, d.COST)


def finish(t, side, cost): t["net"] = t.gross - cost - (d.FIN * t.days if side > 0 else 0); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(pd.DatetimeIndex(t.day)); return t
def ok(t): return all((t.net[t.p == p].mean() > 0) for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(y, z, z7):
    iei = fund(y, "IEI"); I = {k: index(z, k) for k in ("NDX", "DJI")}; F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}

    def world(name):
        cr = np.log(fund(y, name) / iei).dropna(); X = {}
        for k, c in I.items(): T = c.index.intersection(cr.index); T = T[T < END]; X[k] = (T, c[T].values, cr[T].values)
        return X
    X = world("HYG"); print({k: (str(T[0].date()), str(T[-1].date()), len(T), int((np.diff(T.values).astype("timedelta64[D]").astype(int) > 5).sum())) for k, (T, _, _) in X.items()})
    def run(X, o=0): S = {k: signals(np.concatenate([[0], np.cumsum(np.roll(np.diff(l), o))]), np.log(c)) for k, (T, c, l) in X.items()}; return {v: pd.concat([book(T, c, S[k][v] & (T.year >= 2008), v).assign(m=k) for k, (T, c, _) in X.items()]).sort_values("time", ignore_index=True) for v in V}
    t = run(X); g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); N = 1000
    for _ in range(N): r = run(X, int(g.integers(60, 4500))); w = [v for v in V if ok(r[v])]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); J = run(world("JNK"))
    for v, (side, h) in V.items():
        q = t[v]; mu = {k: [pd.Series(c, T).pct_change()[(cut(T) == p) & (T.year >= 2008)].mean() for p in range(3)] for k, (T, c, _) in X.items()}; ex = q.assign(net=[a - side * h * mu[k][p] for a, k, p in zip(q.net, q.m, q.p)]); R = []
        for k, c in F.items():
            c = c[c.index < END]; j = c.index.searchsorted(q.day[q.m == "NDX"], side="right"); e = j[j + h < len(c)]; dd = q.day[q.m == "NDX"].values[j + h < len(c)]; R.append(pd.DataFrame(dict(day=dd, gross=side * (c.values[e + h] / c.values[e] - 1), days=(c.index[e + h] - c.index[e]).days)))
        f = finish(pd.concat(R).groupby("day").mean().reset_index(), side, .0006)
        o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, excess=s(ex), NAS100=s(q[q.m == "NDX"]), US30=s(q[q.m == "DJI"]), foreign=s(f), foreign_2020on=s(f[f.p == 2]), with_JNK=s(J[v])); o["PASS"] = bool(ok(q) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E225 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E225_credit_against_stocks.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
