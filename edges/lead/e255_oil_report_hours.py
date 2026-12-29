"""E255 oil from five minutes after a big stock-report surprise to the settlement (plan edges/plans/E255_oil_report_hours.md).
Usage: python -m edges.lead.e255_oil_report_hours <Forex Factory csv> <WTI parquet> <Brent parquet>   (parquets from edges/lib/histdata.py)"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from edges.lead.e254_oil_gas_reports import reports
from edges.lib import bt

ROOT = Path(__file__).parents[1]
PLAN = hashlib.md5((ROOT / "plans" / "E255_oil_report_hours.md").read_bytes()).hexdigest()
CUT, FIRST, WTI_END = pd.Timestamp("2020-01-01"), pd.Timestamp("2010-11-15"), pd.Timestamp("2023-12-01")
OUT = 14 * 60 + 30
MIN = pd.Timedelta(minutes=1)


def legs(x, days, rep):
    """price before the report, at entry and at exit; rep = report minute of each day. NaN when a price is more than 3 minutes off"""
    T = x.index; o = x.o.values; c = x.c.values; days = pd.DatetimeIndex(days); rep = np.asarray(rep)
    ent = days + pd.to_timedelta(rep + 5, unit="m"); end = days + pd.Timedelta(minutes=OUT); pre = days + pd.to_timedelta(rep - 1, unit="m")
    i = np.minimum(T.searchsorted(ent), len(T) - 1); j = np.maximum(T.searchsorted(end) - 1, 0); k = np.maximum(T.searchsorted(pre) - 1, 0)
    ok_i = (T[i] >= ent) & (T[i] - ent <= 3 * MIN); ok_j = (end - T[j]) <= 4 * MIN; ok_k = (pre - T[k]) <= 4 * MIN
    return pd.DataFrame(dict(day=days, rep=rep, p0=np.where(ok_k, c[k], np.nan), p1=np.where(ok_i, o[i], np.nan), p2=np.where(ok_j, c[j], np.nan)))


def minute(days):
    return np.where(pd.DatetimeIndex(days).dayofweek == 2, 630, 660)


def net(side, a, b):
    return side * (b / a - 1) - .05 / a - .0002


def s(day, gross, n_):
    b = pd.DataFrame(dict(time=pd.DatetimeIndex(day).tz_localize("UTC"), gross=np.asarray(gross), net=np.asarray(n_)))
    if len(b) < 3: return dict(n=len(b))
    k = max(1, int(len(b) * .05))
    return dict(n=len(b), gross=round(b.gross.mean() * 1e4, 1), bp=round(b.net.mean() * 1e4, 1), t=round(bt.tstat_weekly(b), 2), win=round(float((b.net > 0).mean()), 3), worst=round(b.net.min() * 100, 1), without_best_5pct=round(b.net.sort_values().iloc[:-k].mean() * 1e4, 1))


def trades(x, big):
    t = legs(x, big.index, minute(big.index)); t["side"] = big.bull.values
    return t.dropna(subset=["p1", "p2"]).reset_index(drop=True)


def main(csv, wti, bco):
    W, B = pd.read_parquet(wti), pd.read_parquet(bco); r = reports(csv)["oil"]; r = r[r.index >= FIRST]; big = r[r.big]
    w, b = trades(W, big[big.index <= WTI_END]), trades(B, big); t = pd.concat([w, b[b.day > WTI_END]], ignore_index=True)
    print("big surprises", len(big), "traded", len(t), "WTI", len(w), "Brent alone", len(b), t.day.min().date(), t.day.max().date())
    f = lambda q, g=1: s(q.day, g * q.side * (q.p2 / q.p1 - 1), net(g * q.side, q.p1, q.p2)); old = t.day < CUT
    first = t.dropna(subset=["p0"]); m = first.side * (first.p1 / first.p0 - 1)
    out = dict(all=f(t), to2019=f(t[old]), judged=f(t[~old]), brent_alone=f(b), brent_judged=f(b[b.day >= CUT]), wti_alone=f(w), buys=f(t[t.side > 0]), shorts=f(t[t.side < 0]), opposite=f(t, -1), move_to_entry=s(first.day, m, m))
    out["years"] = {int(y): [round(net(q.side, q.p1, q.p2).mean() * 1e4), len(q)] for y, q in t.groupby(t.day.dt.year)}
    # random days: weekdays without a report, same period, sides and clock times
    rng = np.random.default_rng(0); N = 2000; tot = np.zeros(N); al = pd.bdate_range(FIRST, t.day.max()); al = al[~al.isin(reports(csv)["oil"].index)]
    for part in (True, False):
        for rm in (630, 660):
            q = t[(old == part) & (t.rep == rm)]
            if not len(q): continue
            d = al[(al < CUT) == part]; u = pd.concat([legs(W, d[d <= WTI_END], np.full((d <= WTI_END).sum(), rm)), legs(B, d[d > WTI_END], np.full((d > WTI_END).sum(), rm))]).dropna(subset=["p1", "p2"])
            a, e, side = u.p1.values, u.p2.values, q.side.values
            for n_ in range(N): j = rng.choice(len(u), len(q), replace=False); tot[n_] += net(side, a[j], e[j]).sum()
    out["beats_random_pct"] = round(float((tot / len(t) < out["all"]["bp"] / 1e4).mean()) * 100, 1); out["random_mean_bp"] = round(tot.mean() / len(t) * 1e4, 1)
    out["smallest_edge_bp_for_t3"] = round(3 * abs(out["all"]["bp"] / out["all"]["t"]), 0)
    out["PASS"] = bool(all(out[k]["bp"] > 0 and out[k]["t"] >= 2 for k in ("to2019", "judged", "brent_alone")) and out["all"]["t"] >= 3 and out["beats_random_pct"] > 95)
    bt.log_attempt(PLAN, "E255 follow from +5 min to 14:30", "all", out); print("PASS" if out["PASS"] else "FAIL"); [print("  ", a, c) for a, c in out.items()]
    (ROOT / "results" / "E255_result.json").write_text(json.dumps(out, indent=1, default=float)); return t, b


if __name__ == "__main__":
    main(*sys.argv[1:])
