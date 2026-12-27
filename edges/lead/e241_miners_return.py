"""E241 Bitcoin when miners come back (plan edges/plans/E241_miners_return.md). Usage: python -m edges.lead.e241_miners_return <dir with btc.json ltc.json: community-api.coinmetrics.io asset-metrics HashRate,PriceUSD>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import s
from edges.lib import bt

PLAN = "863f5ebf8a60b33c7e9e87ea96a86147"
cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2017, 2022]); V = {"20 days": 20, "60 days": 60}


def load(z, k, first):
    """closes and entry marks (the day after the averages cross)"""
    x = pd.DataFrame(json.load(open(f"{z}/{k}.json"))["data"]); x.index = pd.to_datetime(x.time.str[:10]); x = x[["HashRate", "PriceUSD"]].astype(float).asfreq("D"); h = x.HashRate; b = h.rolling(30, min_periods=28).mean() < h.rolling(60, min_periods=56).mean(); m = ~b & (b.shift(1).rolling(10).sum() == 10); m = m.shift(1, fill_value=False); q = x.PriceUSD[first:]; print(k, "missing prices", int(q.isna().sum()), "missing hash", int(h[first:].isna().sum())); return q.ffill(), m[first:].values


def trades(c, m, h, cost):
    T, C = c.index, c.values; R = []; free = 0
    for i in np.flatnonzero(m):
        if i >= free and i + h < len(C): R.append((T[i], C[i + h] / C[i] - 1)); free = i + h
    t = pd.DataFrame(R, columns=["day", "gross"]); t["days"] = h; t["net"] = t.gross - cost - .11 / 365 * h; t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); return t


def ok(t): return all((t.p == q).any() and t.net[t.p == q].mean() > 0 for q in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(z):
    c, m = load(z, "btc", "2012"); l, lm = load(z, "ltc", "2014"); print("signals", [str(x.date()) for x in c.index[m]]); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(g.integers(60, len(c) - 60)); w = [v for v, h in V.items() if ok(trades(c, np.roll(m, o), h, .001))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); r = c.pct_change(); mu = [r[cut(r.index) == p].mean() for p in range(3)]
    for v, h in V.items():
        t = trades(c, m, h, .001); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - h * mu[p] for n, p in zip(t.net, t.p)])), litecoin=s(trades(l, lm, h, .002))); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["litecoin"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E241 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E241_miners_return.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
