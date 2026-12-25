"""E220 days next to market holidays (plan edges/plans/E220_us_holidays.md). Usage: python -m edges.lead.e220_us_holidays <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "6a9ca30991a1ccbe327ac27477222bb4"
ODD = set(pd.to_datetime(["2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14", "2004-06-11", "2007-01-02", "2012-10-29", "2012-10-30", "2018-12-05", "2025-01-09"])); V = {"PRE": (-1, 0), "POST": (0, 1), "BOTH": (-1, 1)}
cut = lambda t: np.digitize(t.dt.year, [2005, 2016]); s = lambda q: {k: float(v) for k, v in d.st(q).items() if k in ("n", "bp", "t", "win", "worst")}


def closes(z, k): c = d.load(z, k).c; c.index = pd.DatetimeIndex(c.index.strftime("%Y-%m-%d").tolist()); return c[~c.index.duplicated()]
def gaps(ix): w = pd.bdate_range(ix[0], ix[-1]); return w[~w.isin(ix)]


def last_before(ix, H, longest=9):
    """positions of the last session before each closed stretch"""
    p = np.unique(ix.searchsorted(H) - 1); return np.array([i for i in p if 1 <= i < len(ix) - 1 and (ix[i + 1] - ix[i]).days <= longest], int)


def trades(c, P, v, cost):
    a, b = V[v]; P = P[(P + a >= 0) & (P + b < len(c))]; C, T = c.values, c.index; g = C[P + b] / C[P + a] - 1; days = (T[P + b] - T[P + a]).days.values; return pd.DataFrame(dict(time=T[P + b], key=T[P], gross=g, days=days, net=g - cost - d.FIN * days))


def pool(L): t = pd.concat(L).groupby("key").agg(time=("time", "max"), gross=("gross", "mean"), days=("days", "mean"), net=("net", "mean")).reset_index(drop=True).sort_values("time"); t["time"] = t.time.dt.tz_localize("UTC"); t["year"] = t.time.dt.year; t["p"] = cut(t.time); return t
def bar(t): return all(t.net[t.p == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t[t.p > 0]) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(z, z7):
    X = {k: closes(z, k) for k in ("NDX", "DJI")}; X = {k: c[(c.index >= "1993-01-01") & (c.index < "2026-12-25")] for k, c in X.items()}; H = gaps(X["NDX"].index).intersection(gaps(X["DJI"].index)); H = H[~H.isin(list(ODD))]; H = H[H > "1993-01-04"]
    n = pd.Series(1, H).groupby(H.year).sum(); print("holidays a year", n.value_counts().to_dict(), "odd years", n[(n < 8) | (n > 10)].to_dict(), "last", [str(h.date()) for h in H[-9:]])
    U = {k: closes(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: closes(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; U = {k: c[c.index >= "2005-01-01"] for k, c in U.items()}
    P = {k: last_before(c.index, H) for k, c in X.items()}; Q = {k: last_before(c.index, (lambda q: q[~q.isin(H)])(gaps(c.index))) for k, c in U.items()}; print("foreign holidays", {k: len(q) for k, q in Q.items()})
    get = lambda v, P: pool([trades(c, P[k], v, d.COST) for k, c in X.items()]); g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); N = 1000
    for _ in range(N):
        o = int(g.integers(5, 6000)); w = [v for v in V if bar(get(v, {k: np.sort((P[k] + o) % (len(c) - 3)) + 1 for k, c in X.items()}))]
        for v in w: hits[v] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits); print(hits)
    for v, (a, b) in V.items():
        t = get(v, P); m = np.mean([c.pct_change().groupby(np.digitize(c.index.year, [2005, 2016])).mean().values for c in X.values()], axis=0) * (b - a); u = pool([trades(c, Q[k], v, .0006) for k, c in U.items()])
        o = dict(since2005=s(t[t.p > 0]), **{f"p{k}": s(t[t.p == k]) for k in range(3)}, excess=s(t[t.p > 0].assign(net=(t.gross - m[t.p])[t.p > 0])), second=s(u), second_2016on=s(u[u.p == 2])); o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["second"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E220 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, b) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E220_us_holidays.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
