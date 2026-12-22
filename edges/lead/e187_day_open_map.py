"""E187 the day's open as a map (plan edges/plans/E187_day_open_map.md). Usage: python -m edges.lead.e187_day_open_map <Binance zip dir>"""
import json, sys
import numpy as np, pandas as pd
from scipy.stats import norm
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from edges.lead import e183_volume_accum_dist as e
from edges.lib import bt

PLAN = "9a31381b26f6fcbcf849e37b0c0687d0"
TS = {"BTCUSD": (4, 8, 13, 16)}
NYT = (9, 14, 16, 18)            # hours after 18:00 New York = 03:00, 08:00, 10:00, 12:00
BUCK = [0, .1, .25, .5, .75, 99]
FEAT = ["ad", "rng", "eff", "yr", "a5", "cross"]


def keep(x):
    """E187b: keep zero-volume bars, their prices are real (Yahoo's opening hour)."""
    x = x[list("ohlcv")].dropna(subset=list("ohlc")).sort_index()
    return x[~x.index.duplicated()]


def days(m, x):
    """List of (date, hourly frame) with the hour index since the day's open."""
    if m == "BTCUSD":
        loc, need = x.index, 22
        k, hr = loc.floor("D"), loc.hour
    else:
        loc = x.index.tz_convert("America/New_York").tz_localize(None) + pd.Timedelta("6h")
        k, hr, need = loc.floor("D"), loc.hour, 21
    x = x.assign(day=k, hr=hr)
    x = x[x.hr < (24 if m == "BTCUSD" else 23)]
    return [(d, g) for d, g in x.groupby("day") if len(g) >= need and g.hr.iloc[0] == 0]


def table(m, x):
    rows, tr, D = [], [], days(m, x)
    rg = np.array([g.h.max() - g.l.min() for _, g in D])
    n = 24 if m == "BTCUSD" else 23
    for i in range(14, len(D)):
        d, g = D[i]; adr = rg[i - 14:i].mean(); o = g.o.iloc[0]; C = (g.c.values - o) / adr; Hi = (g.h.values - o) / adr; Lo = (g.l.values - o) / adr; Op = (g.o.values - o) / adr
        hr = g.hr.values; cost = e.SPREAD[m] / adr; end = C[-1]; R = Hi.max() - Lo.min()
        base = dict(m=m, day=d, i=i, end=end, trend=float(abs(end) >= .6 * R and abs(end) >= .5), R=R, adr=adr)
        s = np.sign(C)
        for j, T in enumerate(TS.get(m, NYT)):
            k = int((hr < T).sum())                       # bars closed by T
            if k < 2 or k >= len(C):
                continue
            q, r = C[k - 1], Hi[:k].max() - Lo[:k].min()
            rows.append(dict(base, j=j, dist=q, ad=abs(q), rng=r, eff=abs(q) / max(r, 1e-9), yr=rg[i - 1] / adr, a5=rg[i - 5:i].mean() / adr,
                             cross=int((np.diff(s[:k][s[:k] != 0]) != 0).sum()), left=n - T, same=float(np.sign(end) == np.sign(q)), rest=(end - q) * np.sign(q),
                             newext=float((Hi[k:].max() > Hi[:k].max()) if q > 0 else (Lo[k:].min() < Lo[:k].min()))))
            side = np.sign(q)
            for name, go, dr, stop in ((f"F{j}", abs(q) >= .25, side, 0.0), (f"S{j}", abs(q) >= 1, -side, q + .5 * side)):
                if go:
                    tr.append(dict(m=m, day=d, i=i, rule=name, net=walk(Op, Hi, Lo, C, k, dr, stop) - cost))
        # first close back through the open after a close at least 0.3 ADR on the other side
        up = dn = False
        for k in range(1, len(C) - 1):
            up |= C[k - 1] >= .3; dn |= C[k - 1] <= -.3
            dr = -1 if up and C[k] < 0 else (1 if dn and C[k] > 0 else 0)
            if dr:
                tr.append(dict(m=m, day=d, i=i, rule="X", net=walk(Op, Hi, Lo, C, k + 1, dr, C[k] - .3 * dr) - cost, held=float(np.sign(end) == dr)))
                break
    A, B = pd.DataFrame(rows), pd.DataFrame(tr)
    cut = 14 + int((len(D) - 14) * .6)
    A["test"], B["test"] = A.i >= cut, B.i >= cut
    return A, B


def walk(O, H, L, C, k, d, stop):
    en = O[k]
    if (en - stop) * d <= 0:
        return 0.0
    for q in range(k, len(C)):
        if (L[q] <= stop) if d == 1 else (H[q] >= stop):
            return ((min(stop, O[q]) if d == 1 else max(stop, O[q])) - en) * d
    return (C[-1] - en) * d


def main(z):
    Y = {"XAUUSD": e.yahoo("GC"), "NAS100": e.yahoo("NQ"), "US30": e.yahoo("YM")}
    X = {"BTCUSD": e.clean(e.perp(z, "BTCUSDT", "1h")), "XAGUSD": e.clean(e.perp(z, "XAGUSDT", "1h")), **{m: keep(x) for m, x in Y.items()}}
    old = {(m, d) for m, x in Y.items() for d in table(m, e.clean(x))[0].day.unique()}      # days the first run already saw
    A, B = zip(*[table(m, x) for m, x in X.items()]); A, B = pd.concat(A, ignore_index=True), pd.concat(B, ignore_index=True)
    out = dict(days={m: dict(n=int(g.day.nunique()), test_from=str(g[g.test].day.min().date())) for m, g in A.groupby("m")})
    # 1 bias
    A["b"] = pd.cut(A.ad, BUCK, labels=["0-.1", ".1-.25", ".25-.5", ".5-.75", ">.75"], include_lowest=True).astype(str)
    L = A[~A.test]
    s = L.groupby(["m", "j"]).apply(lambda g: np.sqrt((g.rest ** 2).mean() / g.left.iloc[0])).rename("s")
    A = A.join(s, on=["m", "j"]); A["rw"] = norm.cdf(A.ad / (A.s * np.sqrt(A.left)))
    lk = A[~A.test].groupby(["j", "b"]).same.mean().rename("emp"); A = A.join(lk, on=["j", "b"])
    q = A[A.test]
    out["bias"] = dict(brier_formula=round(((q.rw - q.same) ** 2).mean(), 4), brier_learned=round(((q.emp - q.same) ** 2).mean(), 4), brier_coin=.25)
    out["bias_table"] = {f"{j} {b}": dict(n=len(g), learn=round(g[~g.test].same.mean(), 3), test=round(g[g.test].same.mean(), 3), formula=round(g.rw.mean(), 3),
                                          rest_learn=round(g[~g.test].rest.mean(), 3), rest_test=round(g[g.test].rest.mean(), 3), newext=round(g.newext.mean(), 3)) for (j, b), g in A.groupby(["j", "b"])}
    out["bias_market"] = {f"{m} {j}": dict(n=len(g), test=round(g[g.test].same.mean(), 3), formula=round(g[g.test].rw.mean(), 3)) for (m, j), g in A.groupby(["m", "j"])}
    # 2 trend day
    tq = {}
    for j in range(4):
        a, b = A[(A.j == j) & ~A.test], A[(A.j == j) & A.test]
        r = dict(base_learn=round(a.trend.mean(), 3), base_test=round(b.trend.mean(), 3), brier_base=round(((a.trend.mean() - b.trend) ** 2).mean(), 4))
        for nm, F in (("model", FEAT), ("dist_only", ["ad"])):
            mu, sd = a[F].mean(), a[F].std()
            lr = LogisticRegression(C=1.0).fit((a[F] - mu) / sd, a.trend); p = lr.predict_proba((b[F] - mu) / sd)[:, 1]
            r[nm] = dict(brier=round(((p - b.trend) ** 2).mean(), 4), auc=round(roc_auc_score(b.trend, p), 3))
            if nm == "model":
                r["coef"] = dict(zip(F, lr.coef_[0].round(2).tolist())); r["mu"] = mu.round(4).to_dict(); r["sd"] = sd.round(4).to_dict(); r["icpt"] = round(float(lr.intercept_[0]), 3)
                g = pd.qcut(p, 5, labels=False, duplicates="drop"); r["calib"] = [[round(float(p[g == k].mean()), 2), round(float(b.trend.values[g == k].mean()), 2), int((g == k).sum())] for k in range(g.max() + 1)]
        tq[j] = r
    out["trend"] = tq
    # 4 trades
    B["time"] = pd.to_datetime([str(d)[:10] for d in B.day], utc=True)
    out["trades"] = {}
    for r, g in B.groupby("rule"):
        a, b = g[~g.test], g[g.test]
        mk = {m: round(v.net.mean(), 3) for m, v in b.groupby("m")}
        o = dict(learn=[len(a), round(a.net.mean(), 3), round(float(bt.tstat_weekly(a)), 2)], test=[len(b), round(b.net.mean(), 3), round(float(bt.tstat_weekly(b)), 2)], win=round((b.net > 0).mean(), 3), markets=mk)
        if r == "X":
            o["held_to_close"] = [round(a.held.mean(), 3), round(b.held.mean(), 3)]
        o["PASS"] = bool(o["test"][1] > 0 and o["test"][2] >= 2.8 and o["learn"][1] > 0 and sum(v > 0 for v in mk.values()) >= 3)
        out["trades"][r] = o; bt.log_attempt(PLAN, f"E187 {r}", "test", o)
    N = B[B.m.isin(list(Y)) & ~pd.Series([(m, d) in old for m, d in zip(B.m, B.day)], index=B.index)]
    out["new_days"] = {r: dict(n=len(g), mean=round(g.net.mean(), 3), t=round(float(bt.tstat_weekly(g)), 2), win=round((g.net > 0).mean(), 3), markets={m: [len(v), round(v.net.mean(), 3)] for m, v in g.groupby("m")}) for r, g in N.groupby("rule")}
    f = out["new_days"]["F1"]
    out["CONFIRM_F1"] = dict(ok=bool(f["mean"] > 0 and f["t"] >= 2 and sum(v[1] > 0 for v in f["markets"].values()) >= 2))
    bt.log_attempt(PLAN, "E187b F1 new days", "2024-08..2026-12", f)
    B.to_pickle("/tmp/claude-0/s/618260279914/scratchpad/e187_trades.pkl"); A.to_pickle("/tmp/claude-0/s/618260279914/scratchpad/e187_rows.pkl")
    out["per_day_trades"] = {m: dict(n=len(g)) for m, g in B.groupby("m")}
    (e.ROOT / "results" / "E187_day_open_map.json").write_text(json.dumps(out, indent=1, default=float))
    for k, v in out.items():
        print(k); [print("  ", a, b) for a, b in v.items()]


if __name__ == "__main__":
    main(sys.argv[1])
