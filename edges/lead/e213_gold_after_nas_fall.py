"""E213 gold after a hard NAS100 fall (plan edges/plans/E213_gold_after_nas_fall.md). Usage: python -m edges.lead.e213_gold_after_nas_fall <E193 dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "c22454bbbb6e16f8bef7ff643dc014fb"
V = {"G1": (1, 1), "G3": (1, 3), "G5": (1, 5), "X1": (-1, 1), "X5": (-1, 5)}; cut = lambda y: np.digitize(y, [2011, 2019])


def run(x, sig, v, cost, mu):
    """sig[i]: enter at the open of bar i"""
    sd, h = V[v]; O, C, T = x.o.values, x.c.values, x.index; I = []; free = 0
    for i in np.flatnonzero(sig):
        if i >= free and i + h - 1 < len(C): I.append(i); free = i + h
    I = np.array(I, int); k = I + h - 1; g = sd * (C[k] / O[I] - 1); days = (T[k] - T[I]).days.values + 1; t = pd.DataFrame(dict(time=T[I], gross=g, days=days, net=g - cost - (d.FIN * days if sd > 0 else 0), year=T[I].year)); t["ex"] = t.gross - sd * h * mu[cut(t.year)]; return t


def bar(t):
    p = cut(t.year); return all((p == k).sum() > 4 and t.net[p == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[p == 2]) >= 2


def load(z, k, fall):
    x = d.load(z, k); x = x[(x.index >= "2001-01-01") & (x.index < "2026-12-24")]; j = x.index.searchsorted(fall, side="right"); s = np.zeros(len(x), bool); s[j[j < len(x)]] = True          # the first metal session after the NAS100 close
    r = x.c.pct_change(); y = cut(x.index.year); return x, s, np.array([r[y == p].mean() for p in range(3)])


def main(z):
    r = d.load(z, "NDX").c.pct_change(); fall = r.index[(r / r.rolling(60).std().shift() <= -1.5).values]; fall = fall[fall >= "2001-01-01"]; x, s, mu = load(z, "GCF", fall); y, sy, my = load(z, "SIF", fall)
    g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 1000
    for _ in range(n):
        o = int(g.integers(30, len(x) - 30)); w = [v for v in V if bar(run(x, np.roll(s, o), v, .0004, mu))]
        for v in w: hits[v] += 1
        hits["any"] += bool(w)
    same = x.c.pct_change().reindex(fall).mean(); out = dict(luck=hits, falls=len(fall), gold_same_day_bp=round(float(same) * 1e4, 1)); print(out)
    for v in V:
        t = run(x, s, v, .0004, mu); p = cut(t.year); u = run(y, sy, v, .001, my); o = dict(all=d.st(t), **{f"p{k}": d.st(t[p == k]) for k in range(3)}, excess=d.st(t.assign(net=t.ex)), silver=d.st(u), silver_2019on=d.st(u[u.year > 2018]))
        o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["silver"]["t"] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E213 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: float(q) for k, q in b.items() if k in ("n", "bp", "t", "win", "gross", "worst")}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E213_gold_after_nas_fall.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
