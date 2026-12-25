"""E223 the hours after a Fed decision (plan edges/plans/E223_fed_afternoon.md). Usage: python -m edges.lead.e223_fed_afternoon <nsx.parquet> <spx.parquet>  (files from edges.lib.histdata)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lib.histdata import sessions

PLAN = "9f32576f0b71ed9f2a6fb7b8bba59825"
ROOT = Path(__file__).parents[1]; COST = 5e-4; EARLY = set(pd.to_datetime(["2011-04-27", "2011-06-22", "2011-11-02", "2012-01-25", "2012-04-25", "2012-06-20", "2012-09-13", "2012-12-12"])); V = {"F30": (30, 1), "R30": (30, -1), "F60": (60, 1), "R60": (60, -1)}
per = lambda D: np.digitize(D.year, [2016, 2021]); release = lambda d: 180 if d in EARLY else 285 if d < pd.Timestamp("2013-02-01") else 270


def move(s, i, r, w): o, c = s["o"], s["c"]; return c[i, r + w - 1] / c[i, r - 1] - 1, c[i, 389] / o[i, r + w] - 1
def st(t, x=None): q = t if x is None else t.assign(net=x); return dict(n=len(q), bp=round(float(q.net.mean()) * 1e4, 1), t=round(float(bt.tstat_weekly(q)), 2), win=round(float((q.net > 0).mean()), 3), worst=round(float(q.net.min()) * 100, 1))


def trades(D, s, F, w, sgn):
    I = np.flatnonzero(D.isin(F)); other = np.flatnonzero(~D.isin(F)); P = per(D); R = []; base = {}
    for i in I:
        r = release(D[i]); a, b = move(s, i, r, w)
        if a == 0: continue
        if (r, P[i]) not in base: j = other[P[other] == P[i]]; x, y = move(s, j, r, w); base[r, P[i]] = float((np.sign(x) * y).mean())
        R.append((D[i], a, sgn * np.sign(a) * b, sgn * base[r, P[i]]))
    t = pd.DataFrame(R, columns=["day", "react", "gross", "base"]); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = per(pd.DatetimeIndex(t.day)); t["net"] = t.gross - COST; return t


def main(a, b):
    F = pd.to_datetime(pd.read_csv(ROOT / "data" / "fomc_dates.csv").date); F = F[(F >= "2011-01-01") & (F < "2026-11-14")]; X = {k: sessions(pd.read_parquet(p), 330) for k, p in (("NSX", a), ("SPX", b))}
    print("meetings", len(F), {k: int(D.isin(F).sum()) for k, (D, _) in X.items()}); T = {(k, v): trades(D, s, F, *q) for k, (D, s) in X.items() for v, q in V.items()}
    ok = lambda t: all(t.net[t.p == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2
    g = np.random.default_rng(0); hit = 0
    for _ in range(1000): z = pd.Series(g.choice([-1, 1], len(F)), pd.DatetimeIndex(F)); hit += any(ok(T["NSX", v].assign(net=T["NSX", v].gross * z[T["NSX", v].day].values - COST)) for v in V)
    out = dict(luck=hit / 1000); print(out)
    for (k, v), t in T.items(): out[f"{k} {v}"] = dict(all=st(t), **{f"p{p}": st(t[t.p == p]) for p in range(3)}, no_cost=st(t, t.gross), excess=st(t, t.net - t.base), median_reaction_bp=round(float(t.react.abs().median()) * 1e4, 1), big_reaction_half=st(t[t.react.abs() >= t.react.abs().median()]))
    for v in V: o = out[f"NSX {v}"]; o["PASS"] = bool(ok(T["NSX", v]) and o["excess"]["t"] >= 2 and hit < 50 and out[f"SPX {v}"]["all"]["t"] >= 2)
    for k, o in out.items():
        if " " in k: bt.log_attempt(PLAN, f"E223 {k}", "all", o); print(k, o.get("PASS", "")); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (ROOT / "results" / "E223_fed_afternoon.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
