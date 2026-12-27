"""E236 the price of fear against real swings (plan edges/plans/E236_price_of_fear.md). Usage: python -m edges.lead.e236_price_of_fear <E193 dir> <E197 dir> <Yahoo json dir: GLD GVZ>"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END, book, cut, finish, ok
from edges.lib import bt

warnings.filterwarnings("ignore", message="Converting to Period")
PLAN = "52816c02b0c0a3307ed23c797a8491a8"
V = {"HIGH": 1, "LOW": -1}; H = 20


def gap(gauge, c):
    g = gauge.reindex(c.index).ffill(limit=5) ** 2 / 12 - (np.log(c).diff() * 100).pow(2).rolling(21).sum(); q = g.shift(1).rolling(750); return {"HIGH": g > q.quantile(.8), "LOW": g < q.quantile(.2)}


def main(z, z7, y):
    S = gap(index(z, "VIX"), index(z, "GSPC")); X = {}
    for k in ("NDX", "DJI"): c = index(z, k); T = c.index.intersection(S["HIGH"].index); T = T[(T >= "1993-01-15") & (T < END)]; X[k] = (T, c[T].values, {v: m[T].values for v, m in S.items()})
    print({k: (str(T[0].date()), str(T[-1].date()), len(T), {v: int(m.sum()) for v, m in a.items()}) for k, (T, _, a) in X.items()})
    def run(o=0): return {v: pd.concat([book(T, c, np.roll(a[v], o), side, H).assign(m=k) for k, (T, c, a) in X.items()]).sort_values("time", ignore_index=True) for v, side in V.items()}
    t = run(); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0); n = len(X["NDX"][0])
    for _ in range(N): r = run(int(g.integers(60, n - 60))); w = [v for v in V if ok(r[v])]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    mu = {k: [r[cut(r.index) == p].mean() for p in range(3)] for k, r in ((k, pd.Series(c, T).pct_change()) for k, (T, c, _) in X.items())}; gld = fund(y, "GLD"); gz = gap(fund(y, "GVZ"), gld)
    for v, side in V.items():
        q = t[v]; ex = q.assign(net=[a - side * H * mu[k][p] for a, k, p in zip(q.net, q.m, q.p)]); R = []; days = q.day[q.m == "NDX"]
        for k, x in F.items(): x = x[x.index < END]; D = days[days >= x.index[0]]; j = x.index.searchsorted(D, side="right"); a = j + H < len(x); e = j[a]; R.append(pd.DataFrame(dict(day=D.values[a], gross=side * (x.values[e + H] / x.values[e] - 1), days=(x.index[e + H] - x.index[e]).days)))
        f = finish(pd.concat(R).groupby("day").mean().reset_index(), side, .0006); L = lambda x: x[x.p > 0]
        o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(L(q)), excess2005=s(L(ex)), foreign=s(f), foreign_2015on=s(f[f.p == 2]), NAS100=s(q[q.m == "NDX"]), US30=s(q[q.m == "DJI"]), gold_info=s(book(gld.index, gld.values, gz[v].values, side, H)))
        o["PASS"] = bool(ok(q) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E236 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E236_price_of_fear.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
