"""E167: does the candle memory's information predict big moves in PIPS (absolute), not just relative to ATR?
Plan: edges/plans/E167_abs_bigmove.md. Usage: python -m edges.lead.e167_abs_bigmove <state_dir with memory/*_bars.csv>"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd

from edges.lib import bt
from edges.memory.features import RICH, describe_rich

SEED = Path(__file__).resolve().parents[1] / "memory" / "seed"
MD5 = "66ac124a348cbfc55bbe414f4488ea13"
W = 1920   # 20 days of 15m candles


def frame(sym, state):
    B = pd.read_csv(Path(state) / "memory" / f"{sym}_bars.csv", index_col=0, parse_dates=True)
    if B.index.tz is None:
        B.index = B.index.tz_localize("UTC")
    p = SEED / f"{sym}_15m.parquet"
    f = pd.concat([pd.read_parquet(p).astype(float), B]) if p.exists() else B
    return f[~f.index.duplicated(keep="last")].sort_index()[["o", "h", "l", "c"]].astype(float)


def build(f):
    X = describe_rich(f)[RICH].copy()
    tr = pd.concat([f.h - f.l, (f.h - f.c.shift()).abs(), (f.l - f.c.shift()).abs()], axis=1).max(axis=1)
    X["atr_pct"] = tr.rolling(14).mean() / f.c
    past4 = (f.h.rolling(16).max() - f.l.rolling(16).min()) / f.c          # range of the last 4h (closed)
    past24 = (f.h.rolling(96).max() - f.l.rolling(96).min()) / f.c
    X["past4_rel"] = past4 / past4.rolling(W, min_periods=W // 2).median()
    X["past24_rel"] = past24 / past24.rolling(W, min_periods=W // 2).median()
    X["hour"] = f.index.hour + f.index.minute / 60
    X["wd"] = f.index.weekday
    q80 = past4.rolling(W, min_periods=W // 2).quantile(0.8)                 # past-only threshold
    fut = (f.h[::-1].rolling(16).max()[::-1].shift(-1) - f.l[::-1].rolling(16).min()[::-1].shift(-1)) / f.c
    y = (fut >= q80).astype(float)
    y[fut.isna() | q80.isna()] = np.nan
    X["how"] = f.index.weekday * 96 + f.index.hour * 4 + f.index.minute // 15
    X["p4rank"] = past4.rolling(W, min_periods=W // 2).rank(pct=True)
    return X, y, fut


def prec(sel, y):
    return (float(y[sel].mean()) if sel.sum() else float("nan")), int(sel.sum())


def run(sym, state):
    f = frame(sym, state)
    X, y, fut = build(f)
    ok = X[RICH + ["atr_pct", "past4_rel", "past24_rel"]].notna().all(axis=1) & y.notna()
    X, y = X[ok], y[ok]
    n = len(X); i1, i2 = int(n * .5), int(n * .75)
    feats = RICH + ["atr_pct", "past4_rel", "past24_rel", "hour", "wd"]
    P = dict(n_estimators=200, num_leaves=15, learning_rate=0.05, verbose=-1)
    D, V, F = slice(0, i1), slice(i1, i2), slice(i2, n)
    m = lgb.LGBMClassifier(**P).fit(X[feats].iloc[D], y.iloc[D])
    pd_ = m.predict_proba(X[feats].iloc[D])[:, 1]
    cut = float(np.quantile(pd_, 0.95))
    sched = y.iloc[D].groupby(X.how.iloc[D]).mean()
    s_cut = float(np.quantile(X.how.iloc[D].map(sched), 0.95))
    v_cut = float(np.quantile(X.p4rank.iloc[D], 0.95))
    out = dict(market=sym, n=n, start=str(X.index[0]), end=str(X.index[-1]), cut=round(cut, 3))
    for name, sl, model in (("validation", V, m), ("final", F, lgb.LGBMClassifier(**P).fit(X[feats].iloc[:i2], y.iloc[:i2]))):
        yy = y.iloc[sl]; p = model.predict_proba(X[feats].iloc[sl])[:, 1]
        pm, nm = prec(p >= cut, yy)
        ps, ns = prec((X.how.iloc[sl].map(sched) >= s_cut).values, yy)
        pv, nv = prec((X.p4rank.iloc[sl] >= v_cut).values, yy)
        # fixed alert rate comparison: top 5% of this period for each, so rates match exactly
        k = max(1, int(len(yy) * .05))
        top = lambda s: float(yy.values[np.argsort(-np.asarray(s, float))[:k]].mean())
        r = dict(base=round(float(yy.mean()), 3), model=round(pm, 3), model_n=nm, sched=round(ps, 3), sched_n=ns, vol=round(pv, 3), vol_n=nv,
                 top5_model=round(top(p), 3), top5_sched=round(top(X.how.iloc[sl].map(sched).fillna(0)), 3), top5_vol=round(top(X.p4rank.iloc[sl]), 3),
                 med_range_pct_alert=round(float(fut.reindex(yy.index)[p >= cut].median() * 100), 3) if nm else None,
                 med_range_pct_all=round(float(fut.reindex(yy.index).median() * 100), 3))
        r["pass"] = bool(r["top5_model"] >= 0.40 and r["top5_model"] >= max(r["top5_sched"], r["top5_vol"]) + 0.05)
        out[name] = r
        bt.log_attempt(MD5, f"E167 {sym}", name, dict(precision=r["top5_model"], base=r["base"], n=k))
    out["PASS"] = out["validation"]["pass"] and out["final"]["pass"] and sym in ("BTCUSD", "XAUUSD", "XAGUSD")
    return out, m, feats, cut


if __name__ == "__main__":
    res = []
    for s in ["BTCUSD", "XAUUSD", "XAGUSD", "NAS100", "US30"]:
        r = run(s, sys.argv[1])[0]; res.append(r); print(json.dumps(r), flush=True)
    Path(__file__).resolve().parents[1].joinpath("results", "E167_abs_bigmove.json").write_text(json.dumps(res, indent=1))
