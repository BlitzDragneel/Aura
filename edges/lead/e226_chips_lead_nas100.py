"""E226 chip shares leading NAS100 (plan edges/plans/E226_chips_lead_nas100.md). Usage: python -m edges.lead.e226_chips_lead_nas100 <Yahoo json dir: SOX IXIC> <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lib import bt

PLAN = "176d892e28af6b364f468228a368da5c"
V = {"UP5": (1, 5), "UP20": (1, 20), "DOWN5": (-1, 5), "DOWN20": (-1, 20)}; END = "2026-12-25"; cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2005, 2015])


def signals(ls, ln):
    """strong and weak days from log chip shares and log index on the same days"""
    a, b = pd.Series(ls).diff(20), pd.Series(ln).diff(20); A, B = a.shift(20), b.shift(20); r = lambda x: x.rolling(250).mean(); slope = (r(A * B) - r(A) * r(B)) / (r(B * B) - r(B) ** 2)
    u = a - r(A) - slope * (b - r(B)); q = u.shift(1).rolling(250); return {1: (u > q.quantile(.9)).values, -1: (u < q.quantile(.1)).values}


def finish(t, side, cost): t["net"] = t.gross - cost - (d.FIN * t.days if side > 0 else 0); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); return t
def book(T, c, m, side, h):
    R = []; free = 0
    for i in np.flatnonzero(m):
        if i >= free and i + h < len(c): R.append((T[i], side * (c[i + h] / c[i] - 1), (T[i + h] - T[i]).days)); free = i + h
    return finish(pd.DataFrame(R, columns=["day", "gross", "days"]), side, d.COST)
def ok(t): return all((t.net[t.p == p].mean() > 0) for p in range(3)) and bt.tstat_weekly(t[t.p > 0]) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(y, z, z7):
    n, sox = index(z, "NDX"), fund(y, "SOX"); T = n.index.intersection(sox.index); T = T[T < END]; c = n[T].values; S = signals(np.log(sox[T].values), np.log(c)); live = T.year >= 1996; first = int(np.flatnonzero(live)[0])
    print(T[0].date(), T[-1].date(), len(T), "NDX days without SOX", int((~n.index[(n.index >= T[0]) & (n.index < END)].isin(T)).sum()), {k: int(m[first:].sum()) for k, m in S.items()})
    def run(c, o=0): return {v: book(T[first:], c[first:], np.roll(S[side][first:], o), side, h) for v, (side, h) in V.items()}
    t = run(c); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): r = run(c, int(g.integers(60, len(T) - first - 60))); w = [v for v in V if ok(r[v])]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); near = {"US30": index(z, "DJI"), "US500": index(z, "GSPC"), "Composite": fund(y, "IXIC")}
    F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}
    day = pd.Series(c, T).pct_change()[live]; mu = [day[cut(day.index) == p].mean() for p in range(3)]
    for v, (side, h) in V.items():
        q = t[v]; ex = q.assign(net=[a - side * h * mu[p] for a, p in zip(q.net, q.p)]); R = []
        for k, x in F.items():
            x = x[x.index < END]; D = q.day[q.day >= x.index[0]]; j = x.index.searchsorted(D, side="right"); m = j + h < len(x); e = j[m]; R.append(pd.DataFrame(dict(day=D.values[m], gross=side * (x.values[e + h] / x.values[e] - 1), days=(x.index[e + h] - x.index[e]).days)))
        f = finish(pd.concat(R).groupby("day").mean().reset_index(), side, .0006)
        o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(q[q.p > 0]), excess2005=s(ex[ex.p > 0]), foreign=s(f), foreign_2015on=s(f[f.p == 2]), **{k: s(book(T[first:], x.reindex(T).ffill().values[first:], S[side][first:], side, h)) for k, x in near.items()})
        o["PASS"] = bool(ok(q) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E226 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E226_chips_lead_nas100.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
