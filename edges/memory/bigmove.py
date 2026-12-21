"""Big move in PIPS alert (E168, confirmed for Bitcoin only by the clean re-test E173; gold and silver failed it).
Each run, per eligible market: retrain the E168 model on all memory, and when the last closed 15m candle scores in the
top 5% (the same cut as the test) send ONE alert per market per 4 hours: "big move likely in the next 4h, direction
unknown". Every alert is scored 4 hours later (did the 4h range reach the top 20% of the last 20 days?) and the result
is posted, so the channel sees the record. Files: <state>/memory/bigmove_alerts.csv, BIGMOVE.json."""
from __future__ import annotations

import json
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd

from edges.auditor.core import INSTR as INSTRUMENTS
from edges.lead.e168_abs_bigmove import build
from edges.memory.features import RICH

ELIGIBLE = {"BTCUSD": dict(name="Bitcoin", tested="71-72% vs 21% normally (clean re-test E173: 122 separate days, test period Oct 2025 - Dec 2026)")}
# Gold was live 20-21 Dec (E168) and was removed after the clean re-test E173 (Astra's review, issue #3): its alerts did
# barely better than the time-of-day schedule alone (64% vs 61%). No gold alert had been sent.
FEATS = RICH + ["atr_pct", "past4_rel", "past24_rel", "hour", "wd"]
P = dict(n_estimators=200, num_leaves=15, learning_rate=0.05, verbose=-1)


def pips(sym, x):
    return x / INSTRUMENTS[sym]["pip"]


def check(sym, f, root: Path, send, now=None):
    """f: all 15m candles in memory (closed). Returns list of messages sent."""
    if sym not in ELIGIBLE:
        return []
    now = now or pd.Timestamp.now(tz="UTC")
    af = root / "bigmove_alerts.csv"
    A = pd.read_csv(af, parse_dates=["bar"]) if af.exists() else pd.DataFrame(columns=["market", "bar", "price", "p", "cut", "need_pips", "normal_pips", "range_pips", "came"])
    if len(A) and A.bar.dt.tz is None:
        A["bar"] = A.bar.dt.tz_localize("UTC")
    X, y, fut = build(f)
    hi = (f.h[::-1].rolling(16).max()[::-1].shift(-1)); lo = (f.l[::-1].rolling(16).min()[::-1].shift(-1))
    msgs = []
    name = ELIGIBLE[sym]["name"]
    # score earlier alerts once their 4 hours are over
    for i in A.index[(A.market == sym) & A.came.isna()]:
        t = A.at[i, "bar"]
        if t in f.index and f.index.get_loc(t) + 16 < len(f):
            rng = float(hi[t] - lo[t])
            A.at[i, "range_pips"] = round(pips(sym, rng), 1)
            A.at[i, "came"] = float(pips(sym, rng) >= A.at[i, "need_pips"])
            done = A[(A.market == sym) & A.came.notna()]
            msgs.append(f"{'✅' if A.at[i, 'came'] else '❌'} {name} big-move alert ({t:%d %b %H:%M} UTC) closed: the next 4h moved "
                        f"{A.at[i, 'range_pips']:.0f} pips high-to-low (needed {A.at[i, 'need_pips']:.0f}, a normal 4h is ~{A.at[i, 'normal_pips']:.0f}). "
                        f"Live record: {int(done.came.sum())}/{len(done)} came.")
    # new alert on the last closed candle
    ok = X[FEATS].notna().all(axis=1)
    last = X.index[ok][-1]
    fresh = now - last <= pd.Timedelta("35min")
    recent = A[(A.market == sym)]
    quiet = not len(recent) or last - recent.bar.max() >= pd.Timedelta("4h")
    if fresh and quiet and not (len(recent) and last in set(recent.bar)):
        tr = ok & y.notna()
        m = lgb.LGBMClassifier(**P).fit(X.loc[tr, FEATS], y[tr])
        cut = float(np.quantile(m.predict_proba(X.loc[tr, FEATS])[:, 1], 0.95))
        p = float(m.predict_proba(X.loc[[last], FEATS])[:, 1][0])
        if p >= cut:
            past4 = (f.h.rolling(16).max() - f.l.rolling(16).min())
            px = float(f.c[last])
            need = pips(sym, float(past4.iloc[-1920:].quantile(0.8)))
            normal = pips(sym, float(past4.iloc[-1920:].median()))
            A.loc[len(A)] = dict(market=sym, bar=last, price=px, p=round(p, 3), cut=round(cut, 3), need_pips=round(need, 1),
                                 normal_pips=round(normal, 1), range_pips=np.nan, came=np.nan)
            done = A[(A.market == sym) & A.came.notna()]
            rec = f"Live record so far: {int(done.came.sum())}/{len(done)} came." if len(done) else "Live record: this is the first live alert."
            msgs.append(f"⚠️ {name} BIG MOVE CALL (next 4 hours, direction unknown)\nPrice ~{px:,.2f}. A normal 4h moves ~{normal:.0f} pips high-to-low; "
                        f"this call says {need:.0f}+ (the top 20% of the last 20 days).\nThis is NOT an entry: the side is unknown, and trading the first break after "
                        f"these alerts lost money in testing (E174). Use it to protect trades: no tight stops, no fading, size down.\n"
                        f"Tested before going live: came true {ELIGIBLE[sym]['tested']}. {rec}")
    A.to_csv(af, index=False)
    done = A[A.came.notna()]
    rec = {s: dict(alerts=int((A.market == s).sum()), scored=int((done.market == s).sum()), came=int(done[done.market == s].came.sum())) for s in ELIGIBLE}
    (root / "BIGMOVE.json").write_text(json.dumps(rec, indent=1))
    for m_ in msgs:
        send(m_)
    return msgs
