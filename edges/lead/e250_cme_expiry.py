"""E250 Bitcoin around the CME futures expiry (plan edges/plans/E250_cme_expiry.md).
Usage: python -m edges.lead.e250_cme_expiry get <dir> | run <dir>"""
import json, sys, time, urllib.request
import numpy as np, pandas as pd
from dateutil.easter import easter
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import s
from edges.lib import bt

PLAN = "b88fb306e701f6cde85bcddc8708fc1f"
V = {"BEFORE-BUY": (-72, 1), "BEFORE-SHORT": (-72, -1), "AFTER-BUY": (0, 1), "AFTER-SHORT": (0, -1)}; H = 72
cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2021, 2024])


def get(z, pair):
    t, end, R = int(pd.Timestamp("2017-11-20", tz="UTC").timestamp()), int(time.time()), {}
    while t < end:
        q = urllib.request.Request(f"https://www.bitstamp.net/api/v2/ohlc/{pair}/?step=3600&limit=1000&start={t}", headers={"User-Agent": "research-script"}); x = json.load(urllib.request.urlopen(q, timeout=30))["data"]["ohlc"]; R.update({int(b["timestamp"]): float(b["open"]) for b in x}); t += 3600000; time.sleep(.15)
    json.dump(R, open(f"{z}/{pair}.json", "w")); print(pair, len(R))


def load(z, pair):
    x = pd.Series({int(k): v for k, v in json.load(open(f"{z}/{pair}.json")).items()}).sort_index(); x.index = pd.to_datetime(x.index, unit="s", utc=True); y = x.resample("h").first(); print(pair, y.index[0], y.index[-1], "missing hours", int(y.isna().sum())); return y.ffill()


def expiries(last):
    R = []
    for m in pd.date_range("2017-12-31", last, freq="ME"):
        e = m - pd.Timedelta(days=(m.weekday() - 4) % 7)
        while e.weekday() > 4 or e.date() == easter(e.year) - pd.Timedelta(days=2) or (e.month, e.day) in ((12, 25), (12, 26)): e -= pd.Timedelta(days=1)
        R.append((e + pd.Timedelta(hours=16)).tz_localize("Europe/London").tz_convert("UTC"))
    return pd.DatetimeIndex(R)


def trades(c, j, off, e):
    """j: positions of the expiries in c"""
    i = j + off; i = i[(i >= 0) & (i + H < len(c))]; T, C = c.index[i], c.values; g = e * (C[i + H] / C[i] - 1); return pd.DataFrame(dict(day=T, time=T, gross=g, days=3, net=g - .001 - (e > 0) * .11 / 365 * 3, p=cut(T)))


def ok(t): return all((t.p == q).any() and t.net[t.p == q].mean() > 0 for q in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(z):
    c, x = load(z, "btcusd"), load(z, "ethusd"); X = expiries("2026-12-31"); X = X[X + pd.Timedelta(hours=H) <= c.index[-1]]; print(len(X), X[0], X[-1], "not Friday:", [str(a.date()) for a in X if a.weekday() != 4]); j = c.index.get_indexer(X); assert (j >= 0).all(); L = len(c); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): k = np.sort((j + int(g.integers(96, L - 96))) % L); w = [v for v, (o, e) in V.items() if ok(trades(c, k, o, e))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    r = c.shift(-H) / c - 1; mu = [r[cut(r.index) == p].mean() for p in range(3)]; out = dict(luck=hits); print(hits, "average 72 h bp", [round(m * 1e4) for m in mu]); k = x.index.get_indexer(X[X >= "2021-02-08"]); assert (k >= 0).all()
    for v, (a, e) in V.items():
        t = trades(c, j, a, e); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[n - e * mu[p] for n, p in zip(t.net, t.p)])), ether=s(trades(x, k, a, e))); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["ether"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E250 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", q, {i: round(u, 2) for i, u in b.items()}) for q, b in o.items() if q != "PASS"]
    (d.ROOT / "results" / "E250_cme_expiry.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    [get(sys.argv[2], p) for p in ("btcusd", "ethusd")] if sys.argv[1] == "get" else main(sys.argv[2])
