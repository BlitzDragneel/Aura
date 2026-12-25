"""E212 NAS100 against US30 (plan edges/plans/E212_nas_us30_gap.md). Usage: python -m edges.lead.e212_nas_us30_gap <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "6bdcb0b12ac906390941d4919bc8e52c"
V = {"C5": (5, -1), "C20": (20, -1), "W5": (5, 1), "W20": (20, 1)}; cut = lambda y: np.digitize(y, [2005, 2016])
PAIRS = [("GSPC", "RUT"), ("GDAXI", "FCHI"), ("GDAXI", "FTSE"), ("FCHI", "IBEX"), ("AEX", "SSMI"), ("KS11", "TWII")]


def pair(z, z7, a, b):
    g = lambda k: d.load(z if (Path(z) / f"{k}.csv").exists() else z7, k).c
    x = pd.concat([g(a), g(b)], axis=1, join="inner", keys=["a", "b"]).dropna(); s = np.log(x.a / x.b); y = cut(x.index.year); r = (x.a.pct_change() - x.b.pct_change()); mu = np.array([r[y == p].mean() if (y == p).any() else 0 for p in range(3)])
    sig = {}
    for L in (5, 20): m = s.diff(L); q = (m / m.rolling(250).std().shift()).values; sig[L] = np.where(q >= 1.5, 1, np.where(q <= -1.5, -1, 0))
    return x, sig, mu


def run(P, v, sig=None):
    x, S, mu = P; L, way = V[v]; s = S[L] if sig is None else sig; A, B, T = x.a.values, x.b.values, x.index; I = []; free = 0
    for i in np.flatnonzero(s):
        if i >= free and i + L < len(A): I.append(i); free = i + L
    I = np.array(I, int); side = way * s[I]; g = side * (A[I + L] / A[I] - B[I + L] / B[I]); days = (T[I + L] - T[I]).days.values; t = pd.DataFrame(dict(time=T[I], gross=g, days=days, net=g - .0006 - d.FIN * days, year=T[I].year)); t["ex"] = t.gross - side * L * mu[cut(t.year)]; return t


def bar(t):
    p = cut(t.year); return all((p == k).sum() > 4 and t.net[p == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t[p > 0]) >= 3 and bt.tstat_weekly(t[p == 2]) >= 2


def main(z, z7):
    P = pair(z, z7, "NDX", "DJI"); U = {f"{a}/{b}": pair(z, z7, a, b) for a, b in PAIRS}; g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 1000
    for _ in range(n):
        o = int(g.integers(60, len(P[0]) - 60)); w = [v for v in V if bar(run(P, v, np.roll(P[1][V[v][0]], o)))]
        for v in w: hits[v] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits, first=str(P[0].index[0].date())); print(out)
    for v in V:
        t = run(P, v); p = cut(t.year); u = pd.concat([run(q, v) for q in U.values()]); u = u[u.year >= 2005]
        o = dict(since2005=d.st(t[p > 0]), **{f"p{k}": d.st(t[p == k]) for k in range(3)}, excess=d.st(t[p > 0].assign(net=t.ex[p > 0])), second=d.st(u), second_2016on=d.st(u[u.year > 2015])); o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E212 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: float(q) for k, q in b.items() if k in ("n", "bp", "t", "win", "gross", "worst")}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E212_nas_us30_gap.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
