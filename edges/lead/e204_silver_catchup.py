"""E204 silver after a gold breakout (plan edges/plans/E204_silver_catchup.md). Usage: python -m edges.lead.e204_silver_catchup <E193 csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "659309f65712e621a0e625513bf857bb"
V = {"C1": (1, 1), "C3": (3, 1), "C5": (5, 1), "S3": (3, -1)}
cut = lambda y: np.digitize(y, [2011, 2019])


def run(c, sig, hold, side, late=0):
    C, T = c.values, c.index; out = []; free = 0
    for i in np.flatnonzero(sig):
        e = i + late
        if e < free or e + hold >= len(C): continue
        k = e + hold; days = (T[k] - T[e]).days; g = side * (C[k] / C[e] - 1); out.append((T[e], g, days, g - .001 - (d.FIN * days if side > 0 else 0))); free = k
    t = pd.DataFrame(out, columns=["time", "gross", "days", "net"]); t["year"] = t.time.dt.year; return t


def bar(t):
    k = cut(t.year); return all((k == i).sum() > 5 and t.net[k == i].mean() > 0 for i in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[k == 2]) >= 2


def main(z):
    j = pd.concat([d.load(z, "GCF").c, d.load(z, "SIF").c], axis=1, join="inner", keys=["g", "s"]).dropna(); s = j.s; up, dn = (j > j.shift().rolling(20).max()), (j < j.shift().rolling(20).min())
    G = {k: ((up.g & ~up.s) if sd > 0 else (dn.g & ~dn.s)).values for k, (_, sd) in V.items()}; both = {k: ((up.g & up.s) if sd > 0 else (dn.g & dn.s)).values for k, (_, sd) in V.items()}
    r = s.pct_change(); y = cut(j.index.year); mu = [r[y == i].mean() for i in range(3)]; g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 1000
    for _ in range(n):
        q = int(g.integers(60, len(s) - 60)); w = [k for k, (h, sd) in V.items() if bar(run(s, np.roll(G[k], q), h, sd))]
        for k in w: hits[k] += 1
        hits["any"] += bool(w)
    out = dict(days=len(j), luck=hits); print(out)
    for k, (h, sd) in V.items():
        t = run(s, G[k], h, sd); c = cut(t.year); e = t.assign(net=t.gross - sd * h * np.array(mu)[c])
        o = dict(all=d.st(t), **{f"p{i}": d.st(t[c == i]) for i in range(3)}, excess=d.st(e), late=d.st(run(s, G[k], h, sd, 1)), both_break=d.st(run(s, both[k], h, sd))); o["bar"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05)
        out[k] = o; bt.log_attempt(PLAN, f"E204 {k}", "all", o); print(k, "BAR MET" if o["bar"] else "FAIL"); [print("   ", a, {b: float(v) for b, v in q.items() if b in ("n", "bp", "t", "win", "gross")}) for a, q in o.items() if a != "bar"]
    (d.ROOT / "results" / "E204_silver_catchup.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
