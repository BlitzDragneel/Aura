"""E205 NAS100 around Fed decisions and first Fridays (plan edges/plans/E205_fed_days.md). Usage: python -m edges.lead.e205_fed_days <E193 csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "aff044c7433ce4f2a24c0b35a1ba1140"
R = ["F1", "F2", "F3", "J1"]; cut = lambda y: np.digitize(y, [2005, 2016])


def flags(ix):
    """exit-day flags: the trade is the one-day move INTO the flagged day"""
    f = pd.read_csv(d.ROOT / "data" / "fomc_dates.csv", parse_dates=["date"]).date.dt.tz_localize("UTC"); F = np.asarray(ix.isin(f)); assert F.sum() > 200; j = np.asarray((ix.weekday == 4) & (ix.day <= 7)); return {"F1": F, "F2": np.r_[F[1:], False], "F3": np.r_[False, F[:-1]], "J1": j}


def table(c):
    days = np.r_[0, np.diff(c.index.values).astype("timedelta64[D]").astype(int)]; g = c.pct_change().values; return pd.DataFrame(dict(time=c.index, gross=g, days=days, net=g - d.COST - d.FIN * days, year=c.index.year))


def bar(t):
    k = cut(t.year); return all(t.net[k == i].mean() > 0 for i in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[k == 2]) >= 2


def main(z):
    X = {m: d.load(z, k).c for m, k in (("NAS100", "NDX"), ("S&P500", "GSPC"), ("Russell", "RUT"), ("US30", "DJI"))}; X = {m: c[(c.index >= "1993-12-31") & (c.index < "2026-12-24")] for m, c in X.items()}
    T = {m: table(c).iloc[1:] for m, c in X.items()}; G = {m: {k: v[1:] for k, v in flags(c.index).items()} for m, c in X.items()}; t = T["NAS100"]; mu = np.array([t.gross[cut(t.year) == i].mean() for i in range(3)])
    g = np.random.default_rng(0); hits = dict.fromkeys(R + ["any"], 0); n = 1000
    for _ in range(n):
        q = int(g.integers(5, len(t) - 5)); w = [r for r in R if bar(t[np.roll(G["NAS100"][r], q)])]
        for r in w: hits[r] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits, drift_bp=(mu * 1e4).round(1).tolist()); print(out)
    for r in R:
        a = t[G["NAS100"][r]]; k = cut(a.year); s2 = pd.concat([T[m][G[m][r]] for m in list(X)[1:]]).groupby("time").mean().reset_index(); s2["year"] = s2.time.dt.year
        o = dict(all=d.st(a), **{f"p{i}": d.st(a[k == i]) for i in range(3)}, since2012=d.st(a[a.year >= 2012]), excess=d.st(a.assign(net=a.gross - mu[k])), second=d.st(s2), second_2016on=d.st(s2[s2.year > 2015])); o["PASS"] = bool(bar(a) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2)
        out[r] = o; bt.log_attempt(PLAN, f"E205 {r}", "all", o); print(r, "PASS" if o["PASS"] else "FAIL"); [print("   ", x, {b: float(v) for b, v in q.items() if b in ("n", "bp", "t", "win", "gross", "worst")}) for x, q in o.items() if x != "PASS"]
    (d.ROOT / "results" / "E205_fed_days.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
