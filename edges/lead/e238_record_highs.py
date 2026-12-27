"""E238 the first record high in months (plan edges/plans/E238_record_highs.md). Usage: python -m edges.lead.e238_record_highs <E193 dir> <E197 dir> <Yahoo json dir: GLD> <E200 dir: BTC-USD csv>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END, cut, ok
from edges.lib import bt

PLAN = "13c1e159ff58d71c3caf0b5f126ac136"
V = {"BUY": 1, "SHORT": -1}; H = 20


def records(c, first):
    """positions of record closes that end at least 60 sessions without one"""
    x = c.values; r = np.flatnonzero(x[1:] > np.maximum.accumulate(x)[:-1]) + 1; return np.array([b for a, b in zip(r, r[1:]) if b - a > 60 and b >= first and b + H < len(x)], int)


def trades(c, i, side, cost, fin, name):
    x, T = c.values, c.index; t = pd.DataFrame(dict(day=T[i], gross=side * (x[i + H] / x[i] - 1), days=(T[i + H] - T[i]).days, m=name)); t["net"] = t.gross - cost - (fin * t.days if side > 0 else 0); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); return t


def main(z, z7, y, z2):
    b = pd.read_csv(f"{z2}/BTC-USD.csv"); btc = pd.Series(b.c.values, pd.to_datetime(b.t)).dropna(); X = {}
    for k, c, a, cost, fin in (("NAS100", index(z, "NDX"), "1993", d.COST, d.FIN), ("US30", index(z, "DJI"), "1993", d.COST, d.FIN), ("gold", fund(y, "GLD"), "2008", .0005, d.FIN), ("bitcoin", btc, "2017", .001, .11 / 365)): c = c[c.index < END]; f = c.index.searchsorted(pd.Timestamp(a)); X[k] = (c, records(c, f), cost, fin, f)
    for k, (c, i, *_) in X.items(): print(k, len(i), [str(q.date()) for q in c.index[i]])
    pool = lambda I, side: pd.concat([trades(c, I[k], side, co, fi, k) for k, (c, _, co, fi, _) in X.items()]).sort_values("time", ignore_index=True)
    real = {k: q[1] for k, q in X.items()}; g = np.random.default_rng(0); N = 1000; hits = dict(BUY=0, SHORT=0, any=0); room = {k: (np.arange(f, len(c) - H), cut(c.index[f:len(c) - H])) for k, (c, _, _, _, f) in X.items()}
    for _ in range(N):
        I = {k: np.array([g.choice(room[k][0][room[k][1] == p]) for p in cut(X[k][0].index[i])], int) for k, i in real.items()}; w = [ok(pool(I, q)) for q in V.values()]; hits["BUY"] += w[0]; hits["SHORT"] += w[1]; hits["any"] += any(w)
    out = dict(luck=hits); print(hits); mu = {k: [q[cut(q.index) == p].mean() for p in range(3)] for k, q in ((k, c.pct_change()[f:]) for k, (c, _, _, _, f) in X.items())}
    F = {k: index(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    for v, side in V.items():
        t = pool(real, side); L = lambda q: q[q.p > 0]; e = pd.concat([trades(c, records(c, 1250), side, .0006, d.FIN, k) for k, c in ((k, c[c.index < END]) for k, c in F.items())]).sort_values("time", ignore_index=True)
        o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, since2005=s(L(t)), excess2005=s(L(t.assign(net=[a - side * H * mu[k][p] for a, k, p in zip(t.net, t.m, t.p)]))), foreign=s(e), foreign_2015on=s(e[e.p == 2]), **{k: s(t[t.m == k]) for k in X}); o["PASS"] = bool(ok(t) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E238 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in q.items()}) for a, q in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E238_record_highs.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
