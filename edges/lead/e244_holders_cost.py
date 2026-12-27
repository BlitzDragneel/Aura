"""E244 Bitcoin against what its holders paid (plan edges/plans/E244_holders_cost.md). Usage: python -m edges.lead.e244_holders_cost <dir with btc.json eth.json ltc.json: community-api.coinmetrics.io asset-metrics CapMVRVCur,PriceUSD>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import s
from edges.lead.e241_miners_return import cut, ok
from edges.lib import bt

PLAN = "afd3b4b520b5e815a472b2dd568a4edc"
V = {"CHEAP-20": ("lo", 1, 20), "CHEAP-60": ("lo", 1, 60), "DEAR-20": ("hi", -1, 20), "DEAR-60": ("hi", -1, 60)}


def load(z, k, first):
    x = pd.DataFrame(json.load(open(f"{z}/{k}.json"))["data"]); x.index = pd.to_datetime(x.time.str[:10]); x = x[["CapMVRVCur", "PriceUSD"]].astype(float).asfreq("D"); m = x.CapMVRVCur; q = m.shift(1).rolling(1000, min_periods=700).quantile(.9); a = {"lo": m < 1, "hi": m > q}; c = x.PriceUSD[first:]; print(k, "missing", int(c.isna().sum()), int(m[first:].isna().sum()), "days", {n: int(v[first:].sum()) for n, v in a.items()}); return c.ffill(), {n: v.shift(1, fill_value=False)[first:].values for n, v in a.items()}


def trades(c, m, side, h, cost):
    T, C = c.index, c.values; R = []; free = 0
    for i in np.flatnonzero(m):
        if i >= free and i + h < len(C): R.append((T[i], side * (C[i + h] / C[i] - 1))); free = i + h
    t = pd.DataFrame(R, columns=["day", "gross"]); t["days"] = h; t["net"] = t.gross - cost - (.11 / 365 * h if side > 0 else 0); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); return t


def spells(t): g = (t.day.diff().dt.days >= 180).cumsum(); x = t.groupby(g).net.mean(); return dict(n=len(x), bp=x.mean() * 1e4, t=x.mean() / x.std() * len(x) ** .5 if len(x) > 2 else 0., win=(x > 0).mean(), first=[f"{a:%Y-%m}" for a in t.groupby(g).day.min()])


def main(z):
    c, a = load(z, "btc", "2012"); alt = [load(z, "eth", "2017"), load(z, "ltc", "2014")]; g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(g.integers(60, len(c) - 60)); w = [v for v, (k, e, h) in V.items() if ok(trades(c, np.roll(a[k], o), e, h, .001))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); r = c.pct_change(); mu = [r[cut(r.index) == p].mean() for p in range(3)]
    for v, (k, e, h) in V.items():
        t = trades(c, a[k], e, h, .001); b = pd.concat([trades(x, y[k], e, h, .002) for x, y in alt]).sort_values("time", ignore_index=True); sp = spells(t); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - e * h * mu[p] for n, p in zip(t.net, t.p)])), coins=s(b)); print(v, "spells", sp); o["PASS"] = bool(ok(t) and sp["t"] >= 2 and sp["n"] >= 5 and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["coins"]["t"] >= 2)
        out[v] = o | dict(spells=sp); bt.log_attempt(PLAN, f"E244 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", q, {k: round(x, 2) for k, x in b.items()}) for q, b in o.items() if q != "PASS"]
    (d.ROOT / "results" / "E244_holders_cost.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
