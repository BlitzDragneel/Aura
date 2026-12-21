"""E173 clean re-test of E168 (plan edges/plans/E173_e168_clean.md). Usage: python -m edges.lead.e173_e168_clean <state_dir>"""
import json, sys
from pathlib import Path
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import build, frame
from edges.memory.bigmove import FEATS, P

PLAN = "3e1bc38669caacf7ac3cd1cce63d6c4c"


def contiguous(f):
    """past 16 bars and next 16 bars are all exactly 15 minutes apart"""
    step = pd.Series(f.index, index=f.index).diff().eq(pd.Timedelta("15min")).astype(int)
    past = step.rolling(15).sum().eq(15)                      # bars t-15..t contiguous
    nxt = step[::-1].rolling(16).sum()[::-1].shift(-1).eq(16)  # bars t+1..t+16 contiguous with t
    return past & nxt


def declump(idx):
    keep, last = [], None
    for t in idx:
        if last is None or t - last >= pd.Timedelta("4h"):
            keep.append(t); last = t
    return pd.DatetimeIndex(keep)


def day_t(hit, base):
    x = pd.Series(hit.astype(float).values - base, index=hit.index)
    d = x.groupby(x.index.floor("D")).mean()                  # one number per independent day
    return round(float(d.mean() / d.std(ddof=1) * np.sqrt(len(d))), 2) if len(d) > 2 and d.std() > 0 else None


def run(sym, state):
    f = frame(sym, state)
    X, y, fut = build(f)
    ok = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False)
    X, y = X[ok], y[ok]
    n = len(X); i1, i2 = int(n * .5), int(n * .75)
    t1, t2 = X.index[i1], X.index[i2]
    purge = pd.Timedelta("4h15min")
    sched_src = lambda tr: y[tr].groupby(X.how[tr]).mean()
    out = dict(market=sym, rows=n, split1=str(t1), split2=str(t2))
    for name, tr_end, a, b in (("validation", t1, t1, t2), ("final", t2, t2, X.index[-1] + pd.Timedelta("1s"))):
        tr = X.index < tr_end - purge
        m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr])
        cut = float(np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], .95))
        ev = (X.index >= a) & (X.index < b)
        p = pd.Series(m.predict_proba(X.loc[ev, FEATS])[:, 1], index=X.index[ev])
        al = declump(p.index[p >= cut])
        yy = y[ev]; base = float(yy.mean()); k = len(al)
        hit = y[al]
        # same-count baselines, also de-clumped, on this period
        sch = X.how[ev].map(sched_src(tr)).fillna(0)
        def same_count(score):
            order = score.sort_values(ascending=False).index
            chosen, last = [], []
            for t in order:
                if len(chosen) >= k:
                    break
                if all(abs(t - u) >= pd.Timedelta("4h") for u in last[-200:]):
                    chosen.append(t); last.append(t)
            return float(y[pd.DatetimeIndex(chosen)].mean()) if chosen else float("nan")
        vol_b, sch_b = same_count(X.p4rank[ev]), same_count(sch)
        r = dict(cut=round(cut, 3), alerts=k, alert_days=int(pd.Index(al.floor("D")).nunique()), base=round(base, 3),
                 precision=round(float(hit.mean()), 3) if k else None, vol_same_count=round(vol_b, 3), sched_same_count=round(sch_b, 3),
                 day_t=day_t(hit, base) if k else None,
                 med_range_pct_alert=round(float(fut[al].median() * 100), 3) if k else None, med_range_pct_all=round(float(fut[yy.index].median() * 100), 3))
        r["pass"] = bool(k and r["alert_days"] >= 30 and r["precision"] >= 2 * base and r["precision"] >= max(vol_b, sch_b) + 0.05 and (r["day_t"] or 0) >= 2)
        out[name] = r
        bt.log_attempt(PLAN, f"E173 {sym}", name, r)
    out["PASS"] = out["validation"]["pass"] and out["final"]["pass"]
    return out


if __name__ == "__main__":
    res = [run(s, sys.argv[1]) for s in ("BTCUSD", "XAUUSD", "XAGUSD")]
    Path(__file__).resolve().parents[1].joinpath("results", "E173_e168_clean.json").write_text(json.dumps(res, indent=1))
    for r in res:
        print(r["market"], "PASS" if r["PASS"] else "FAIL", json.dumps({k: r[k] for k in ("validation", "final")}))
