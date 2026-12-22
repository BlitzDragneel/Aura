"""E186 straddle at BTC big-move alerts on real Deribit trades (plan edges/plans/E186_btc_alert_options.md).
Usage: python -m edges.lead.e186_btc_alert_options <state_dir> <cache_dir>"""
import json, math, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import httpx, lightgbm as lgb, numpy as np, pandas as pd
from edges.lead.e168_abs_bigmove import build, frame
from edges.lead.e173_e168_clean import contiguous, declump
from edges.lib import bt
from edges.memory.bigmove import FEATS, P

PLAN = "14562e0a74a3679f14f08be191a7e81a"
H = pd.Timedelta("1h")
FEE, HALF = 0.0003, 0.03
cl = httpx.Client(timeout=30)


def trades(t, cache):
    a = int(t.timestamp() * 1000)
    f = Path(cache) / f"{a}.json"
    if not f.exists():
        for k in range(4):
            r = cl.get("https://history.deribit.com/api/v2/public/get_last_trades_by_currency_and_time",
                       params=dict(currency="BTC", kind="option", start_timestamp=a, end_timestamp=a + 1_800_000, count=1000, sorting="asc"))
            if r.status_code == 200:
                break
            time.sleep(2 * (k + 1))
        r.raise_for_status()
        f.write_text(json.dumps([[x["timestamp"], x["instrument_name"], x["iv"], x["index_price"]] for x in r.json()["result"]["trades"]]))
    x = pd.DataFrame(json.loads(f.read_text()), columns=["ts", "name", "iv", "S"])
    if len(x):
        p = x.name.str.split("-", expand=True)
        x["exp"] = pd.to_datetime(p[1], format="%d%b%y", utc=True) + 8 * H
        x["K"] = p[2].astype(float)
    return x


def straddle(S, K, iv, yrs):
    if yrs <= 0:
        return abs(S - K)
    s = iv / 100 * math.sqrt(yrs); d1 = math.log(S / K) / s + s / 2; N = lambda z: .5 * (1 + math.erf(z / math.sqrt(2)))
    return S * (2 * N(d1) - 1) - K * (2 * N(d1 - s) - 1)


def fee(S, v, rate=FEE):
    return min(2 * rate * S, .125 * v)


def one(t, c, cache):
    """t: close time of the alert candle."""
    x = trades(t, cache)
    if not len(x):
        return None
    x = x[(x.iv > 0) & ((x.K / x.S - 1).abs() <= .02) & (x.exp - t >= 6 * H) & (x.exp - t <= 54 * H)]
    n = x.groupby("exp").size(); n = n[n >= 2]
    if not len(n):
        return None
    e = n.index[0]; x = x[x.exp == e]; S, iv = float(x.S.median()), float(x.iv.median())
    yr = lambda u: (e - u).total_seconds() / 31_536_000
    v = straddle(S, S, iv, yr(t)); paid = v * (1 + HALF) + fee(S, v)
    r = dict(t=t, S=S, iv=iv, hours=(e - t) / H, premium_pct=v / S * 100)
    y = trades(t + 4 * H, cache)
    if len(y):
        y = y[(y.iv > 0) & (y.exp == e) & ((y.K / y.S - 1).abs() <= .03)]
        if len(y) >= 2:
            S2, iv2 = float(y.S.median()), float(y.iv.median()); w = straddle(S2, S, iv2, yr(t + 4 * H))
            r.update(iv2=iv2, move_pct=(S2 / S - 1) * 100, X4=(w * (1 - HALF) - fee(S2, w)) / paid - 1, X4_gross=w / v - 1)
    q = e - pd.Timedelta("15min")
    if q in c.index:
        w = abs(float(c[q]) - S); r.update(XE=(w - fee(S, w, .00015)) / paid - 1, XE_gross=w / v - 1)
    return r


def st(x):
    x = x.dropna()
    if len(x) < 10:
        return dict(n=len(x))
    d = x.groupby(x.index.floor("D")).mean()
    return dict(n=len(x), days=len(d), mean=round(float(x.mean()), 3), median=round(float(x.median()), 3), win=round(float((x > 0).mean()), 3), day_t=round(float(d.mean() / d.std(ddof=1) * len(d) ** .5), 2))


def main(state, cache):
    f = frame("BTCUSD", state)
    X, y, _ = build(f)
    ok = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False)
    X, y = X[ok], y[ok]
    n = len(X); t1, t2 = X.index[int(n * .5)], X.index[int(n * .75)]
    out = {}
    al = {}
    for name, a, b in (("validation", t1, t2), ("final", t2, X.index[-1] + pd.Timedelta("1s"))):
        tr = X.index < a - pd.Timedelta("4h15min")
        m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr])
        cut = float(np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], .95))
        ev = (X.index >= a) & (X.index < b)
        p = pd.Series(m.predict_proba(X.loc[ev, FEATS])[:, 1], index=X.index[ev])
        al[name] = declump(p.index[p >= cut])
    every = pd.DatetimeIndex(np.concatenate([v.values for v in map(pd.DatetimeIndex, al.values())])).tz_localize("UTC")
    for name, ts in al.items():
        ts = pd.DatetimeIndex(ts); ct = [t - 7 * 24 * H for t in ts]
        ct = [t for t in ct if abs(every - t).min() > 4 * H]
        res = dict(alerts=len(ts), start=str(ts[0]), end=str(ts[-1]))
        for lab, L in (("alert", ts), ("control", ct)):
            with ThreadPoolExecutor(5) as ex:
                R = [r for r in ex.map(lambda t: one(t + pd.Timedelta("15min"), f.c, cache), L) if r]
            T = pd.DataFrame(R).set_index("t")
            res[lab] = dict(priced=len(T), iv=round(float(T.iv.median()), 1), iv_4h_later=round(float(T.iv2.median()), 1), premium_pct=round(float(T.premium_pct.median()), 2),
                            abs_move_pct=round(float(T.move_pct.abs().median()), 2), **{k: st(T[k]) for k in ("X4", "X4_gross", "XE", "XE_gross")})
        out[name] = res
        bt.log_attempt(PLAN, "E186 straddle", name, res["alert"]["X4"])
    F, V = out["final"], out["validation"]
    out["PASS"] = bool(F["alert"]["X4"]["mean"] > 0 and F["alert"]["X4"]["day_t"] >= 2 and F["alert"]["X4"]["days"] >= 40 and V["alert"]["X4"]["mean"] > 0 and F["alert"]["X4"]["mean"] > F["control"]["X4"]["mean"])
    Path(__file__).resolve().parents[1].joinpath("results", "E186_btc_alert_options.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out))


if __name__ == "__main__":
    main(*sys.argv[1:3])
