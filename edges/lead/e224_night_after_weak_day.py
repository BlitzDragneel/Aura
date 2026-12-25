"""E224 NAS100 at night after a weak day (plan edges/plans/E224_night_after_weak_day.md). Usage: python -m edges.lead.e224_night_after_weak_day <nsx.parquet> <spx.parquet>  (files from edges.lib.histdata)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lib.histdata import sessions

PLAN = "d6c10e21c56d97c369bcac5ad7a3259f"
COST = 3e-4; MIN = np.timedelta64(1, "m"); per = lambda D: np.digitize(D.year, [2016, 2021]); V = [(w, k) for w in ("EVE", "EUR") for k in ("DOWN", "BIG")]


def nights(f):
    """one row per session: the night's two gross returns and whether the day was weak"""
    x = pd.read_parquet(f); D, s = sessions(x, 330); T, O = x.index.values.astype("datetime64[m]"), x.o.values; c = pd.Series(s["c"][:, -1], D); r = c.pct_change().where(pd.Series(D, D).diff().dt.days <= 5); a = r.abs().rolling(20).mean().shift(1)
    day = D.values.astype("datetime64[D]"); fri = D.weekday == 4; at = lambda d, m: d.astype("datetime64[m]") + m * MIN

    def price(t): i = np.minimum(np.searchsorted(T, t), len(T) - 1); return np.where((T[i] >= t) & (T[i] - t <= 30 * MIN), O[i], np.nan)
    nxt = day + np.where(fri, 3, 1); out = price(at(nxt, 210)); t = pd.DataFrame(dict(EVE=out / price(at(day + np.where(fri, 2, 0), 1085)) - 1, EUR=out / price(at(nxt, 90)) - 1, DOWN=r < 0, BIG=r < -a, ok=r.notna() & a.notna()), D)
    t = t[t.ok & (t.index.year >= 2011) & (t.index < "2026-11-13")]; t["time"] = t.index.tz_localize("UTC"); t["p"] = per(t.index); return t


def st(q, x): q = q.assign(net=x).dropna(subset=["net"]); return dict(n=len(q), bp=round(float(q.net.mean()) * 1e4, 1), t=round(float(bt.tstat_weekly(q)), 2), win=round(float((q.net > 0).mean()), 3), worst=round(float(q.net.min()) * 100, 1))


def main(a, b):
    X = {k: nights(f) for k, f in (("NSX", a), ("SPX", b))}; print({k: (len(t), t[["EVE", "EUR"]].notna().sum().to_dict()) for k, t in X.items()})
    def ok(t, w): q = t.assign(net=t[w] - COST).dropna(subset=["net"]); return all(q.net[q.p == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(q) >= 3 and bt.tstat_weekly(q[q.p == 2]) >= 2
    t = X["NSX"]; g = np.random.default_rng(0); hit = 0; size = {k: t[k].groupby(t.p).sum() for k in ("DOWN", "BIG")}; pos = [np.flatnonzero(t.p == p) for p in range(3)]
    for _ in range(1000): pick = {k: t.iloc[np.sort(np.concatenate([g.choice(pos[p], size[k][p], replace=False) for p in range(3)]))] for k in size}; hit += any(ok(pick[k], w) for w, k in V)
    out = dict(luck=hit / 1000); print(out)
    for m, t in X.items():
        for w in ("EVE", "EUR"): out[f"{m} {w} every night"] = dict(no_cost=st(t, t[w]))
        for w, k in V:
            q = t[t[k]]; rest = t[~t[k]].groupby("p")[w].mean(); o = out[f"{m} {w}-{k}"] = dict(all=st(q, q[w] - COST), **{f"p{p}": st(q[q.p == p], q[w][q.p == p] - COST) for p in range(3)}, no_cost=st(q, q[w]), excess=st(q, q[w] - COST - q.p.map(rest)))
    for w, k in V: o = out[f"NSX {w}-{k}"]; q = X["NSX"]; o["PASS"] = bool(ok(q[q[k]], w) and o["excess"]["t"] >= 2 and hit < 50 and out[f"SPX {w}-{k}"]["all"]["t"] >= 2)
    for k, o in out.items():
        if " " in k: bt.log_attempt(PLAN, f"E224 {k}", "all", o); print(k, o.get("PASS", "")); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (Path(__file__).parents[1] / "results" / "E224_night_after_weak_day.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
