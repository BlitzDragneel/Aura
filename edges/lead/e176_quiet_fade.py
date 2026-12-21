"""E176 range fade only when the E168 size model expects a quiet 4h (plan edges/plans/E176_quiet_fade.md).
Usage: python -m edges.lead.e176_quiet_fade <state_dir>"""
import json, sys
from pathlib import Path
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import build, frame
from edges.lead.e173_e168_clean import contiguous
from edges.memory.bigmove import FEATS, P

PLAN = "543afd61522e0a2f7b2f4ee243afc441"
SPREAD = dict(BTCUSD=10.0, XAUUSD=0.20, XAGUSD=0.03)


def trade(f, i, side, atr, spread):
    """side +1 long / -1 short; enter at close i; returns net R"""
    e = f.c.iat[i]; st = e - side * atr; tg = e + side * atr
    for j in range(i + 1, min(i + 17, len(f))):
        h, l = f.h.iat[j], f.l.iat[j]
        hit_s = l <= st if side > 0 else h >= st
        hit_t = h >= tg if side > 0 else l <= tg
        if hit_s:
            return -1 - spread / atr, j
        if hit_t:
            return 1 - spread / atr, j
    j = min(i + 16, len(f) - 1)
    return side * (f.c.iat[j] - e) / atr - spread / atr, j


def run_set(f, idx, sides, atr, spread):
    pos = {t: k for k, t in enumerate(f.index)}
    out, busy = [], -1
    for t, s in zip(idx, sides):
        i = pos[t]
        if i <= busy:
            continue
        r, j = trade(f, i, s, atr.iat[i], spread); busy = j
        out.append((t, r))
    return pd.Series([r for _, r in out], index=pd.DatetimeIndex([t for t, _ in out]), dtype=float)


def stats(r):
    if len(r) < 2:
        return dict(n=len(r))
    d = r.groupby(r.index.floor("D")).mean()
    t = float(d.mean() / d.std(ddof=1) * np.sqrt(len(d))) if d.std() > 0 else None
    return dict(n=len(r), days=len(d), mean_R=round(float(r.mean()), 3), win=round(float((r > 0).mean()), 3),
                day_t=round(t, 2) if t is not None else None)


def run(sym, state):
    f = frame(sym, state)
    X, y, fut = build(f)
    ok = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False)
    X, y = X[ok], y[ok]
    tr_ = pd.concat([f.h - f.l, (f.h - f.c.shift()).abs(), (f.l - f.c.shift()).abs()], axis=1).max(axis=1)
    atr = tr_.rolling(14).mean()
    hi, lo = f.h.shift(1).rolling(16).max(), f.l.shift(1).rolling(16).min()
    brk = pd.Series(0, index=f.index); brk[f.c > hi] = 1; brk[f.c < lo] = -1
    n = len(X); t1, t2 = X.index[int(n * .5)], X.index[int(n * .75)]
    purge = pd.Timedelta("4h15min")
    out = dict(market=sym, rows=n, start=str(X.index[0]), split1=str(t1), split2=str(t2), end=str(X.index[-1]))
    for name, tr_end, a, b in (("validation", t1, t1, t2), ("final", t2, t2, X.index[-1] + pd.Timedelta("1s"))):
        trm = X.index < tr_end - purge
        m = lgb.LGBMClassifier(**P).fit(X.loc[trm, FEATS], y[trm])
        cut = float(np.quantile(m.predict_proba(X.loc[trm, FEATS])[:, 1], .20))
        ev = X.index[(X.index >= a) & (X.index < b)]
        p = pd.Series(m.predict_proba(X.loc[ev, FEATS])[:, 1], index=ev)
        b_ = brk.reindex(ev)
        allb = ev[b_.ne(0).values]
        quiet = ev[(b_.ne(0) & (p <= cut)).values]
        sp = SPREAD[sym]
        r_q = run_set(f, quiet, -b_[quiet].values, atr, sp)
        r_all = run_set(f, allb, -b_[allb].values, atr, sp)
        r_fol = run_set(f, quiet, b_[quiet].values, atr, sp)
        res = dict(cut=round(cut, 3), quiet_fade=stats(r_q), all_fade=stats(r_all), quiet_follow=stats(r_fol),
                   cost_R_median=round(float((sp / atr.reindex(quiet)).median()), 3) if len(quiet) else None)
        q = res["quiet_fade"]
        res["pass"] = bool(q.get("n", 0) >= 30 and (q.get("mean_R") or 0) > 0 and (q.get("day_t") or 0) >= 2
                           and q.get("mean_R", -9) > res["all_fade"].get("mean_R", 9))
        out[name] = res
        bt.log_attempt(PLAN, f"E176 {sym}", name, dict(quiet=q, all=res["all_fade"], follow=res["quiet_follow"]))
    out["PASS"] = out["validation"]["pass"] and out["final"]["pass"]
    return out


if __name__ == "__main__":
    res = [run(s, sys.argv[1]) for s in ("BTCUSD", "XAUUSD", "XAGUSD")]
    Path(__file__).resolve().parents[1].joinpath("results", "E176_quiet_fade.json").write_text(json.dumps(res, indent=1))
    for r in res:
        print(r["market"], r["start"][:10], "PASS" if r["PASS"] else "FAIL")
        for k in ("validation", "final"):
            print("  ", k, json.dumps(r[k]))
