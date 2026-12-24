"""E202 gold dips while the dollar is weak (plan edges/plans/E202_gold_dollar_dips.md). Usage: python -m edges.lead.e202_gold_dollar_dips <E193 csv dir> <dir with PLF.csv PAF.csv>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "c79534ff46f18fe018b424f908313941"
G = ["G1", "G2", "G3"]
cut = lambda y: np.digitize(y, [2011, 2019])


def rules(x, dx, weak=True):
    w = (dx.c < dx.s200).where(dx.s200.notna()); w = w.reindex(x.index.union(w.index)).ffill(); w = w.shift(1).reindex(x.index); w = (w == weak); up = x.c > x.s200; ok = x.s200.notna(); hi = x.c > x.s5
    return {"G1": (ok & w & up & x.d3, hi, 1), "G2": (ok & w & x.d3, hi, 1), "G3": (ok & w & up & (x.rsi < 10), hi, 1)}


def excess(x, t):
    r = x.c.pct_change().shift(-1); up = x.c > x.s200; p = cut(x.index.year); ok = x.s200.notna(); mu = {(k, u): r[(p == k) & (up == u) & ok].mean() for k in range(3) for u in (False, True)}
    t = t.copy(); s = up.reindex(t.time).values; t["net"] = [g - mu[(k, bool(u))] * b for g, k, u, b in zip(t.gross, cut(t.year), s, t.bars)]; return t


def bar(t):
    c = cut(t.year); return len(t) > 30 and all((c == k).sum() > 5 and t.net[c == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[c == 2]) >= 2


def main(z, z2):
    x, dx, si = d.load(z, "GCF"), d.load(z, "DX-Y.NYB"), d.load(z, "SIF"); R, B = rules(x, dx), rules(x, dx, False); g = np.random.default_rng(0); hits = dict.fromkeys(G + ["any"], 0); n = 1000
    for _ in range(n):
        k = int(g.integers(60, len(x) - 60)); w = [r for r in G if bar(d.run(x, (*(pd.Series(np.roll(q.values, k), index=x.index) for q in R[r][:2]), 1)))]
        for r in w: hits[r] += 1
        hits["any"] += bool(w)
    X2 = {n2: d.load(z2, k) for n2, k in (("Platinum", "PLF"), ("Palladium", "PAF")) if (Path(z2) / f"{k}.csv").exists()}
    out = dict(luck=hits, second_set={k: [len(v), str(v.index[0].date())] for k, v in X2.items()}); print(out)
    for r in G:
        t = d.run(x, R[r]); c = cut(t.year); e = excess(x, t); T2 = {k: d.run(v, rules(v, dx)[r]) for k, v in X2.items()}
        o = dict(all=d.st(t), to2010=d.st(t[c == 0]), y2011_18=d.st(t[c == 1]), y2019_26=d.st(t[c == 2]), excess=d.st(e), dollar_strong=d.st(d.run(x, B[r])), stop3=d.st(d.run(x, R[r], stop=3.)), silver=d.st(d.run(si, rules(si, dx)[r])), **{k: d.st(v) for k, v in T2.items()})
        if len(T2) == 2: o["second"] = d.st(pd.concat(T2.values()))
        o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and len(T2) == 2 and o["second"]["t"] >= 2 and all(v.net.mean() > 0 for v in T2.values()))
        out[r] = o; bt.log_attempt(PLAN, f"E202 {r}", "all", o); print(r, "PASS" if o["PASS"] else "FAIL"); [print("   ", k, json.dumps(v, default=float)) for k, v in o.items() if k != "PASS"]
    (d.ROOT / "results" / "E202_gold_dollar_dips.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:3])
