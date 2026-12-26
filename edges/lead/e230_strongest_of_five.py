"""E230 hold the strongest of the five (plan edges/plans/E230_strongest_of_five.md). Usage: python -m edges.lead.e230_strongest_of_five <E193 dir> <E197 dir> <E200 dir> <Yahoo json dir: HGF PLF PAF>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e207_btc_after_nas import coin
from edges.lib import bt

PLAN = "712acbdf022bbaed27630dc8714e2c94"


def yahoo(z, k):
    r = json.load(open(Path(z) / f"{k}.json"))["chart"]["result"][0]; i = pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d")
    x = pd.Series(r["indicators"]["quote"][0]["close"], pd.DatetimeIndex(i.tolist()).tz_localize("UTC")).dropna(); return x[~x.index.duplicated()]


def table(C, ends):
    """month-end closes, and 6-month deviation of daily returns; a market counts once it has 6 months behind it, and not when its last price is over 10 days old"""
    P, D = {}, {}
    for k, c in C.items():
        c = c[~c.index.duplicated()].sort_index(); j = c.index.searchsorted(ends, side="right") - 1; ok = (j >= 0) & ((ends - c.index[np.maximum(j, 0)]).days <= 10); P[k] = np.where(ok, c.values[np.maximum(j, 0)], np.nan); sd = c.pct_change().rolling("183D", min_periods=60).std().values; D[k] = np.where(ok, sd[np.maximum(j, 0)], np.nan)
    return pd.DataFrame(P, ends), pd.DataFrame(D, ends)


def hold(W, R, cost, fin, days):
    """weights by month start -> net monthly returns; the round trip cost is charged on weight newly bought"""
    new = np.clip(W - np.vstack([np.zeros(W.shape[1]), W[:-1]]), 0, None); return (W * (np.nan_to_num(R) - fin * days[:, None] / 365)).sum(1) - (new * cost).sum(1)


def main(z, z7, zc, y):
    raw = {k: d.load(z, f).c for k, f in dict(NAS100="NDX", US30="DJI", Gold="GCF", Silver="SIF").items()}; raw["Bitcoin"] = coin(zc, "BTC"); n = raw["NAS100"].index; n = n[n < "2026-12-24"]
    ends = pd.DatetimeIndex(pd.Series(n, n).groupby([n.year, n.month]).last()); ends = ends[ends >= "2000-08-31"]
    F = {k: d.load(z, k).c for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: d.load(z7, f.stem).c for f in sorted(Path(z7).glob("*.csv"))} | {k: yahoo(y, k) for k in ("HGF", "PLF", "PAF")}; assert len(F) == 19
    def world(C, cost, fin, top):
        P, D = table(C, ends); m6 = (P / P.shift(6) - 1); R = (P.shift(-1) / P - 1).values[6:-1]; m6v, s = m6.values[6:-1], (m6 / D).values[6:-1]; av = ~np.isnan(m6v) & ~np.isnan(R); days = np.diff(ends[6:].values).astype("timedelta64[D]").astype(int); W = {}
        for v, r in (("RAW", m6v), ("CALM", s)): r = np.where(av & (m6v > 0), r, -np.inf); o = np.argsort(-r, axis=1)[:, :top]; w = np.zeros_like(r); np.put_along_axis(w, o, 1 / top, 1); W[v] = np.where(np.isfinite(r), w, 0)
        return W, R, av, cost, fin, days, av / av.sum(1, keepdims=True)
    A = world(raw, np.array([.0003, .0003, .0005, .0005, .0014]), np.array([.065] * 4 + [.11]), 1); B = world(F, np.full(19, .0006), np.full(19, .065), 4); T = ends[7:]; p = np.digitize(T.year, [2009, 2018]); late = T.year >= 2005
    t = lambda x: float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))); st = lambda x: dict(months=len(x), pct=round(x.mean() * 100, 2), t=round(t(x), 2), worst=round(x.min() * 100, 1), drop=round(float((np.cumprod(1 + x) / np.maximum.accumulate(np.r_[1, np.cumprod(1 + x)])[1:] - 1).min() * 100), 1))
    ok = lambda x: all(x[p == q].mean() > 0 for q in range(3)) and t(x[late]) >= 3 and t(x[p == 2]) >= 2
    W, R, av, c, f, days, eq = A; hold1 = hold(eq, R, c, f, days); hold2 = hold(B[6], *B[1:2], *B[3:6]); print(T[0].date(), T[-1].date(), len(T), "yardstick", st(hold1), "2018on", st(hold1[p == 2])); g = np.random.default_rng(0); N = 1000; hits = dict(RAW=0, CALM=0, any=0); out = dict(yardstick=st(hold1)); beat = {v: [] for v in W}
    for _ in range(N):
        r = np.where(av, g.random(av.shape), -1); q = np.eye(av.shape[1])[r.argmax(1)]; w = []
        for v in W: x = hold(q * (W[v].sum(1, keepdims=True) > 0), R, c, f, days); beat[v].append(t(x[late])); w.append(ok(x)); hits[v] += w[-1]
        hits["any"] += any(w)
    out["luck"] = hits; print(hits)
    for v in W:
        x, x2 = hold(W[v], R, c, f, days), hold(B[0][v], B[1], *B[3:6])
        o = dict(all=st(x), **{f"p{q}": st(x[p == q]) for q in range(3)}, since2005=st(x[late]), over_yardstick2005=st((x - hold1)[late]), over_yardstick2018=st((x - hold1)[p == 2]), foreign=st(x2[late]), foreign_over_all19=st((x2 - hold2)[late]), better_than_random_picks=float(np.mean(t(x[late]) > np.array(beat[v]))), months_held={k: int(a) for k, a in zip(raw, (W[v] > 0).sum(0))}, without_bitcoin_months=st(np.where(W[v][:, 4] > 0, 0, x)[late]))
        o["PASS"] = bool(ok(x) and o["over_yardstick2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign_over_all19"]["t"] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E230 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E230_strongest_of_five.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
