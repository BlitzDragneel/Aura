"""E215 turn of the month on Bitcoin (plan edges/plans/E215_btc_turn.md). Usage: python -m edges.lead.e215_btc_turn <E193 dir> <E200 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e207_btc_after_nas import coin, cut
from edges.lib import bt

PLAN = "f31e59986be0f17d3bdeeee0f332e3c0"


def windows(ix):
    m = ix.year * 12 + ix.month; out = []
    for u in np.unique(m)[:-1]:
        i = np.flatnonzero(m == u)
        if len(i) > 14 and i[-1] + 3 < len(ix): out.append((ix[i[-5]], ix[i[-1] + 3]))
    return out


def run(c, W, off=None):
    mu = c.pct_change(); y = cut(c.index.year); mu = [mu[y == p].mean() for p in range(3)]; out = []
    for j, (a, b) in enumerate(W):
        if off is not None: s = pd.Timedelta(days=int(off[j])); a, b = a + s, b + s
        if a in c.index and b in c.index: g = c[b] / c[a] - 1; n = (b - a).days; out.append((a, g, n, g - .0014 - .11 / 365 * n, g - mu[int(cut(a.year))] * n))
    t = pd.DataFrame(out, columns=["time", "gross", "days", "net", "ex"]); t["year"] = t.time.dt.year; return t


def bar(t):
    p = cut(t.year); return all(t.net[p == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[p == 2]) >= 2


def main(z, zc):
    W = windows(d.load(z, "NDX").c.index); W = [w for w in W if w[0] >= pd.Timestamp("2014-09-17", tz="UTC")]; c = coin(zc, "BTC"); t = run(c, W); p = cut(t.year); g = np.random.default_rng(0); L = [run(c, W, g.integers(0, 30, len(W))) for _ in range(1000)]
    U = {f.stem[:-4]: run(coin(zc, f.stem[:-4]), W) for f in sorted(Path(zc).glob("*-USD.csv")) if f.stem != "BTC-USD"}; u = pd.concat(U.values()).groupby("time")[["net", "gross", "days", "ex"]].mean().reset_index(); u["year"] = u.time.dt.year
    o = dict(all=d.st(t), **{f"p{k}": d.st(t[p == k]) for k in range(3)}, excess=d.st(t.assign(net=t.ex)), coins=d.st(u), coins_2023on=d.st(u[u.year > 2022]), coins_excess=d.st(u.assign(net=u.ex)), coins_positive=f"{sum(v.net.mean() > 0 for v in U.values())}/{len(U)}",
             luck=float(np.mean([bar(x) for x in L])), random_windows_better=float(np.mean([x.net.mean() >= t.net.mean() for x in L])))
    o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and o["luck"] < .05 and o["coins"]["t"] >= 2); bt.log_attempt(PLAN, "E215 turn BTC", "all", o); print("PASS" if o["PASS"] else "FAIL"); [print("  ", k, {a: float(b) for a, b in v.items()} if isinstance(v, dict) else v) for k, v in o.items()]
    (d.ROOT / "results" / "E215_btc_turn.json").write_text(json.dumps(o, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
