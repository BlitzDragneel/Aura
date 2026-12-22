"""E191 grade each volume burst: will the next 4h be big? (plan edges/plans/E191_burst_grade.md)
Usage: python -m edges.lead.e191_burst_grade <dir with Binance 1m zips>"""
import json, sys
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lead import e189_whale_flow as w
from edges.lead.e168_abs_bigmove import build
from edges.lead.e173_e168_clean import contiguous, day_t, declump
from edges.lib import bt
from edges.memory.bigmove import FEATS, P

PLAN = "1d37e2130f2e3f9c5fbf2a7a9ffe3eb8"
PB = dict(n_estimators=200, num_leaves=7, learning_rate=0.03, min_child_samples=40, verbose=-1)
EXTRA = ["p4rank", "bv", "bm", "since", "v15m", "with24", "beyond"]
BF = FEATS + EXTRA


def candidates(x, f, X):
    """x: 1m o h l c qv. One row per burst, read at the first quarter-hour after it + 1 minute."""
    v5 = x.qv.rolling(5).sum(); r5 = x.c / x.c.shift(5) - 1
    med = v5.shift(5).rolling(1440, min_periods=720).median(); sd = r5.shift(5).rolling(1440, min_periods=720).std()
    bi = w.first_in(((v5 >= 8 * med) & (r5.abs() >= 3 * sd) & (med > 0)).values, 240)
    T = x.index[bi]; Q = (T + pd.Timedelta("1min")).ceil("15min")                # the 15m bar that contains the burst has closed at Q
    past4 = (f.h.rolling(16).max() - f.l.rolling(16).min()) / f.c; bar = past4.rolling(1920, min_periods=960).quantile(.8)
    v15 = x.qv.resample("15min").sum(); vr = v15 / v15.rolling(96, min_periods=48).median().shift(1)
    hi, lo = f.h.rolling(96).max().shift(1), f.l.rolling(96).min().shift(1); r24 = f.c / f.c.shift(96) - 1
    B = pd.DataFrame(dict(t=T, last=Q - pd.Timedelta("15min"), side=np.sign(r5.values[bi]), bv=(v5 / med).values[bi], bm=(r5.abs() / sd).values[bi], org=x.c.shift(5).values[bi]))
    B = B[B["last"].isin(f.index)].set_index("last", drop=False); B = B[~B.index.duplicated()]
    k = B.index; c = f.c.reindex(k)
    B["since"] = (c / B.org - 1) * B.side / X.atr_pct.reindex(k); B["v15m"] = vr.reindex(k); B["with24"] = np.sign(r24.reindex(k)) * B.side
    B["beyond"] = np.where(B.side > 0, c / hi.reindex(k) - 1, 1 - c / lo.reindex(k)) / X.atr_pct.reindex(k); B["need"] = bar.reindex(k)
    return B.join(X[FEATS + ["p4rank", "how"]].reindex(k))


def outcome(x, B):
    H, L, O = x.h.values, x.l.values, x.o.values; p = x.index.get_indexer(B["last"] + pd.Timedelta("16min")); r = np.full(len(B), np.nan)
    for j, i in enumerate(p):
        if i >= 0 and i + 240 <= len(O):
            r[j] = (H[i:i + 240].max() - L[i:i + 240].min()) / O[i]
    return pd.Series(r, index=B.index)


def fit_cut(Z, y):
    k = int(len(Z) * .75); m = lgb.LGBMClassifier(**PB).fit(Z[BF].iloc[:k], y.iloc[:k]); p = m.predict_proba(Z[BF].iloc[k:])[:, 1]; yy = y.iloc[k:].values
    o = np.argsort(-p); prec = np.cumsum(yy[o]) / np.arange(1, len(o) + 1); good = np.flatnonzero((prec >= .55) & (np.arange(1, len(o) + 1) >= 40))
    cut = float(p[o[good[-1]]]) if len(good) else 1.0
    return lgb.LGBMClassifier(**PB).fit(Z[BF], y), cut


def main(d):
    x = w.load(d, "BTCUSDT"); f = w.m15(x); X, y, fut = build(f); B = candidates(x, f, X); B["rg"] = outcome(x, B); B = B.dropna(subset=BF + ["rg", "need"]); B["hit"] = (B.rg >= B.need).astype(float)
    good = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False); purge = pd.Timedelta("4h15min"); out = {}
    TS = [pd.Timestamp(t, tz="UTC") for t in ("2023-07-03", "2025-03-28", "2026-12-22")]
    for nm, a, b in (("validation", TS[0], TS[1]), ("final", TS[1], TS[2])):
        tr = good & (X.index < a - purge); ev = y.index[good & (y.index >= a) & (y.index < b)]; base = float(y[ev].mean())
        m0 = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr]); c0 = np.quantile(m0.predict_proba(X.loc[tr, FEATS])[:, 1], .95); p0 = pd.Series(m0.predict_proba(X.loc[ev, FEATS])[:, 1], index=ev); old = declump(p0.index[p0 >= c0])
        Z = B[B.index < a - purge]; E = B[(B.index >= a) & (B.index < b)].copy(); m, cut = fit_cut(Z, Z.hit); E["p"] = m.predict_proba(E[BF])[:, 1]; A = E[E.p >= cut]; k = len(A)
        E["sch"] = E.how.map(y[tr].groupby(X.how[tr]).mean()); E["p0"] = m0.predict_proba(E[FEATS])[:, 1]
        ep = w.episodes(f, y[ev], fut); W = pd.Timedelta("8h"); q = (X.p4rank.reindex(ep) < .5).values; new = A["last"] + pd.Timedelta("16min")
        got = lambda s: np.array([((s >= t) & (s < t + W)).any() for t in ep]); g0, g1 = got(old), got(pd.DatetimeIndex(new)); rnd = np.random.default_rng(0)
        shift = np.mean([got(pd.DatetimeIndex(new) + pd.Timedelta(days=int(s))).mean() for s in rnd.integers(20, 200, 20)])
        r = dict(base=round(base, 3), bursts=len(E), burst_precision=round(E.hit.mean(), 3), cut=round(cut, 3), alerts=k, per_week=round(k / ((b - a).days / 7), 1), precision=round(A.hit.mean(), 3), day_t=day_t(A.hit, base),
                 by_schedule=round(E.nlargest(k, "sch").hit.mean(), 3), by_E173_score=round(E.nlargest(k, "p0").hit.mean(), 3), med_range_pct=round(A.rg.median() * 100, 2), normal_pct=round(float(fut[ev].median() * 100), 2),
                 caught_E173=round(g0.mean(), 3), caught_new=round(g1.mean(), 3), caught_new_by_luck=round(shift, 3), caught_both=round((g0 | g1).mean(), 3), quiet_E173=round(g0[q].mean(), 3), quiet_both=round((g0 | g1)[q].mean(), 3),
                 precision_when_E173_silent=round(A[~A.index.isin([t for t in A.index if ((old <= t) & (old > t - pd.Timedelta("4h"))).any()])].hit.mean(), 3))
        r["PASS"] = bool(k and r["precision"] >= 2 * base and r["precision"] >= r["by_schedule"] + .05 and r["precision"] > r["by_E173_score"] and (r["day_t"] or 0) >= 2 and r["caught_both"] >= r["caught_E173"] + .10)
        out[nm] = r; bt.log_attempt(PLAN, "E191", nm, r); print(nm, json.dumps(r, indent=0, default=float).replace("\n", " "))
    (w.ROOT / "results" / "E191_burst_grade.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
