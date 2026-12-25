"""E210 the NAS100 dip rule on Bitcoin (plan edges/plans/E210_btc_dip.md). Usage: python -m edges.lead.e210_btc_dip <E200 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e207_btc_after_nas import coin
from edges.lib import bt

PLAN = "e4ae9e2f62466a0149d37bdb71227a81"
cut = lambda y: np.digitize(y, [2019, 2023])


def prep(c):
    k = c.diff() < 0; up = c > c.rolling(200).mean(); sig = up & k & k.shift(fill_value=False) & k.shift(2, fill_value=False); r = c.pct_change().shift(-1); y = cut(c.index.year)
    return c, sig.values, (c > c.rolling(5).mean()).values, np.nan_to_num([r[(y == p) & up].mean() for p in range(3)])


def run(m, sig=None):
    c, s, hi, mu = m; s = s if sig is None else sig; C = c.values; out = []; free = 200
    for i in np.flatnonzero(s):
        if i < free or i + 1 >= len(C): continue
        k = i + 1
        while k < i + 10 and k + 1 < len(C) and not hi[k]: k += 1
        free = k; g = C[k] / C[i] - 1; out.append((c.index[i], g, k - i, g - .0014 - .11 / 365 * (k - i)))
    t = pd.DataFrame(out, columns=["time", "gross", "days", "net"]); t["year"] = t.time.dt.year; t["ex"] = t.gross - mu[cut(t.year)] * t.days; return t


def bar(t):
    p = cut(t.year); return all((p == k).sum() > 4 and t.net[p == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[p == 2]) >= 2


def main(z):
    m = prep(coin(z, "BTC")); t = run(m); p = cut(t.year); g = np.random.default_rng(0); n = 1000; luck = np.mean([bar(run(m, np.roll(m[1], int(g.integers(60, len(m[1]) - 60))))) for _ in range(n)])
    U = {f.stem: run(prep(coin(z, f.stem[:-4]))) for f in sorted(Path(z).glob("*-USD.csv")) if f.stem != "BTC-USD"}; u = pd.concat(U.values())
    o = dict(all=d.st(t), **{f"p{k}": d.st(t[p == k]) for k in range(3)}, excess=d.st(t.assign(net=t.ex)), second=d.st(u), second_2023on=d.st(u[u.year > 2022]), second_excess=d.st(u.assign(net=u.ex)), coins_positive=f"{sum(v.net.mean() > 0 for v in U.values())}/{len(U)}", luck=float(luck))
    o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and luck < .05 and o["second"]["t"] >= 2); bt.log_attempt(PLAN, "E210 D3 BTC", "all", o); print("PASS" if o["PASS"] else "FAIL"); [print("  ", k, v) for k, v in o.items()]
    (d.ROOT / "results" / "E210_btc_dip.json").write_text(json.dumps(o, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
