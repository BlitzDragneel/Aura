"""E246 gold out of line with inflation-linked bonds (plan edges/plans/E246_gold_tips.md). Usage: python -m edges.lead.e246_gold_tips <Yahoo json dir: GLD SLV TIP>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, s
from edges.lead.e226_chips_lead_nas100 import END
from edges.lead.e233_big_tech_results import cut, ok
from edges.lead.e240_copper_gold import H, trades
from edges.lib import bt

PLAN = "6bb02579a480d93163777783a6cff464"
V = {"FADE": -1, "FOLLOW": 1}


def setup(c, b):
    T = c.index.intersection(b.index); T = T[T < END]; a, x = np.log(c[T]).diff(20), np.log(b[T]).diff(20); A, X = a.shift(1).rolling(250), x.shift(1).rolling(250); k = a.shift(1).rolling(250).cov(x.shift(1)) / X.var(); u = a - A.mean() - k * (x - X.mean()); q = u.shift(1).rolling(250); m = (u > q.quantile(.9)).astype(int) - (u < q.quantile(.1)).astype(int); f = T.get_loc(q.quantile(.9).first_valid_index()); return T[f:], c[T].values[f:], m.values[f:]


def main(y):
    b = fund(y, "TIP"); T, C, m = setup(fund(y, "GLD"), b); W = setup(fund(y, "SLV"), b); print(T[0].date(), T[-1].date(), int((m > 0).sum()), int((m < 0).sum())); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(g.integers(60, len(T) - 60)); w = [v for v, e in V.items() if ok(trades(T, C, np.roll(m, o), e, .0005))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); x = pd.Series(C, T).pct_change(); mu = [x[cut(x.index) == p].mean() for p in range(3)]
    for v, e in V.items():
        t = trades(T, C, m, e, .0005); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - q * H * mu[p] for n, q, p in zip(t.net, t.side, t.p)])), silver=s(trades(*W, e, .001)), longs=s(t[t.side > 0]), shorts=s(t[t.side < 0])); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["silver"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E246 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", q, {i: round(u, 2) for i, u in b.items()}) for q, b in o.items() if q != "PASS"]
    (d.ROOT / "results" / "E246_gold_tips.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
