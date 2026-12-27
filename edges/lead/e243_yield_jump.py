"""E243 a sudden move in the 10-year yield (plan edges/plans/E243_yield_jump.md). Usage: python -m edges.lead.e243_yield_jump <E193 dir> <E197 dir> <Yahoo json dir: GLD SLV>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END
from edges.lead.e233_big_tech_results import cut, ok
from edges.lead.e240_copper_gold import H, done, trades
from edges.lib import bt

PLAN = "cecdce4966f6c3549a4f2910847f3185" # locked and first logged as E242, a number another chat had just used; nothing else changed
V = {"NAS-WITH": ("NAS100", 1), "NAS-AGAINST": ("NAS100", -1), "GOLD-WITH": ("gold", 1), "GOLD-AGAINST": ("gold", -1)}


def main(z, z7, y):
    n = index(z, "NDX"); w = index(z, "TNX"); w = w[w.index.isin(n.index)]; g = w.diff(10); q = g.shift(1).rolling(250); sig = (g > q.quantile(.9)).astype(int) - (g < q.quantile(.1)).astype(int)
    def on(c, a, b=END): U = c.index.intersection(sig.index); U = U[(U >= a) & (U < b)]; return U, c[U].values, sig[U].values
    X = {"NAS100": (*on(n, "2004-11-18"), d.COST), "gold": (*on(fund(y, "GLD"), "2004-11-18"), .0005)}; print({k: (str(U[0].date()), str(U[-1].date()), int((m > 0).sum()), int((m < 0).sum())) for k, (U, _, m, _) in X.items()}); r = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(r.integers(60, 5000)); h = [v for v, (k, e) in V.items() if ok(trades(X[k][0], X[k][1], np.roll(X[k][2], o), e, X[k][3]))]; hits["any"] += bool(h); [hits.__setitem__(v, hits[v] + 1) for v in h]
    out = dict(luck=hits); print(hits); F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    for v, (k, e) in V.items():
        U, C, m, cost = X[k]; t = trades(U, C, m, e, cost); x = pd.Series(C, U).pct_change(); mu = [x[cut(x.index) == p].mean() for p in range(3)]; extra = {}
        if k == "gold": b = trades(*on(fund(y, "SLV"), "2004-11-18"), e, .001)
        else:
            R = []; extra = dict(NAS100_1987_2004=s(trades(*on(n, "1987", "2004-11-18"), e, cost)))
            for f in F.values(): f = f[f.index < END]; D = t[t.day >= f.index[0]]; j = f.index.searchsorted(D.day, side="right"); a = j + H < len(f); i = j[a]; R.append(pd.DataFrame(dict(day=D.day.values[a], side=D.side.values[a], gross=D.side.values[a] * (f.values[i + H] / f.values[i] - 1), days=(f.index[i + H] - f.index[i]).days)))
            b = done(pd.concat(R).groupby("day").mean().reset_index(), .0006)
        o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[a - q * H * mu[p] for a, q, p in zip(t.net, t.side, t.p)])), second=s(b), longs=s(t[t.side > 0]), shorts=s(t[t.side < 0]), **extra); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["second"]["t"] >= 2)
        out[v] = o; print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {i: round(u, 2) for i, u in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E243_yield_jump.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
