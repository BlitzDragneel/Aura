"""E170 order book / liquidations / OI / funding -> direction (plan edges/plans/E170_book_liquidations.md).
Usage: python -m edges.lead.e170_book <recorder_dir> <state_dir>"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd

from edges.lib import bt

PLAN = "507eae7d54d4e24c273da83137919fa8"
COST = {"BTCUSD": 0.0014, "XAUUSD": 0.0004, "XAGUSD": 0.0008}
PER = [("disc", "2026-11-17", "2026-12-04"), ("val", "2026-12-04", "2026-12-12"), ("final", "2026-12-12", "2026-12-21")]
W3, W7 = 288, 672


def pq(s, q, w):
    return s.rolling(w, min_periods=96).quantile(q).shift(1)          # past only


def load(rec):
    D = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{rec}/*.csv"))])
    D["t"] = pd.to_datetime(D.utc, utc=True)
    return D


def signals(g):
    g = g.sort_values("t").drop_duplicates("t").set_index("t")
    S = pd.DataFrame(index=g.index)
    for k, (b, a) in {"H1": ("bid_05", "ask_05"), "H1b": ("bid_025", "ask_025"), "H1c": ("bid_1", "ask_1")}.items():
        imb = (g[b] - g[a]) / (g[b] + g[a])
        S[k] = np.where(imb > pq(imb, .7, W3), 1, np.where(imb < pq(imb, .3, W3), -1, 0))
    S["imb05"] = (g.bid_05 - g.ask_05) / (g.bid_05 + g.ask_05)
    # liquidations in the last hour (4 snapshots, each covers its 15m)
    ll, ls = g.liq_long_usd.fillna(0).rolling(4).sum(), g.liq_short_usd.fillna(0).rolling(4).sum()
    tot = ll + ls
    big = tot > pq(tot, .8, W3)
    S["H2"] = np.where(big & (ll > 2 * ls), 1, np.where(big & (ls > 2 * ll), -1, 0))
    # open interest vs last hour's move
    doi = g.oi_usd.pct_change(4)
    r1 = g.price.pct_change(4)
    S["H3"] = np.where(doi > pq(doi, .8, W3), np.sign(r1), np.where(doi < pq(doi, .2, W3), -np.sign(r1), 0))
    f = g.funding.astype(float)
    S["H4"] = np.where(f > pq(f, .8, W7), -1, np.where(f < pq(f, .2, W7), 1, 0))
    if g.taker_buy.notna().mean() > .5:
        tb = g.taker_buy / (g.taker_buy + g.taker_sell)
        S["H5"] = np.where(tb > pq(tb, .7, W3), 1, np.where(tb < pq(tb, .3, W3), -1, 0))
        lr = g.ls_ratio.astype(float)
        S["H6"] = np.where(lr > pq(lr, .8, W3), -1, np.where(lr < pq(lr, .2, W3), 1, 0))
    # forward returns from the recorder's own price, matched in time (+-5 min)
    px = g.price
    for h, lab in ((pd.Timedelta("1h"), "f1h"), (pd.Timedelta("4h"), "f4h")):
        idx = px.index.get_indexer(px.index + h, method="nearest", tolerance=pd.Timedelta("5min"))
        fut = pd.Series(np.where(idx >= 0, px.values[np.clip(idx, 0, None)], np.nan), index=px.index)
        S[lab] = fut / px - 1
    return S


def bigmove_flags(sym, state, times):
    """E168 model trained only on candles before 17 Nov; top-5% cut from its training predictions."""
    from edges.lead.e168_abs_bigmove import build, frame
    from edges.memory.bigmove import FEATS, P
    F = frame(sym, state)
    X, y, _ = build(F)
    ok = X[FEATS].notna().all(axis=1)
    tr = ok & y.notna() & (X.index < pd.Timestamp("2026-11-16 20:00", tz="UTC"))
    m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr])
    cut = np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], .95)
    bar = (times.floor("15min") - pd.Timedelta("15min"))               # last candle closed at snapshot time
    Xq = X.reindex(bar)
    good = Xq[FEATS].notna().all(axis=1).values
    p = np.full(len(times), np.nan)
    p[good] = m.predict_proba(Xq.loc[good, FEATS])[:, 1]
    return pd.Series(p >= cut, index=times)


def dstat(x, t):
    x = pd.Series(np.asarray(x, float)); d = pd.Series(pd.to_datetime(t)).dt.floor("D").values
    if len(x) < 5:
        return dict(n=int(len(x)), avg_bp=None, t=None)
    mu = x.mean(); g = (x - mu).groupby(d).sum(); var = (g ** 2).sum() / len(x) ** 2
    return dict(n=int(len(x)), avg_bp=round(float(mu) * 1e4, 1), t=round(float(mu / np.sqrt(var)), 2) if var > 0 else None)


def main(rec, state):
    D = load(rec)
    out = {}
    for sym in COST:
        S = signals(D[D.market == sym])
        S["H7"] = 0
        bm = bigmove_flags(sym, state, S.index) if sym in ("BTCUSD", "XAUUSD") else pd.Series(False, index=S.index)
        S.loc[bm.values, "H7"] = np.sign(S.loc[bm.values, "imb05"]).values
        res = {}
        for rule in [c for c in S.columns if c.startswith("H")]:
            for hz, step in (("f1h", 4), ("f4h", 16)):
                r = {}
                for per, a, b in PER:
                    g = S[(S.index >= a) & (S.index < b)].iloc[::step] if rule != "H7" else S[(S.index >= a) & (S.index < b)]
                    g = g[(g[rule] != 0) & g[hz].notna()]
                    if rule == "H7":                       # one per 4h at big-move moments
                        keep, last = [], None
                        for t in g.index:
                            if last is None or t - last >= pd.Timedelta("4h"):
                                keep.append(t); last = t
                        g = g.loc[keep]
                    gross = g[rule] * g[hz]
                    r[per] = dict(dstat(gross - COST[sym], g.index), gross_bp=round(float(gross.mean()) * 1e4, 1) if len(g) else None)
                    bt.log_attempt(PLAN, f"E170 {sym} {rule} {hz}", per, r[per])
                f, v, d = r["final"], r["val"], r["disc"]
                r["PASS"] = bool(rule != "H7" and f["avg_bp"] is not None and f["avg_bp"] > 0 and (f["t"] or 0) >= 2 and (v["avg_bp"] or -1) > 0 and (d["avg_bp"] or -1) > 0)
                res[f"{rule} {hz}"] = r
        out[sym] = res
    Path(__file__).resolve().parents[1].joinpath("results", "E170_book_liquidations.json").write_text(json.dumps(out, indent=1))
    for sym, res in out.items():
        for k, r in res.items():
            print(sym, k, *[f"{p}: n{r[p]['n']} net{r[p]['avg_bp']} gross{r[p].get('gross_bp')} t{r[p]['t']}" for p in ("disc", "val", "final")], "PASS" if r["PASS"] else "")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
