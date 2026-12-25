"""E216 20/10-day breakout on NAS100 and US30 (plan edges/plans/E216_index_breakout.md). Usage: python -m edges.lead.e216_index_breakout <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e200_btc_trend import alpha_t, breakout, dd, mean_t
from edges.lib import bt

PLAN = "b891a4ef28e44d40dc63aa931e807a5d"; ann = lambda r: round(float(r.mean() * 252 * 100), 1); cut = lambda ix: np.digitize(ix.year, [2005, 2016])


def net(c, p):
    days = np.r_[0, np.diff(c.index.values).astype("timedelta64[D]").astype(int)]; q = np.r_[0, p[:-1]]; return pd.Series(q * (c.pct_change().fillna(0).values - d.FIN * days) - np.abs(np.diff(np.r_[0, q])) * d.COST / 2, c.index)


def book(X, p=None): return pd.concat([net(c, breakout(c, 20, 10) if p is None else p(c, k)) for k, c in X.items()], axis=1).fillna(0).mean(axis=1).sort_index()


def bar(b):
    y = cut(b.index); return all(b[y == k].mean() > 0 for k in range(3)) and mean_t(b[y > 0].values)[1] >= 3 and mean_t(b[y == 2].values)[1] >= 2


def main(z, z7):
    X = {k: d.load(z, k).c for k in ("NDX", "DJI")}; X = {k: c[(c.index >= "1992-01-02") & (c.index < "2026-12-25")] for k, c in X.items()}
    U = {k: d.load(z, k).c for k in ("GSPC", "RUT", "GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: d.load(z7, f.stem).c for f in sorted(Path(z7).glob("*.csv"))}; U = {k: c[c.index >= "2005-01-01"] for k, c in U.items()}
    b = book(X); h = book(X, lambda c, k: np.ones(len(c))); y = cut(b.index); P = {k: breakout(c, 20, 10) for k, c in X.items()}; g = np.random.default_rng(0); hits = 0; n = 1000
    for _ in range(n): o = int(g.integers(60, len(b) - 60)); hits += bar(book(X, lambda c, k: np.roll(P[k], o)))
    S = lambda r: [ann(r), round(mean_t(r.values)[1], 2)]; u = book(U); uh = book(U, lambda c, k: np.ones(len(c))); a = y > 0
    o = dict(since2005=S(b[a]), **{f"p{k}": S(b[y == k]) for k in range(3)}, alpha_t=round(alpha_t(b[a].values, h[a].values)[1], 2), drop=dd(b[a].values), hold=[*S(h[a]), dd(h[a].values)], luck=hits / n, second=S(u), second_2016on=S(u[u.index.year > 2015]), second_alpha_t=round(alpha_t(u.values, uh.values)[1], 2), **{k: S(net(c, P[k])[c.index.year >= 2005]) for k, c in X.items()}, in_market=round(float(np.mean([p.mean() for p in P.values()])), 2))
    o["PASS"] = bool(bar(b) and o["alpha_t"] >= 2 and o["luck"] < .05 and o["second"][1] >= 2); bt.log_attempt(PLAN, "E216 T1 NAS100+US30", "all", o); [print(k, v) for k, v in o.items()]
    (d.ROOT / "results" / "E216_index_breakout.json").write_text(json.dumps(o, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
