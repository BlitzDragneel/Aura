"""E203 the E200 breakout on gold and silver (plan edges/plans/E203_metals_breakout.md). Usage: python -m edges.lead.e203_metals_breakout <E193 csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e200_btc_trend import alpha_t, breakout, dd, mean_t
from edges.lib import bt

PLAN = "d1281ea79033572e96be242269f1f482"
M = {"Gold": ("GCF", .0002), "Silver": ("SIF", .0005)}
ann = lambda r: round(float(r.mean() * 252 * 100), 1)


def net(c, p, fee):
    r = c.pct_change().fillna(0).values; days = np.r_[0, np.diff(c.index.values).astype("timedelta64[D]").astype(int)]; q = np.r_[0, p[:-1]]
    return q * r - np.abs(np.diff(np.r_[0, q])) * fee - (q > 0) * .065 / 365 * days


def main(z):
    g = np.random.default_rng(0); out = {}; W = {}; draws = 1000; hits = np.zeros(draws, bool)
    for m, (k, fee) in M.items():
        c = d.load(z, k).c; y = np.digitize(c.index.year, [2011, 2019]); hold = net(c, np.ones(len(c)), fee)
        bar = lambda n: all(n[y == i].mean() > 0 for i in range(3)) and mean_t(n)[1] >= 3 and mean_t(n[y == 2])[1] >= 2
        for r, p in (("T1", breakout(c, 20, 10)), ("T5", breakout(c, 20, 10, True))):
            for i in range(draws): hits[i] |= bar(net(c, np.roll(p, int(g.integers(60, len(c) - 60))), fee))
            n = net(c, p, fee); a = alpha_t(n, hold)
            o = dict(ann=ann(n), t=round(mean_t(n)[1], 2), **{f"p{i}": [ann(n[y == i]), round(mean_t(n[y == i])[1], 2)] for i in range(3)}, alpha_t=round(a[1], 2), dd=dd(n), in_market=round(float(np.mean(p != 0)), 2), hold=[ann(hold), round(mean_t(hold)[1], 2), dd(hold)]); o["bar"] = bool(bar(n) and a[1] >= 2)
            out[f"{m} {r}"] = o; bt.log_attempt(PLAN, f"E203 {m} {r}", "all", o); print(m, r, json.dumps(o))
    out["luck_any"] = float(hits.mean()); print("luck", out["luck_any"]); (d.ROOT / "results" / "E203_metals_breakout.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
