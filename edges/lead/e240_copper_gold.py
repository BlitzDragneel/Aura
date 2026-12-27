"""E240 copper against gold as a growth gauge (plan edges/plans/E240_copper_gold.md). Usage: python -m edges.lead.e240_copper_gold <E193 dir> <E197 dir> <E230 dir: HGF json> <Yahoo json dir: GLD SLV>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END
from edges.lead.e233_big_tech_results import cut, ok
from edges.lib import bt

PLAN = "102ec23e449ef8ef0a01590ca26f68e0"
V = {"US30-WITH": ("US30", 1), "US30-AGAINST": ("US30", -1), "GOLD-WITH": ("gold", -1), "GOLD-AGAINST": ("gold", 1)}; H = 10


def trades(T, C, m, sign, cost):
    """m: +1 high, -1 low, 0 nothing, on the days of T"""
    R = []; free = 0
    for i in np.flatnonzero(m):
        if i >= free and i + H < len(C) and C[i] > 0: g = sign * m[i]; R.append((T[i], g, g * (C[i + H] / C[i] - 1), (T[i + H] - T[i]).days)); free = i + H
    t = pd.DataFrame(R, columns=["day", "side", "gross", "days"]); return done(t, cost)


def done(t, cost): t["net"] = t.gross - cost - d.FIN * t.days * (t.side > 0); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); return t


def main(z, z7, y0, y):
    hg = fund(y0, "HGF"); gc = index(z, "GCF"); T = hg.index.intersection(gc.index); g = np.log(hg[T] / gc[T]).diff(20); q = g.shift(1).rolling(250); sig = (g > q.quantile(.9)).astype(int) - (g < q.quantile(.1)).astype(int); X = {}
    for k, c, a, cost in (("US30", index(z, "DJI"), "2002", d.COST), ("gold", fund(y, "GLD"), "2004-11-18", .0005)): U = c.index.intersection(sig.index); U = U[(U >= a) & (U < END)]; X[k] = (U, c[U].values, sig[U].values, cost)
    print({k: (str(U[0].date()), str(U[-1].date()), int((m > 0).sum()), int((m < 0).sum())) for k, (U, _, m, _) in X.items()}); r = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(r.integers(60, 5000)); h = [v for v, (k, e) in V.items() if ok(trades(X[k][0], X[k][1], np.roll(X[k][2], o), e, X[k][3]))]; hits["any"] += bool(h); [hits.__setitem__(v, hits[v] + 1) for v in h]
    out = dict(luck=hits); print(hits); F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16; slv = fund(y, "SLV")
    for v, (k, e) in V.items():
        U, C, m, cost = X[k]; t = trades(U, C, m, e, cost); x = pd.Series(C, U).pct_change(); mu = [x[cut(x.index) == p].mean() for p in range(3)]
        if k == "gold": W = slv.index.intersection(sig.index); W = W[W < END]; b = trades(W, slv[W].values, sig[W].values, e, .001)
        else:
            R = []
            for f in F.values(): f = f[f.index < END]; D = t[t.day >= f.index[0]]; j = f.index.searchsorted(D.day, side="right"); a = j + H < len(f); i = j[a]; R.append(pd.DataFrame(dict(day=D.day.values[a], side=D.side.values[a], gross=D.side.values[a] * (f.values[i + H] / f.values[i] - 1), days=(f.index[i + H] - f.index[i]).days)))
            b = done(pd.concat(R).groupby("day").mean().reset_index(), .0006)
        o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - q * H * mu[p] for n, q, p in zip(t.net, t.side, t.p)])), second=s(b), longs=s(t[t.side > 0]), shorts=s(t[t.side < 0])); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["second"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E240 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {i: round(u, 2) for i, u in w.items()}) for a, w in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E240_copper_gold.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
