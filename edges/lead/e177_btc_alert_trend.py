"""E177 direction at BTC E173 alert moments (plan edges/plans/E177_btc_alert_trend.md).
Usage: python -m edges.lead.e177_btc_alert_trend <state_dir>"""
import json, sys
from pathlib import Path
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import build, frame
from edges.lead.e173_e168_clean import contiguous, declump
from edges.memory.bigmove import FEATS, P

PLAN = "23fd9a6874600ce513b008617d56527b"


def st(r):
    d = r.groupby(r.index.floor("D")).mean()
    return dict(n=len(r), days=len(d), mean_bp=round(float(r.mean()), 1), win=round(float((r > 0).mean()), 3),
                day_t=round(float(d.mean() / d.std(ddof=1) * np.sqrt(len(d))), 2) if len(d) > 2 else None)


def run(state):
    f = frame("BTCUSD", state)
    X, y, _ = build(f)
    ok = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False)
    X, y = X[ok], y[ok]
    n = len(X); t1, t2 = X.index[int(n * .5)], X.index[int(n * .75)]
    purge = pd.Timedelta("4h15min")
    fwd = (f.c.shift(-16) / f.c - 1) * 1e4
    cost = 10.0 / f.c * 1e4
    sig = dict(D1=np.sign(f.c - f.c.shift(4)), D4=np.sign(f.c - f.c.shift(16)))
    out = dict(market="BTCUSD", split1=str(t1), split2=str(t2))
    for name, tr_end, a, b in (("validation", t1, t1, t2), ("final", t2, t2, X.index[-1] + pd.Timedelta("1s"))):
        tr = X.index < tr_end - purge
        m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr])
        cut = float(np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], .95))
        ev = (X.index >= a) & (X.index < b)
        p = pd.Series(m.predict_proba(X.loc[ev, FEATS])[:, 1], index=X.index[ev])
        al = declump(p.index[p >= cut])
        res = dict(alerts=len(al), always_long=st(fwd[al] - cost[al]))
        for k, s in sig.items():
            s_ = s[al].replace(0, np.nan).dropna()
            res[k] = st(s_ * fwd[s_.index] - cost[s_.index])
            res[k + "_fade"] = st(-s_ * fwd[s_.index] - cost[s_.index])
            res[k + "_gross_hit"] = round(float((s_ * fwd[s_.index] > 0).mean()), 3)
        out[name] = res
        bt.log_attempt(PLAN, "E177 BTC", name, res)
    ch = max(("D1", "D4"), key=lambda k: out["validation"][k]["mean_bp"])
    fr = out["final"][ch]
    out["chosen"] = ch
    out["PASS"] = bool(fr["days"] >= 30 and fr["mean_bp"] > 0 and (fr["day_t"] or 0) >= 2
                       and fr["mean_bp"] > out["final"][ch + "_fade"]["mean_bp"])
    return out


if __name__ == "__main__":
    r = run(sys.argv[1])
    Path(__file__).resolve().parents[1].joinpath("results", "E177_btc_alert_trend.json").write_text(json.dumps(r, indent=1))
    print(json.dumps(r, indent=1))
