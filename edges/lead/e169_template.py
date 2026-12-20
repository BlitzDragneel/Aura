"""E169 trade template redesign (plan edges/plans/E169_trade_template.md).
Usage: python -m edges.lead.e169_template replay SYM <state_dir>  |  python -m edges.lead.e169_template eval"""
from __future__ import annotations

import json
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from edges.lead.e168_abs_bigmove import frame
from edges.lib import bt
from edges.siglab import lab

warnings.filterwarnings("ignore")
PLAN = "1562a82f29104acbaaebffbfe8b4416b"
OUT = Path("/tmp/claude-0/s/618260279914/scratchpad/e169")
COST = {"BTCUSD": 0.0007, "XAUUSD": 0.0002, "XAGUSD": 0.0004, "NAS100": 0.0001, "US30": 0.0001}
PER = {"BTCUSD": [("disc", "2022-07-01", "2025-01-01"), ("val", "2025-01-01", "2025-10-01"), ("final", "2025-10-01", "2026-12-21")],
       "XAUUSD": [("disc", "2026-01-01", "2026-07-01"), ("val", "2026-07-01", "2026-10-01"), ("final", "2026-10-01", "2026-12-21")]}
PER["XAGUSD"] = PER["XAUUSD"]
PER["NAS100"] = PER["US30"] = [("final", "2026-01-01", "2026-12-21")]
TEMPLATES = ["T0", "T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"]
agg = dict(o="first", h="max", l="min", c="last")


def replay(sym, state):
    F = frame(sym, state)
    H1 = F.resample("1h").agg(agg).dropna()
    h1_end = (H1.index + pd.Timedelta("1h")).values
    seen, rows = set(), []
    for i in range(300, len(F) - 1):
        f = F.iloc[i - 299:i + 1]
        end = f.index[-1] + pd.Timedelta("15min")
        k = np.searchsorted(h1_end, end.to_datetime64(), side="right")
        found, ctx = lab.detect(f, H1.iloc[max(0, k - 60):k])
        if not ctx:
            continue
        for setup, d, why in found:
            key = (setup, str(end.date()))
            if key in seen:
                continue
            seen.add(key)
            s = lab.make(sym, setup, d, why, ctx)
            rows.append(dict(time=end, i=i + 1, sym=sym, setup=setup, d=d, R=float(s["R"]), ref=float(s["ref_price"]),
                             tg=json.dumps([abs(t - s["ref_price"]) / s["R"] for t in s["targets"]]),
                             side="with" if s["state"]["with_trend"] else "against"))
        if i % 20000 == 0:
            print(sym, end, len(rows), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_parquet(OUT / f"{sym}_sig.parquet")
    F.to_parquet(OUT / f"{sym}_bars.parquet")
    print(sym, "done", len(rows))


def sim(o, h, l, c, d, R, tpl, tg):
    """P&L in price units (gross) of one trade entered at o[0], direction d, unit R. Bars 0..len-1 (max 96)."""
    e = o[0]
    fav = lambda x: d * (x - e)            # favourable excursion of a price
    n = len(o)
    if tpl == "T0" or tpl == "T8":
        lv = tg if tpl == "T0" else [1.0]
        part = 1 / len(lv) if tpl == "T0" else 0.5
        stop, done, pnl, best = -1.0, 0, 0.0, 0.0
        for j in range(n):
            lo, hi = (fav(l[j]), fav(h[j])) if d == 1 else (fav(h[j]), fav(l[j]))
            rest = 1 - part * done if tpl == "T0" else (1 - 0.5 * done)
            if lo / R <= stop:
                return pnl + rest * stop * R
            while done < len(lv) and hi / R >= lv[done]:
                pnl += part * lv[done] * R; done += 1
                stop = max(stop, 0.0)
            if tpl == "T0" and done == len(lv):
                return pnl
            if tpl == "T8" and done:
                best = max(best, hi / R); stop = max(stop, best - 1.5)
        rest = 1 - part * done if tpl == "T0" else (1 - 0.5 * done)
        return pnl + rest * fav(c[-1])
    sl, tp, trail, be, tmax = {"T1": (1, 2, None, None, 96), "T2": (1, 3, None, None, 96), "T3": (1.5, 1.5, None, None, 96),
                               "T4": (2, None, 2, None, 96), "T5": (1, None, 1, 1, 96), "T6": (2, None, None, None, 16),
                               "T7": (3, None, None, None, 96)}[tpl]
    stop, best, armed = -sl, 0.0, be is None
    for j in range(min(n, tmax)):
        lo, hi = (fav(l[j]), fav(h[j])) if d == 1 else (fav(h[j]), fav(l[j]))
        if lo / R <= stop:
            return stop * R
        if tp is not None and hi / R >= tp:
            return tp * R
        best = max(best, hi / R)
        if be is not None and best >= be:
            armed = True; stop = max(stop, 0.0)
        if trail is not None and armed:
            stop = max(stop, best - trail)
    return fav(c[min(n, tmax) - 1])


def evaluate():
    rng = np.random.default_rng(7)
    res = []
    for sym in COST:
        p = OUT / f"{sym}_sig.parquet"
        if not p.exists():
            continue
        S, F = pd.read_parquet(p), pd.read_parquet(OUT / f"{sym}_bars.parquet")
        O, Hh, L, C = F.o.values, F.h.values, F.l.values, F.c.values
        S["rd"] = rng.choice([-1, 1], len(S))
        for _, s in S.iterrows():
            a, b = int(s.i), min(int(s.i) + 96, len(F))
            if b - a < 96:
                continue
            tg = json.loads(s.tg)
            cost = 2 * COST[sym] * O[a] / s.R
            row = dict(time=s.time, sym=sym, setup=s.setup, side=s.side)
            for t in TEMPLATES:
                row[t] = sim(O[a:b], Hh[a:b], L[a:b], C[a:b], s.d, s.R, t, tg) / s.R - cost
                row[t + "_rnd"] = sim(O[a:b], Hh[a:b], L[a:b], C[a:b], s.rd, s.R, t, tg) / s.R - cost
            per = "pre"
            for name, x, y in PER[sym]:
                if pd.Timestamp(x, tz="UTC") <= s.time < pd.Timestamp(y, tz="UTC"):
                    per = name
            row["per"] = per
            res.append(row)
    T = pd.DataFrame(res)
    T.to_parquet(OUT / "trades.parquet")
    return T


def stat(x, t):
    x = pd.Series(np.asarray(x, float)); t = pd.Series(pd.to_datetime(t).values)
    if len(x) < 5:
        return dict(n=len(x), avg=None, t=None)
    return dict(n=len(x), avg=round(float(x.mean()), 3), t=round(bt.tstat_weekly(pd.DataFrame(dict(time=pd.to_datetime(t, utc=True), net=x.values))), 2))


def report(T):
    core3 = T[T.sym.isin(["BTCUSD", "XAUUSD", "XAGUSD"])]
    out = dict(pooled={}, by_setup={}, indices={})
    for per in ("disc", "val", "final"):
        g = core3[core3.per == per]
        out["pooled"][per] = {t: dict(stat(g[t], g.time), rnd=stat(g[t + "_rnd"], g.time)["avg"]) for t in TEMPLATES}
    for st, g0 in core3.groupby("setup"):
        d = g0[g0.per == "disc"]
        best = max(TEMPLATES, key=lambda t: (stat(d[t], d.time)["t"] or -99))
        r = dict(best_on_discovery=best, disc=stat(d[best], d.time))
        for per in ("val", "final"):
            g = g0[g0.per == per]
            r[per] = dict(stat(g[best], g.time), rnd=stat(g[best + "_rnd"], g.time)["avg"], current_T0=stat(g["T0"], g.time)["avg"])
            bt.log_attempt(PLAN, f"E169 {st} {best}", per, r[per])
        f, v = r["final"], r["val"]
        r["PASS"] = bool(f["avg"] is not None and f["avg"] > 0 and (f["t"] or 0) >= 2 and (v["avg"] or 0) > 0 and f["avg"] > (f["rnd"] or 0))
        out["by_setup"][st] = r
    ix = T[T.sym.isin(["NAS100", "US30"])]
    out["indices"] = {t: stat(ix[t], ix.time) for t in TEMPLATES}
    return out


if __name__ == "__main__":
    if sys.argv[1] == "replay":
        replay(sys.argv[2], sys.argv[3])
    else:
        T = evaluate(); R = report(T)
        Path(__file__).resolve().parents[1].joinpath("results", "E169_trade_template.json").write_text(json.dumps(R, indent=1, default=str))
        print(json.dumps(R, indent=1, default=str))
