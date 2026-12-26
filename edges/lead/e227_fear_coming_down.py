"""E227 fear coming down (plan edges/plans/E227_fear_coming_down.md). Usage: python -m edges.lead.e227_fear_coming_down <E193 dir> <E197 dir>"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import index, s
from edges.lead.e226_chips_lead_nas100 import END, book, cut, finish, ok
from edges.lib import bt

warnings.filterwarnings("ignore", message="Converting to Period")
PLAN = "b449f61e5a379acd7e14cf74a2cf5dc5"
V = {"CALM10": 10, "CALM20": 20}


def signal(v): p = v.rolling(10).max(); return (p >= v.rolling(250).quantile(.9)) & (v <= .75 * p)


def main(z, z7):
    vix = index(z, "VIX"); m = signal(vix); X = {}
    for k in ("NDX", "DJI"): c = index(z, k); T = c.index.intersection(vix.index); T = T[(T >= "1991-01-01") & (T < END)]; X[k] = (T, c[T].values, m[T].values)
    on = X["NDX"][2]; print({k: (str(T[0].date()), str(T[-1].date()), len(T), int(a.sum())) for k, (T, _, a) in X.items()}, "separate spells", int((on & ~np.roll(on, 1)).sum()))
    def run(o=0, late=0): return {v: pd.concat([book(T[late:], c[late:], np.roll(a, o)[:len(a) - late], 1, h).assign(m=k) for k, (T, c, a) in X.items()]).sort_values("time", ignore_index=True) for v, h in V.items()}
    t, L = run(), run(late=1); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): r = run(int(g.integers(60, len(on) - 60))); w = [v for v in V if ok(r[v])]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits)
    F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}
    mu = {k: [r[cut(r.index) == p].mean() for p in range(3)] for k, r in ((k, pd.Series(c, T).pct_change()) for k, (T, c, _) in X.items())}
    for v, h in V.items():
        q = t[v]; ex = q.assign(net=[a - h * mu[k][p] for a, k, p in zip(q.net, q.m, q.p)]); R = []; days = q.day[q.m == "NDX"]
        for k, x in F.items():
            x = x[x.index < END]; D = days[days >= x.index[0]]; j = x.index.searchsorted(D, side="right"); a = j + h < len(x); e = j[a]; R.append(pd.DataFrame(dict(day=D.values[a], gross=x.values[e + h] / x.values[e] - 1, days=(x.index[e + h] - x.index[e]).days)))
        f = finish(pd.concat(R).groupby("day").mean().reset_index(), 1, .0006)
        o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(q[q.p > 0]), excess2005=s(ex[ex.p > 0]), foreign=s(f), foreign_2015on=s(f[f.p == 2]), NAS100=s(q[q.m == "NDX"]), US30=s(q[q.m == "DJI"]), one_day_later=s(L[v]))
        o["PASS"] = bool(ok(q) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E227 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E227_fear_coming_down.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
