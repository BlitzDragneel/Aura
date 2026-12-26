"""E228 strong bounce after a deep fall (plan edges/plans/E228_bounce_after_deep_fall.md). Usage: python -m edges.lead.e228_bounce_after_deep_fall <E193 dir> <E197 dir>"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import index, s
from edges.lead.e226_chips_lead_nas100 import END, book, cut, finish, ok
from edges.lib import bt

warnings.filterwarnings("ignore", message="Converting to Period")
PLAN = "27f7bf3f9a02895ec445d40fef995cc9"
V = {"TURN": 1, "FADE": -1}; H = 20


def signal(c): return ((c.shift(3) <= .9 * c.rolling(250).max().shift(3)) & (c >= 1.04 * c.shift(3)))


def main(z, z7):
    X = {}
    for k in ("NDX", "DJI"): c = index(z, k); c = c[c.index < END]; X[k] = (c.index[250:], c.values[250:], signal(c).values[250:])
    print({k: (str(T[0].date()), str(T[-1].date()), len(T), int(a.sum())) for k, (T, _, a) in X.items()})
    def run(o=0): return {v: pd.concat([book(T, c, np.roll(a, o), side, H).assign(m=k) for k, (T, c, a) in X.items()]).sort_values("time", ignore_index=True) for v, side in V.items()}
    t = run(); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0); m = min(len(a) for *_, a in X.values())
    for _ in range(N): r = run(-int(g.integers(60, m - 60))); w = [v for v in V if ok(r[v])]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits)
    F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}
    mu = {k: [r[cut(r.index) == p].mean() for p in range(3)] for k, r in ((k, pd.Series(c, T).pct_change()) for k, (T, c, _) in X.items())}
    for v, side in V.items():
        q = t[v]; ex = q.assign(net=[a - side * H * mu[k][p] for a, k, p in zip(q.net, q.m, q.p)]); R = []
        for k, x in F.items(): x = x[x.index < END].dropna(); R.append(book(x.index[250:], x.values[250:], signal(x).shift(1, fill_value=False).values[250:], side, H).assign(m=k))
        R = pd.concat(R); f = finish(R.groupby("day")[["gross", "days"]].mean().reset_index(), side, .0006)
        o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(q[q.p > 0]), excess2005=s(ex[ex.p > 0]), foreign=s(f), foreign_2015on=s(f[f.p == 2]), NAS100=s(q[q.m == "NDX"]), US30=s(q[q.m == "DJI"]))
        o["foreign_up"] = int((R.groupby("m").net.mean() > 0).sum()); o["PASS"] = bool(ok(q) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E228 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()} if isinstance(b, dict) else b) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E228_bounce_after_deep_fall.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
