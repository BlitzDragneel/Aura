"""E249 do gold miners lead gold (plan edges/plans/E249_miners_lead_gold.md). Usage: python -m edges.lead.e249_miners_lead_gold <Yahoo json dir: GDX GLD SIL SLV>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, s
from edges.lead.e226_chips_lead_nas100 import END
from edges.lead.e233_big_tech_results import cut, ok
from edges.lead.e240_copper_gold import H, trades
from edges.lib import bt

PLAN = "efff580767ed1d66ebd4aef0589beedf"
V = {"WITH": 1, "AGAINST": -1}; assert H == 10


def setup(metal, miners):
    T = metal.index.intersection(miners.index); T = T[T < END]; x, a = np.log(metal[T]).diff(10), np.log(miners[T]).diff(10); A, X = a.shift(1).rolling(250), x.shift(1).rolling(250); k = A.cov(x.shift(1)) / X.var(); u = a - A.mean() - k * (x - X.mean()); q = u.shift(1).rolling(250); hi, lo = q.quantile(.9), q.quantile(.1); f = T.get_loc(hi.first_valid_index()); return T[f:], metal[T].values[f:], ((u > hi).astype(int) - (u < lo).astype(int)).values[f:]


def main(y):
    T, C, m = setup(fund(y, "GLD"), fund(y, "GDX")); W = setup(fund(y, "SLV"), fund(y, "SIL")); print(T[0].date(), T[-1].date(), int((m > 0).sum()), int((m < 0).sum()), "silver from", W[0][0].date()); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(g.integers(60, len(T) - 60)); w = [v for v, e in V.items() if ok(trades(T, C, np.roll(m, o), e, .0005))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); x = pd.Series(C, T).pct_change(); mu = [x[cut(x.index) == p].mean() for p in range(3)]
    for v, e in V.items():
        t = trades(T, C, m, e, .0005); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - q * H * mu[p] for n, q, p in zip(t.net, t.side, t.p)])), silver=s(trades(*W, e, .001)), longs=s(t[t.side > 0]), shorts=s(t[t.side < 0])); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["silver"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E249 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", q, {i: round(u, 2) for i, u in b.items()}) for q, b in o.items() if q != "PASS"]
    (d.ROOT / "results" / "E249_miners_lead_gold.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
