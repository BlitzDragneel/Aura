"""E245 Dow theory (plan edges/plans/E245_dow_theory.md). Usage: python -m edges.lead.e245_dow_theory <E193 dir> <E197 dir> <Yahoo json dir: DJT>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END, book, cut, finish, ok
from edges.lib import bt

PLAN = "434de2682a05bd83edd477d3a71acc2d"
V = {"CONFIRMED-BUY": ("both", 1), "ALONE-SHORT": ("alone", -1), "ALONE-BUY": ("alone", 1)}; H = 20


def main(z, z7, y):
    c, r = index(z, "DJI"), fund(y, "DJT"); T = c.index.intersection(r.index); T = T[T < END]; c, r = c[T], r[T]; hi = c >= c.rolling(60).max(); tr = (r >= r.rolling(60).max()).rolling(5).max() > 0; S = {"both": (hi & tr).values, "alone": (hi & ~tr).values}; C = c.values; print(T[0].date(), T[-1].date(), {k: int(m.sum()) for k, m in S.items()})
    g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(g.integers(60, len(T) - 60)); w = [v for v, (k, e) in V.items() if ok(book(T, C, np.roll(S[k], o), e, H))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); x = c.pct_change(); mu = [x[cut(x.index) == p].mean() for p in range(3)]; F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    for v, (k, e) in V.items():
        t = book(T, C, S[k], e, H); L = lambda q: q[q.p > 0]; R = []
        for f in F.values(): f = f[f.index < END]; D = pd.DatetimeIndex(t.day); D = D[D >= f.index[0]]; j = f.index.searchsorted(D, side="right"); a = j + H < len(f); i = j[a]; R.append(pd.DataFrame(dict(day=D[a], gross=e * (f.values[i + H] / f.values[i] - 1), days=(f.index[i + H] - f.index[i]).days)))
        b = finish(pd.concat(R).groupby("day").mean().reset_index(), e, .0006); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, since2005=s(L(t)), excess2005=s(L(t.assign(net=[n - e * H * mu[p] for n, p in zip(t.net, t.p)]))), foreign=s(b)); o["PASS"] = bool(ok(t) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E245 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", q, {i: round(u, 2) for i, u in b.items()}) for q, b in o.items() if q != "PASS"]
    (d.ROOT / "results" / "E245_dow_theory.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
