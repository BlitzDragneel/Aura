"""E218 closes out of quiet days (plan edges/plans/E218_quiet_day_break.md). Usage: python -m edges.lead.e218_quiet_day_break <E193 dir> <E197 dir> <Bitstamp BTC csv>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e208_failed_breaks import MAIN, bar, prep, run, s
from edges.lib import bt

PLAN = "3edfa8b26872e6020d9c5b9ad0318f53"
V = {"L1": (1, 1), "L5": (1, 5), "S1": (-1, 1), "S5": (-1, 5)}


def signals(x):
    """First close outside the newest quiet day's range within 3 days: {1: up, -1: down}"""
    h, l, c = x.h.values, x.l.values, x.c.values; r = h - l; out = {1: np.zeros(len(c), bool), -1: np.zeros(len(c), bool)}; q = -9
    for i in range(6, len(c)):
        if 0 < i - q <= 3 and (c[i] > h[q] or c[i] < l[q]): out[1 if c[i] > h[q] else -1][i] = True; q = -9
        if r[i] > 0 and r[i] < r[i - 6:i].min(): q = i
    return out


def market(x, cost, fin): m = prep(x.c, cost, fin); m["sig"] = signals(x); return m


def main(z, z7, zb):
    b = pd.read_csv(zb); b.index = pd.to_datetime(b.t, unit="s", utc=True); X = {k: market(d.load(z, f), c, fin) for k, (f, c, fin) in MAIN.items()}; X["Bitcoin"] = market(b, 14, .11)
    U = {f: market(d.load(z, f), 6, .065) for f in ("GSPC", "RUT", "GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {p.stem: market(d.load(z7, p.stem), 6, .065) for p in sorted(Path(z7).glob("*.csv"))}
    g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 300
    for _ in range(n):
        o = {k: int(g.integers(60, len(m["C"]) - 60)) for k, m in X.items()}; w = [v for v, (sd, h) in V.items() if bar(pd.concat([run(m, np.roll(m["sig"][sd], o[k]), sd, h) for k, m in X.items()]))]
        for v in w: hits[v] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits, luck_draws=n, second_markets=list(U)); print(hits, len(U), "second markets")
    for v, (sd, h) in V.items():
        R = {k: run(m, m["sig"][sd], sd, h) for k, m in X.items()}; t = pd.concat(R.values()); u = pd.concat([run(m, m["sig"][sd], sd, h) for m in U.values()])
        o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=t.ex)), second=s(u), second_2019on=s(u[u.p == 2]), second_excess=s(u.assign(net=u.ex)), **{k: s(r) for k, r in R.items()})
        o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E218 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E218_quiet_day_break.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    x = pd.DataFrame(dict(h=[10.] * 6 + [6, 6.5, 9, 9], l=[0.] * 6 + [5, 4, 5, 5], c=[5.] * 6 + [5.5, 5.8, 7, 8])); k = signals(x); assert list(np.flatnonzero(k[1])) == [8] and not k[-1].any()     # quiet day 6, first close above 6 at day 8
    main(*sys.argv[1:])
