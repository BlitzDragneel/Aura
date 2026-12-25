"""E221 noise band day trade (plan edges/plans/E221_noise_band.md). Usage: python -m edges.lead.e221_noise_band <nsx.parquet> <spx.parquet>  (files from edges.lib.histdata)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lib.histdata import sessions

PLAN = "6778fcb9d816f5c549511b608b08bc4f"
CHECK = range(30, 361, 30); COST = 3e-4; per = lambda D: np.digitize(D.year, [2016, 2021])


def book(D, s, opp):
    """one row per day with a trade: summed gross return, round trips, side x minutes"""
    o, h, l, c = (s[k] for k in "ohlc"); op = o[:, 0]; mv = np.abs(c / op[:, None] - 1); vw = np.cumsum((h + l + c) / 3, 1) / np.arange(1, 391); R = []
    for i in range(14, len(D)):
        if (D[i] - D[i - 1]).days > 5: continue
        u = mv[i - 14:i].mean(0); pc = c[i - 1, -1]; up = max(op[i], pc) * (1 + u); lo = min(op[i], pc) * (1 - u); pos = 0; g = 0.; n = 0; e = 0.; at = 0; sm = 0
        for k in [*CHECK, 390]:
            p = c[i, k - 1]; a, b = up[k - 1], lo[k - 1]; v = vw[i, k - 1]; new = pos
            if k == 390: new = 0
            elif p > a: new = 1
            elif p < b: new = -1
            elif not opp: new = 0
            if k < 390 and not opp and ((new == 1 and p < max(a, v)) or (new == -1 and p > min(b, v))): new = 0
            if new != pos:
                f = c[i, 389] if k == 390 else o[i, k]
                if pos: g += pos * (f / e - 1); n += 1; sm += pos * (k - at)
                if new: e, at = f, k
                pos = new
        if n: R.append((D[i], g, n, sm))
    t = pd.DataFrame(R, columns=["day", "gross", "n", "sm"]); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = per(pd.DatetimeIndex(t.day)); t["net"] = t.gross - COST * t.n; return t


def st(t, x=None):
    q = t if x is None else t.assign(net=x)
    return dict(days=len(q), trips=int(q.n.sum()), bp=round(q.net.mean() * 1e4, 1), t=round(float(bt.tstat_weekly(q)), 2), win=round(float((q.net > 0).mean()), 3), worst=round(q.net.min() * 100, 1)) if len(q) > 20 else dict(days=len(q))


def main(a, b):
    X = {k: sessions(pd.read_parquet(p), 330) for k, p in (("NSX", a), ("SPX", b))}; X = {k: (D[D.year >= 2011], {q: v[D.year >= 2011] for q, v in s.items()}) for k, (D, s) in X.items()}
    drift = {k: np.array([np.log(s["c"][per(D) == p][:, -1] / s["o"][per(D) == p][:, 0]).mean() / 390 for p in range(3)]) for k, (D, s) in X.items()}
    T = {(k, v): book(D, s, v == "OPP") for k, (D, s) in X.items() for v in ("FULL", "OPP")}
    ok = lambda t: all(t.net[t.p == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2
    g = np.random.default_rng(0); N = 1000; hit = 0; days = X["NSX"][0]
    for _ in range(N): z = pd.Series(g.choice([-1, 1], len(days)), days); hit += any(ok(t.assign(net=t.gross * z[t.day].values - COST * t.n)) for (k, _), t in T.items() if k == "NSX")
    out = dict(sessions={k: len(D) for k, (D, _) in X.items()}, luck=hit / N); print(out)
    for (k, v), t in T.items():
        o = dict(all=st(t), **{f"p{p}": st(t[t.p == p]) for p in range(3)}, after_publication=st(t[t.day >= "2024-05-10"]), before_costs=st(t, t.gross), half_cost=st(t, t.gross - COST / 2 * t.n), excess=st(t, t.net - t.sm * drift[k][t.p])); out[f"{k} {v}"] = o
    for v in ("FULL", "OPP"):
        o = out[f"NSX {v}"]; o["PASS"] = bool(ok(T["NSX", v]) and o["excess"]["t"] >= 2 and hit / N < .05 and out[f"SPX {v}"]["all"]["t"] >= 2)
    for k, o in out.items():
        if " " in k: bt.log_attempt(PLAN, f"E221 {k}", "all", o); print(k, o.get("PASS", "")); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (Path(__file__).parents[1] / "results" / "E221_noise_band.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
