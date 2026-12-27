"""E248 oil shocks (plan edges/plans/E248_oil_shocks.md). Usage: python -m edges.lead.e248_oil_shocks <E193 dir> <E197 dir> <E230 dir: CLF json> <Yahoo json dir: GLD SLV>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d, e240_copper_gold as base
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END
from edges.lead.e233_big_tech_results import cut, ok
from edges.lib import bt

PLAN = "0afc6894a181d9de7d06bb046dd53f0a"
H = base.H = 20; trades, done = base.trades, base.done; V = {"US30-AGAINST": ("US30", -1), "US30-WITH": ("US30", 1), "GOLD-WITH": ("gold", 1), "GOLD-AGAINST": ("gold", -1)}


def main(z, z7, y0, y):
    o = fund(y0, "CLF"); print("oil", o.index[0].date(), o.index[-1].date(), "closes at or below 1:", o[o <= 1].to_dict()); g = o.where(o > 1).ffill().pct_change(20); q = g.shift(1).rolling(250); sig = (g > q.quantile(.9)).astype(int) - (g < q.quantile(.1)).astype(int); X = {}
    def on(c, a): U = c.index.intersection(sig.index); U = U[(U >= a) & (U < END)]; return U, c[U].values, sig[U].values
    X = {"US30": (*on(index(z, "DJI"), "2002"), d.COST), "gold": (*on(fund(y, "GLD"), "2004-11-18"), .0005)}; print({k: (str(U[0].date()), str(U[-1].date()), int((m > 0).sum()), int((m < 0).sum())) for k, (U, _, m, _) in X.items()}); r = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): p = int(r.integers(60, 5000)); h = [v for v, (k, e) in V.items() if ok(trades(X[k][0], X[k][1], np.roll(X[k][2], p), e, X[k][3]))]; hits["any"] += bool(h); [hits.__setitem__(v, hits[v] + 1) for v in h]
    out = dict(luck=hits); print(hits); F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    for v, (k, e) in V.items():
        U, C, m, cost = X[k]; t = trades(U, C, m, e, cost); x = pd.Series(C, U).pct_change(); mu = [x[cut(x.index) == p].mean() for p in range(3)]
        if k == "gold": b = trades(*on(fund(y, "SLV"), "2004-11-18"), e, .001)
        else:
            R = []
            for f in F.values(): f = f[f.index < END]; D = t[t.day >= f.index[0]]; j = f.index.searchsorted(D.day, side="right"); a = j + H < len(f); i = j[a]; R.append(pd.DataFrame(dict(day=D.day.values[a], side=D.side.values[a], gross=D.side.values[a] * (f.values[i + H] / f.values[i] - 1), days=(f.index[i + H] - f.index[i]).days)))
            b = done(pd.concat(R).groupby("day").mean().reset_index(), .0006)
        w = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[a - q * H * mu[p] for a, q, p in zip(t.net, t.side, t.p)])), second=s(b), longs=s(t[t.side > 0]), shorts=s(t[t.side < 0])); w["PASS"] = bool(ok(t) and w["excess"]["t"] >= 2 and hits["any"] / N < .05 and w["second"]["t"] >= 2)
        out[v] = w; bt.log_attempt(PLAN, f"E248 {v}", "all", w); print(v, "PASS" if w["PASS"] else "FAIL"); [print("   ", a, {i: round(u, 2) for i, u in b.items()}) for a, b in w.items() if a != "PASS"]
    (d.ROOT / "results" / "E248_oil_shocks.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
