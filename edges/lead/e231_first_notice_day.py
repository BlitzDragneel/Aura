"""E231 metals around first notice day (plan edges/plans/E231_first_notice_day.md). Usage: python -m edges.lead.e231_first_notice_day <Yahoo json dir: GLD SLV PPLT PALL>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, s
from edges.lib import bt

PLAN = "49a06e8db4881107f69729337f3e04c4"
V = {"BEFORE": (-1, -6, -1), "AFTER": (1, -1, 4)}; MAIN = {"GLD": ((2, 4, 6, 8, 12), .0005), "SLV": ((3, 5, 7, 9, 12), .001)}; SECOND = {"PPLT": ((1, 4, 7, 10), .001), "PALL": ((3, 6, 9, 12), .001)}
cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2012, 2019])


def trades(c, n, v, cost):
    """n = places of the notice days in c"""
    side, a, b = V[v]; n = np.asarray(n); n = n[(n + a >= 0) & (n + b < len(c))]; T, C = c.index, c.values
    t = pd.DataFrame(dict(day=T[n + a], gross=side * (C[n + b] / C[n + a] - 1), days=(T[n + b] - T[n + a]).days)); t["net"] = t.gross - cost - (d.FIN * t.days if side > 0 else 0); t["time"] = t.day.dt.tz_localize("UTC"); t["p"] = cut(t.day); return t


def ok(t): return all(t.net[t.p == q].mean() > 0 for q in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(z):
    def world(M):
        out = {}
        for k, (months, cost) in M.items():
            c = fund(z, k); T = c.index; last = np.flatnonzero(T.month[:-1] != T.month[1:]); act = np.isin(T.month[last] % 12 + 1, months); out[k] = (c, last[act], last[~act], cost); print(k, T[0].date(), T[-1].date(), len(last[act]), "notice days")
        return out
    A, B = world(MAIN), world(SECOND); pool = lambda W, f: pd.concat([f(k, *w) for k, w in W.items()]).sort_values("time", ignore_index=True); g = np.random.default_rng(0); N = 1000; hits = dict(BEFORE=0, AFTER=0, any=0)
    for _ in range(N):
        off = {k: (w[1] + g.integers(10, 251, len(w[1]))) for k, w in A.items()}; r = [ok(pool(A, lambda k, c, n, o, cost: trades(c, off[k], v, cost))) for v in V]; [hits.__setitem__(v, hits[v] + a) for v, a in zip(V, r)]; hits["any"] += any(r)
    out = dict(luck=hits); print(hits)
    for v in V:
        t = pool(A, lambda k, c, n, o, cost: trades(c, n, v, cost).assign(m=k)); q = pool(A, lambda k, c, n, o, cost: trades(c, o, v, cost).assign(m=k)); mu = q.groupby(["m", "p"]).net.mean(); ex = t.assign(net=[a - mu[k, p] for a, k, p in zip(t.net, t.m, t.p)]); f = pool(B, lambda k, c, n, o, cost: trades(c, n, v, cost).assign(m=k))
        o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(ex), other_month_ends=s(q), second=s(f), **{k: s(t[t.m == k]) for k in MAIN}, **{k: s(f[f.m == k]) for k in SECOND}); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["second"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E231 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E231_first_notice_day.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
