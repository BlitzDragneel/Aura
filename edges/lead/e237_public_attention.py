"""E237 jumps in public attention (plan edges/plans/E237_public_attention.md). Usage: python -m edges.lead.e237_public_attention <Wikimedia json dir> <Yahoo json dir: GLD SLV> <E200 dir: BTC-USD ETH-USD csv>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, s
from edges.lib import bt

PLAN = "6e75d391464c6a3cf3728384e8c55442"
H = 5; V = {"CHASE": 1, "FADE": -1}
cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2020, 2023])


def hot(z, page):
    i = json.load(open(f"{z}/{page}.json"))["items"]; v = pd.Series([x["views"] for x in i], pd.to_datetime([x["timestamp"][:8] for x in i])).asfreq("D"); h = np.log(v / v.shift(1).rolling(60, min_periods=50).median()); q = h.shift(1).rolling(365, min_periods=330).quantile(.95); return (h > q)[q.first_valid_index():]


def trades(c, m, sign, cost, fin):
    """m: hot by calendar day. In at the first close dated after the hot day"""
    T, C = c.index, c.values; R = []; free = 0
    for i in T.searchsorted(m.index[m.values], side="right"):
        if i < max(free, 5) or i + H >= len(C): continue
        side = sign * np.sign(C[i] - C[i - 5])
        if side: R.append((T[i], side, side * (C[i + H] / C[i] - 1), (T[i + H] - T[i]).days)); free = i + H
    t = pd.DataFrame(R, columns=["day", "side", "gross", "days"]); t["net"] = t.gross - cost - fin * t.days * (t.side > 0); t["time"] = t.day.dt.tz_localize("UTC"); t["p"] = cut(t.day); return t


def ok(t): return all((t.p == q).any() and t.net[t.p == q].mean() > 0 for q in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(w, y, z):
    def coin(k): x = pd.read_csv(f"{z}/{k}-USD.csv"); return pd.Series(x.c.values, pd.to_datetime(x.t)).dropna()
    X = {"gold": (fund(y, "GLD"), hot(w, "Gold"), .0005, d.FIN), "bitcoin": (coin("BTC"), hot(w, "Bitcoin"), .001, .11 / 365)}; X2 = {"gold": (fund(y, "SLV"), hot(w, "Silver"), .001, d.FIN), "bitcoin": (coin("ETH"), hot(w, "Ethereum"), .001, .11 / 365)}
    print({k: (str(m.index[0].date()), str(m.index[-1].date()), int(m.sum()), str(c.index[-1].date())) for k, (c, m, _, _) in [*X.items(), ("silver", X2["gold"]), ("ether", X2["bitcoin"])]})
    g = np.random.default_rng(0); N = 1000; names = [f"{k} {v}" for k in X for v in V]; hits = dict.fromkeys([*names, "any"], 0)
    for _ in range(N):
        o = int(g.integers(60, 3300)); r = []
        for k, (c, m, a, f) in X.items(): x = pd.Series(np.roll(m.values, o), m.index); r += [ok(trades(c, x, q, a, f)) for q in V.values()]
        hits["any"] += any(r); [hits.__setitem__(n, hits[n] + b) for n, b in zip(names, r)]
    out = dict(luck=hits); print(hits)
    for k, (c, m, a, f) in X.items():
        r = c.pct_change()[m.index[0]:]; mu = [r[cut(r.index) == p].mean() for p in range(3)]
        for v, sign in V.items():
            t = trades(c, m, sign, a, f); e = trades(X2[k][0], X2[k][1], sign, *X2[k][2:]); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - q * H * mu[p] for n, q, p in zip(t.net, t.side, t.p)])), second=s(e), longs=s(t[t.side > 0]), shorts=s(t[t.side < 0])); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["second"]["t"] >= 2)
            out[f"{k} {v}"] = o; bt.log_attempt(PLAN, f"E237 {k} {v}", "all", o); print(k, v, "PASS" if o["PASS"] else "FAIL"); [print("   ", x, {j: round(u, 2) for j, u in b.items()}) for x, b in o.items() if x != "PASS"]
    (d.ROOT / "results" / "E237_public_attention.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
