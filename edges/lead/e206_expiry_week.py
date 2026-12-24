"""E206 NAS100 in options-expiry week and the week after (plan edges/plans/E206_expiry_week.md). Usage: python -m edges.lead.e206_expiry_week <E193 csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "1b0bebf910e18421629188065d3e068f"
R = ["O1", "O2", "O3"]; cut = lambda y: np.digitize(y, [2005, 2016])


def weeks(c):
    """one row per calendar week: Friday's date, position of the last close, of the last close before Friday"""
    fri = c.index.normalize() + pd.to_timedelta(4 - c.index.weekday, unit="D"); x = pd.DataFrame(dict(fri=fri, i=np.arange(len(c)), wd=c.index.weekday)); g = x.groupby("fri")
    w = pd.DataFrame(dict(last=g.i.max(), thu=x[x.wd < 4].groupby("fri").i.max())).reset_index(); w["exp"] = (w.fri.dt.day >= 15) & (w.fri.dt.day <= 21); return w[w.thu.notna()].reset_index(drop=True)


def run(c, w, flag, r):
    k = np.flatnonzero(flag); k = k[(k > 0) & (k + 1 < len(w))]; a = w["last"].values; t = w.thu.values.astype(int); i, j, s = {"O1": (a[k - 1], a[k], 1), "O2": (a[k - 1], t[k], 1), "O3": (a[k], a[k + 1], -1)}[r]
    C, T = c.values, c.index; g = s * (C[j] / C[i] - 1); days = (T[j] - T[i]).days.values; q = pd.DataFrame(dict(time=T[i], gross=g, days=days, bars=j - i, side=s, net=g - d.COST - (d.FIN * days if s > 0 else 0))); q["year"] = T[j].year; return q


def bar(t):
    k = cut(t.year); return all(t.net[k == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[k == 2]) >= 2


def main(z):
    X = {m: d.load(z, k).c for m, k in (("NAS100", "NDX"), ("S&P500", "GSPC"), ("Russell", "RUT"), ("US30", "DJI"))}; X = {m: c[(c.index >= "1985-10-01") & (c.index < "2026-12-19")] for m, c in X.items()}; W = {m: weeks(c) for m, c in X.items()}
    c, w = X["NAS100"], W["NAS100"]; r1 = c.pct_change(); mu = np.array([r1[cut(c.index.year) == p].mean() for p in range(3)]); g = np.random.default_rng(0); hits = dict.fromkeys(R + ["any"], 0); n = 1000; mon = (w.fri.dt.year * 12 + w.fri.dt.month).values
    groups = [v for v in pd.Series(np.arange(len(w))).groupby(mon).apply(np.array)]
    for _ in range(n):
        f = np.zeros(len(w), bool); f[[v[g.integers(len(v))] for v in groups]] = True; h = [r for r in R if bar(run(c, w, f, r))]
        for r in h: hits[r] += 1
        hits["any"] += bool(h)
    out = dict(luck=hits, expiry_weeks=int(w.exp.sum())); print(out)
    for r in R:
        t = run(c, w, w.exp.values, r); k = cut(t.year); o2 = run(c, w, ~w.exp.values, r); s2 = pd.concat([run(X[m], W[m], W[m].exp.values, r) for m in list(X)[1:]]).groupby("time")[["net", "gross", "days"]].mean().reset_index(); s2["year"] = s2.time.dt.year
        o = dict(all=d.st(t), **{f"p{p}": d.st(t[k == p]) for p in range(3)}, excess=d.st(t.assign(net=t.gross - t.side * mu[k] * t.bars)), other_weeks=d.st(o2), second=d.st(s2), second_2016on=d.st(s2[s2.year > 2015])); o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2)
        out[r] = o; bt.log_attempt(PLAN, f"E206 {r}", "all", o); print(r, "PASS" if o["PASS"] else "FAIL"); [print("   ", x, {b: float(v) for b, v in q.items() if b in ("n", "bp", "t", "win", "gross", "worst")}) for x, q in o.items() if x != "PASS"]
    (d.ROOT / "results" / "E206_expiry_week.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
