"""E174 trading the break at BTC big-move alert moments (plan edges/plans/E174_btc_alert_break.md).
Usage: python -m edges.lead.e174_btc_alert_break <state_dir>"""
import json, sys
from pathlib import Path
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import build, frame
from edges.lead.e173_e168_clean import contiguous, declump
from edges.memory.bigmove import FEATS, P

PLAN = "5fc1193337af7bd074c75622d65fe70a"
SPREAD = 10.0


def alerts(f, X, y):
    ok = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False)
    X, y = X[ok], y[ok]
    n = len(X); t1, t2 = X.index[int(n * .5)], X.index[int(n * .75)]
    out = {}
    for name, tr_end, a, b in (("val", t1, t1, t2), ("final", t2, t2, X.index[-1] + pd.Timedelta("1s"))):
        tr = X.index < tr_end - pd.Timedelta("4h15min")
        m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr])
        cut = np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], .95)
        ev = (X.index >= a) & (X.index < b)
        p = pd.Series(m.predict_proba(X.loc[ev, FEATS])[:, 1], index=X.index[ev])
        out[name] = declump(p.index[p >= cut])
    return out


def trade(f, t, variant, rng):
    i = f.index.get_loc(t)
    rh, rl = f.h.iloc[i - 3:i + 1].max(), f.l.iloc[i - 3:i + 1].min()
    rg = rh - rl
    W = f.iloc[i + 1:i + 17]
    if len(W) < 16 or rg <= 0:
        return None
    end_px = W.c.iloc[-1]
    def run(k0, d, entry, stop, tgt):
        for k in range(k0, len(W)):
            hi, lo = W.h.iloc[k], W.l.iloc[k]
            if (d == 1 and lo <= stop) or (d == -1 and hi >= stop):
                return d * (stop - entry)
            if (d == 1 and hi >= tgt) or (d == -1 and lo <= tgt):
                return d * (tgt - entry)
        return d * (end_px - entry)
    if variant == "B1":
        for k in range(len(W)):
            up, dn = W.h.iloc[k] >= rh, W.l.iloc[k] <= rl
            if up and dn:
                return dict(pnl=-rg, d=0, entry=rh)
            if up:
                lo = W.l.iloc[k]
                return dict(pnl=-rg if lo <= rl else run(k + 1, 1, rh, rl, rh + 2 * rg), d=1, entry=rh)
            if dn:
                hi = W.h.iloc[k]
                return dict(pnl=-rg if hi >= rh else run(k + 1, -1, rl, rh, rl - 2 * rg), d=-1, entry=rl)
        return None
    for k in range(len(W) - 1):
        c = W.c.iloc[k]
        if c > rh or c < rl:
            br = 1 if c > rh else -1
            entry = W.o.iloc[k + 1]
            if variant == "B2" or variant == "RND":
                d = br if variant == "B2" else int(rng.choice([-1, 1]))
                stop = rl if d == 1 else rh
                if (d == 1 and entry <= stop) or (d == -1 and entry >= stop):
                    return None
                return dict(pnl=run(k + 1, d, entry, stop, entry + d * 2 * rg), d=d, entry=entry)
            if variant == "B3":
                d = -br
                stop = W.h.iloc[k] if br == 1 else W.l.iloc[k]
                tgt = rl if br == 1 else rh
                if (d == 1 and entry <= stop) or (d == -1 and entry >= stop) or (d == 1 and entry >= tgt) or (d == -1 and entry <= tgt):
                    return None
                return dict(pnl=run(k + 1, d, entry, stop, tgt), d=d, entry=entry)
    return None


def dstat(x, t):
    s = pd.Series(np.asarray(x, float), index=pd.DatetimeIndex(t))
    if len(s) < 5:
        return dict(n=len(s), avg_bp=None, t=None)
    d = s.groupby(s.index.floor("D")).sum(); mu = s.mean()
    g = (s - mu).groupby(s.index.floor("D")).sum(); var = (g ** 2).sum() / len(s) ** 2
    return dict(n=len(s), avg_bp=round(float(mu) * 1e4, 1), t=round(float(mu / np.sqrt(var)), 2), win=round(float((s > 0).mean()), 3))


def main(state):
    f = frame("BTCUSD", state)
    X, y, _ = build(f)
    A = alerts(f, X, y)
    rng = np.random.default_rng(5)
    res = {}
    for per, al in A.items():
        res[per] = {}
        for v in ("B1", "B2", "B3", "RND"):
            rows = [(t, trade(f, t, v, rng)) for t in al]
            rows = [(t, r) for t, r in rows if r]
            ts = [t for t, _ in rows]
            px = np.array([r["entry"] for _, r in rows])
            g = np.array([r["pnl"] for _, r in rows]) / px
            res[per][v] = dict(alerts=len(al), trades=len(rows), gross=dstat(g, ts), net_spread=dstat(g - SPREAD / px, ts), net_014=dstat(g - 0.0014, ts))
            bt.log_attempt(PLAN, f"E174 {v}", per, res[per][v]["net_spread"])
    best = max(("B1", "B2", "B3"), key=lambda v: res["val"][v]["net_spread"]["avg_bp"] or -1e9)
    f_ = res["final"][best]["net_spread"]
    res["chosen_on_validation"] = best
    res["PASS"] = bool((f_["avg_bp"] or -1) > 0 and (f_["t"] or 0) >= 2 and f_["avg_bp"] > (res["final"]["RND"]["net_spread"]["avg_bp"] or 0)
                       and (res["val"][best]["net_spread"]["avg_bp"] or -1) > 0)
    Path(__file__).resolve().parents[1].joinpath("results", "E174_btc_alert_break.json").write_text(json.dumps(res, indent=1, default=str))
    for per in ("val", "final"):
        for v in ("B1", "B2", "B3", "RND"):
            r = res[per][v]
            print(per, v, "trades", r["trades"], "gross", r["gross"], "| net@$10", r["net_spread"]["avg_bp"], "t", r["net_spread"]["t"], "| net@0.14%", r["net_014"]["avg_bp"])
    print("chosen", best, "PASS", res["PASS"])


if __name__ == "__main__":
    main(sys.argv[1])
