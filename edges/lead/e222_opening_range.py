"""E222 5-minute opening range day trade (plan edges/plans/E222_opening_range.md). Usage: python -m edges.lead.e222_opening_range <nsx.parquet> <spx.parquet>  (files from edges.lib.histdata)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lib.histdata import sessions

PLAN = "4469dd1e3fc668d56c0e3df8ced8f569"
COST = 3e-4; per = lambda D: np.digitize(D.year, [2016, 2021])


def book(D, s, atr_stop):
    o, h, l, c = (s[k] for k in "ohlc"); H, L, C = h.max(1), l.min(1), c[:, -1]; tr = np.r_[H[0] - L[0], np.maximum(H[1:], C[:-1]) - np.minimum(L[1:], C[:-1])]; R = []
    for i in range(14, len(D)):
        side = np.sign(c[i, 4] - o[i, 0]); e = o[i, 5]
        if side == 0: continue
        stop = e - side * .05 * tr[i - 14:i].mean() if atr_stop else (l[i, :5].min() if side > 0 else h[i, :5].max()); dist = side * (e - stop)
        if dist <= 0: continue
        adv = (l[i, 5:] if side > 0 else h[i, 5:]) * side <= stop * side; a = int(np.argmax(adv)) if adv.any() else 999; b = 999
        if not atr_stop: tg = e + side * 10 * dist; fav = (h[i, 5:] if side > 0 else l[i, 5:]) * side >= tg * side; b = int(np.argmax(fav)) if fav.any() else 999
        if a <= b and a < 999: x, k, why = side * min(side * stop, side * o[i, 5 + a]), a, "stop"
        elif b < 999: x, k, why = tg, b, "target"
        else: x, k, why = c[i, 389], 385, "close"
        R.append((D[i], side * (x / e - 1), min(4., .01 / (dist / e)), side * k, why, dist / e))
    t = pd.DataFrame(R, columns=["day", "g1", "size", "sm", "why", "dist"]); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = per(pd.DatetimeIndex(t.day)); t["gross"] = t.g1 * t["size"]; t["net"] = t.gross - COST * t["size"]; return t


def st(t, x=None): q = t if x is None else t.assign(net=x); return dict(n=len(q), bp=round(float(q.net.mean()) * 1e4, 1), t=round(float(bt.tstat_weekly(q)), 2), win=round(float((q.net > 0).mean()), 3), worst=round(float(q.net.min()) * 100, 1))


def main(a, b):
    X = {k: sessions(pd.read_parquet(p), 330) for k, p in (("NSX", a), ("SPX", b))}; X = {k: (D[D.year >= 2011], {q: v[D.year >= 2011] for q, v in s.items()}) for k, (D, s) in X.items()}
    drift = {k: np.array([np.log(s["c"][per(D) == p][:, -1] / s["o"][per(D) == p][:, 0]).mean() / 390 for p in range(3)]) for k, (D, s) in X.items()}; T = {(k, v): book(D, s, v == "ATR") for k, (D, s) in X.items() for v in ("CLASSIC", "ATR")}
    ok = lambda t: all(t.net[t.p == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2
    g = np.random.default_rng(0); N = 1000; hit = 0; days = X["NSX"][0]
    for _ in range(N): z = pd.Series(g.choice([-1, 1], len(days)), days); hit += any(ok(t.assign(net=t.gross * z[t.day].values - COST * t["size"])) for (k, _), t in T.items() if k == "NSX")
    out = dict(luck=hit / N); print(out)
    for (k, v), t in T.items():
        w = (t.day >= "2016-01-01") & (t.day < "2023-03-01"); o = dict(all=st(t), **{f"p{p}": st(t[t.p == p]) for p in range(3)}, paper_years=st(t[w]), paper_years_no_cost=st(t[w], t.gross[w]), other_years=st(t[~w]), no_cost=st(t, t.gross), half_cost=st(t, t.gross - COST / 2 * t["size"]), size1=st(t, t.g1 - COST), size1_no_cost=st(t, t.g1),
            excess=st(t, t.net - t.sm * t["size"] * drift[k][t.p]), exits=t.why.value_counts(normalize=True).round(3).to_dict(), median_stop_bp=round(float(t.dist.median()) * 1e4, 1), median_size=round(float(t["size"].median()), 2)); out[f"{k} {v}"] = o
    for v in ("CLASSIC", "ATR"): o = out[f"NSX {v}"]; o["PASS"] = bool(ok(T["NSX", v]) and o["excess"]["t"] >= 2 and hit / N < .05 and out[f"SPX {v}"]["all"]["t"] >= 2)
    for k, o in out.items():
        if " " in k: bt.log_attempt(PLAN, f"E222 {k}", "all", o); print(k, o.get("PASS", "")); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (Path(__file__).parents[1] / "results" / "E222_opening_range.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
