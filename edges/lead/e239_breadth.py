"""E239 broad or narrow market (plan edges/plans/E239_breadth.md). Usage: python -m edges.lead.e239_breadth <E193 dir> <Yahoo json dir: RSP SPY>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END, book
from edges.lead.e233_big_tech_results import cut, ok
from edges.lib import bt

PLAN = "89b821e8c656517d713092c553eef146"
V = {"BROAD-BUY": ("hi", 1), "BROAD-SHORT": ("hi", -1), "NARROW-BUY": ("lo", 1), "NARROW-SHORT": ("lo", -1)}; H = 10


def marks(a, b):
    T = a.index.intersection(b.index); g = np.log(a[T] / b[T]).diff(20); q = g.shift(1).rolling(250); return {"hi": g > q.quantile(.9), "lo": g < q.quantile(.1)}


def main(z, y):
    N0 = {"NAS100": index(z, "NDX"), "US30": index(z, "DJI")}
    def setup(S, first):
        X = {}
        for k, c in N0.items(): T = c.index.intersection(S["hi"].index); T = T[(T >= first) & (T < END)]; X[k] = (T, c[T].values, {a: m[T].values for a, m in S.items()})
        return X
    def run(X, o=0): return {v: pd.concat([book(T, c, np.roll(a[m], o), side, H).assign(m=k) for k, (T, c, a) in X.items()]).sort_values("time", ignore_index=True).assign(p=lambda t: cut(t.day)) for v, (m, side) in V.items()}
    X = setup(marks(fund(y, "RSP"), fund(y, "SPY")), "2004-06-01"); print({k: (str(T[0].date()), str(T[-1].date()), {q: int(m.sum()) for q, m in a.items()}) for k, (T, _, a) in X.items()})
    t = run(X); w = run(setup(marks(index(z, "RUT"), index(z, "GSPC")), "1993-01-01")); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0); n = len(X["NAS100"][0])
    for _ in range(N): r = run(X, int(g.integers(60, n - 60))); h = [v for v in V if ok(r[v])]; hits["any"] += bool(h); [hits.__setitem__(v, hits[v] + 1) for v in h]
    out = dict(luck=hits); print(hits); mu = {k: [r[cut(r.index) == p].mean() for p in range(3)] for k, r in ((k, pd.Series(c, T).pct_change()) for k, (T, c, _) in X.items())}
    for v, (_, side) in V.items():
        q, e = t[v], w[v]; old = e[e.day < "2004"]; o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, excess=s(q.assign(net=[a - side * H * mu[k][p] for a, k, p in zip(q.net, q.m, q.p)])), small_caps=s(e), small_caps_1993_2003=s(old), NAS100=s(q[q.m == "NAS100"]), US30=s(q[q.m == "US30"])); o["PASS"] = bool(ok(q) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["small_caps"]["t"] >= 2 and old.net.mean() > 0)
        out[v] = o; bt.log_attempt(PLAN, f"E239 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E239_breadth.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
