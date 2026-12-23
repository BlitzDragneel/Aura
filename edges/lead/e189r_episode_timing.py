"""E189-R: timing of the E173 BTC alert against each big-move episode (plan edges/plans/E189R_episode_timing.md).
Usage: python -m edges.lead.e189r_episode_timing <state_dir with memory/BTCUSD_bars.csv>"""
import json, sys
from pathlib import Path
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import build, frame, W
from edges.lead.e173_e168_clean import contiguous, declump
from edges.lead.e189_whale_flow import episodes
from edges.memory.bigmove import FEATS, P

ROOT = Path(__file__).resolve().parents[1]
PLAN = "c699875cad3b74a32e9a62075c5d9c51"
BAR = pd.Timedelta("15min")


def anatomy(f, t, need):
    """onset bar, completion bar and size of the move in the 16 bars after bar t (positions in f)"""
    i = f.index.get_loc(t) + 1; h, l = f.h.values[i:i + 16], f.l.values[i:i + 16]
    hi, lo = np.maximum.accumulate(h), np.minimum.accumulate(l)
    k = np.flatnonzero(hi - lo >= need * (1 - 1e-12))
    if len(h) < 16 or not len(k):
        return None
    k = int(k[0]); a, b = int(np.argmax(h[:k + 1])), int(np.argmin(l[:k + 1]))
    # both extremes in one bar: order inside the bar is unknown, take the bar's direction
    up = b < a or (a == b and f.c.values[i + a] >= f.o.values[i + a])
    start = lo[k] if up else hi[k]; far = h[(b if up else a):].max() if up else l[a:].min()
    return dict(onset=i + (b if up else a), done=i + k, end=i + 16, up=bool(up), start=float(start), total=float(abs(far - start)))


def judge(f, m, alert):
    """alert = bar time of the alert; entry at the open of the next bar"""
    e = f.index.get_loc(alert) + 1
    kind = "before" if e <= m["onset"] else "during" if e <= m["done"] else "after"
    left = 0.0
    if e < m["end"]:
        px = f.o.values[e]
        left = max(0.0, (f.h.values[e:m["end"]].max() - px) if m["up"] else (px - f.l.values[e:m["end"]].min())) / m["total"]
    return kind, left, 15 * (e - m["onset"])


def score(f, eps, alerts):
    """eps = list of (t, anatomy); alerts = sorted bar times"""
    a = pd.DatetimeIndex(alerts).as_unit("ns").asi8; out = []
    for t, m in eps:
        j = np.searchsorted(a, t.value)
        out.append(judge(f, m, pd.Timestamp(a[j], tz="UTC")) if j < len(a) and a[j] < t.value + 8 * 3600 * 10 ** 9 else (None, np.nan, np.nan))
    return pd.DataFrame(out, columns=["kind", "left", "lag"])


def shares(r):
    n = len(r); s = {k: round(float((r.kind == k).mean()), 3) for k in ("before", "during", "after")}
    g = r[r.kind.isin(["before", "during"])]
    return dict(episodes=n, present=round(float(r.kind.notna().mean()), 3), **s, warned=round(float(len(g) / n), 3),
                med_lag_min=float(r.lag.median()), med_left_all=round(float(r.left.median()), 3), med_left_warned=round(float(g.left.median()), 3) if len(g) else None)


def main(state):
    f = frame("BTCUSD", state); X, y, fut = build(f)
    past4 = (f.h.rolling(16).max() - f.l.rolling(16).min()) / f.c; q80 = past4.rolling(W, min_periods=W // 2).quantile(.8)
    ok = X[FEATS].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False); X, y = X[ok], y[ok]
    n = len(X); t1, t2 = X.index[int(n * .5)], X.index[int(n * .75)]; purge = pd.Timedelta("4h15min"); res = {}
    for name, a, b in (("validation", t1, t2), ("final", t2, X.index[-1] + pd.Timedelta("1s"))):
        tr = X.index < a - purge; ev = (X.index >= a) & (X.index < b)
        m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr]); cut = float(np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], .95))
        p = pd.Series(m.predict_proba(X.loc[ev, FEATS])[:, 1], index=X.index[ev]); al = declump(p.index[p >= cut]); raw = len(al)
        last = b - purge; al = al[al <= last]; ep = episodes(f, y[ev], fut); ep = ep[ep <= last]
        eps = [(t, anatomy(f, t, float(q80[t] * f.c[t]))) for t in ep]; bad = sum(z is None for _, z in eps); eps = [z for z in eps if z[1]]
        r = score(f, eps, al); o = dict(alerts_raw=raw, alerts=len(al), precision=round(float(y[al].mean()), 3), no_anatomy=bad, **shares(r))
        rng = np.random.default_rng(189); wk = pd.Timedelta("7D"); span = b - a; nw = int(span / wk); idx = f.index; C = []
        for _ in range(500):
            s = al + wk * int(rng.integers(1, nw)); s = s.where(s < a + wk * nw, s - wk * nw); s = s.sort_values(); s = s[s.isin(idx)]
            C.append(shares(score(f, eps, s)))
        c = pd.DataFrame(C); o["chance"] = {k: [round(float(c[k].mean()), 3), round(float(c[k].quantile(.95)), 3)] for k in ("present", "before", "during", "after", "warned")}
        o["warned_beats_chance"] = bool(o["warned"] > o["chance"]["warned"][1]); res[name] = o; bt.log_attempt(PLAN, "E189-R E173 alert timing", name, o)
        print(name, json.dumps(o)); r.assign(t=[t for t, _ in eps]).to_csv(f"/tmp/e189r_{name}.csv", index=False)
    return res


if __name__ == "__main__":
    out = main(sys.argv[1])
    (ROOT / "results" / "E189R_episode_timing.json").write_text(json.dumps(out, indent=1))
