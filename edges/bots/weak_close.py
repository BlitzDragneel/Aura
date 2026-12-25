"""Weak close on US500 and US30, on paper, in a book of its own (books/weak_close.json). It never touches the paper bot's own book.

Rule, frozen 23 Dec 2026 (published idea, Pagonidis 2013): at the New York close, if the price finished in the lowest fifth of that day's range, buy.
Sell at the first later close above the previous day's high, or after 10 trading days. Only buys. No stop, no size, no real money.
Tested after costs, 2020 to 2026: US500 209 trades +0.48% (t 3.8), US30 218 trades +0.32% (t 2.6). Prices are the funds SPY and DIA, as in the test.
Judged ONCE, at 40 finished US500 trades: average above zero, t of at least 2 (by week), and better than random days. Stops at a 20% fall.

The close itself can only be bought a little before it, so each trade also keeps the price that could be had when this ran, minutes after the close
(`reach_entry`, `reach_exit`, `reach_result`). A buy first seen more than 60 minutes after the close is written down as missed and not counted.
That price must be traded once the close was final, so after the rule could be known. With none within the hour the next session's open is taken (`reach_entry_from` says
which), the report explicitly counts unresolved or older unpriced trades, rather than hiding them. `worst_fall_open` also counts the open trade at every close; the stop at 20% stays on finished trades, as frozen.

  python -m edges.bots.weak_close <state_dir>
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import httpx
import numpy as np
import pandas as pd

from edges.alerts import plans

MARKETS = {"US500": ("SPY", "^GSPC"), "US30": ("DIA", "^DJI")}
IBS, MAX_DAYS, SPREAD, NIGHT = .2, 10, 1.4e-4, .065 / 365
START, JUDGE_AT, DROP = "2026-12-24", 40, -.20
SETTLE, REACH = 10, 60                                        # minutes after the close: wait for the final print; last minute a buy could be had
RULE, TITLE = "weak_close", "Weak close"


def get(sym):
    """daily bars by New York date, the end of today's regular session, and the newest traded price (after hours included) with its time"""
    u, h = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}", {"User-Agent": "Mozilla/5.0"}
    j = httpx.get(u, params=dict(range="3mo", interval="1d"), headers=h, timeout=20).json()["chart"]["result"][0]
    q = j["indicators"]["quote"][0]
    d = pd.DataFrame(dict(o=q["open"], h=q["high"], l=q["low"], c=q["close"]), index=pd.to_datetime(j["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d")).dropna(subset=["h", "l", "c"])
    end = pd.Timestamp(j["meta"]["currentTradingPeriod"]["regular"]["end"], unit="s", tz="UTC")
    m = httpx.get(u, params=dict(range="1d", interval="1m", includePrePost="true"), headers=h, timeout=20).json()["chart"]["result"][0]
    c = pd.Series(m["indicators"]["quote"][0]["close"], index=pd.to_datetime(m["timestamp"], unit="s", utc=True)).dropna()
    return d[~d.index.duplicated(keep="last")], end, (float(c.iloc[-1]), c.index[-1]) if len(c) else None


def ended(d, end, now):
    """only days whose close is final"""
    return d[[k < f"{end.tz_convert('America/New_York'):%Y-%m-%d}" or now >= end + pd.Timedelta(minutes=SETTLE) for k in d.index]]


def net(a, b, d0, d1):
    return b / a - 1 - SPREAD - NIGHT * (pd.Timestamp(d1) - pd.Timestamp(d0)).days


def closed_at(day, end):
    return end if day == f"{end.tz_convert('America/New_York'):%Y-%m-%d}" else pd.Timestamp(f"{day} 16:00", tz="America/New_York").tz_convert("UTC")


def had(reach, close_at, now):
    """the newest price if it was traded once the close was final and the hour isn't over, else None"""
    ok = reach and now <= close_at + pd.Timedelta(minutes=REACH) and reach[1] >= close_at + pd.Timedelta(minutes=SETTLE)
    return reach[0] if ok else None


def next_open(d, day, now):
    """(price, day) of the first session after `day`, once it has begun"""
    x = d[d.index > day] if "o" in d else d[:0]
    if not len(x) or not np.isfinite(x.o.iloc[0]) or now < pd.Timestamp(f"{x.index[0]} 09:31", tz="America/New_York"):
        return None
    return float(x.o.iloc[0]), x.index[0]


def waiting(s):
    """Every tracked trade with a reachable leg still unresolved; legacy closed trades remain untouched."""
    out = [(s["open"], "entry", s["open"]["day"])] if s.get("open") and s["open"].get("reach_entry") is None and "reach_entry_from" in s["open"] else []
    for t in s["closed"]:
        if "reach_exit_from" in t:
            out += [(t, k, t[f]) for k, f in (("entry", "day"), ("exit", "exit_day")) if t.get(f"reach_{k}") is None]
    return out


def fill(s, d, end, reach, now):
    """Fill all tracked pending legs; never replace an existing price or rewrite legacy/theoretical results."""
    for t, k, day in waiting(s):
        px, on = had(reach, closed_at(day, end), now), day
        src = "after the close"
        # If the reference day is no longer in the returned history we cannot know
        # whether the first available open was really the next session.
        nxt = next_open(d, day, now) if day in d.index else None
        if px is None and nxt:
            (px, on), src = nxt, "next open"
        if px is not None:
            t.update({f"reach_{k}": px, f"reach_{k}_from": src, f"reach_{k}_day": on})
            t.pop(f"reach_{k}_missing", None)
        elif len(d) and day < d.index[0]:
            t[f"reach_{k}_missing"] = "reference day outside retrieved history"
    for t in s["closed"]:
        if "reach_exit_from" in t and t.get("reach_result") is None and t.get("reach_entry") is not None and t.get("reach_exit") is not None:
            t["reach_result"] = round(100 * net(t["reach_entry"], t["reach_exit"], t.get("reach_entry_day", t["day"]), t["reach_exit_day"]), 3)


def reach_coverage(closed):
    priced = sum(t.get("reach_result") is not None for t in closed)
    pending = sum(t.get("reach_result") is None and "reach_exit_from" in t for t in closed)
    outside_history = sum(t.get("reach_result") is None and any(t.get(f"reach_{k}_missing") for k in ("entry", "exit")) for t in closed)
    return dict(total=len(closed), priced=priced, pending=pending, legacy=len(closed) - priced - pending, outside_history=outside_history)


def check_stop(s):
    """Latch the frozen closed-trade drawdown limit, including an exact 20% fall."""
    if s.get("stopped"):
        return
    r = np.array([x["result"] / 100 for x in s["closed"]])
    if len(r):
        w = np.cumprod(np.r_[1., 1 + r])
        if np.any(w[1:] <= (1 + DROP) * np.maximum.accumulate(w)[1:]):
            s["stopped"] = True


def step(s, m, d, end, reach, now, level=None):
    """go through every finished day not seen yet, one decision a day"""
    check_stop(s)
    first = s.get("last") or max((k for k in d.index if k < START), default=d.index[0])
    for day in [k for k in d.index if k > first]:
        i = d.index.get_loc(day)
        c, h, l = float(d.c.iloc[i]), float(d.h.iloc[i]), float(d.l.iloc[i])
        close_at = closed_at(day, end)
        late = (now - close_at) / pd.Timedelta("1min")
        s["last"], p = day, s.get("open")
        if p:
            held = i - d.index.get_loc(p["day"])
            why = "closed above the day before's high" if c > float(d.h.iloc[i - 1]) else f"{MAX_DAYS} trading days were up" if held >= MAX_DAYS else None
            if why:
                s["closed"].append(dict(p, exit=round(p["entry"] * c / p["fund_entry"], 4), exit_day=day, days=held, closed=close_at.isoformat(), why=why, result=round(100 * net(p["fund_entry"], c, p["day"], day), 3),
                                        reach_exit=None, reach_exit_from=None, reach_result=None, exit_late_min=round(late)))
                s["open"] = p = None
                check_stop(s)
        if p is None and h > l and (c - l) / (h - l) < IBS:
            if late > REACH:
                s["missed"].append(dict(day=day, close=c, late_min=round(late)))
            elif not s.get("stopped"):
                k = (level or c) / c
                plan = plans.make(now.isoformat(), f"at the close, {plans.px(level or c)}", f"closed in the lowest {(c - l) / (h - l):.0%} of its day (needs under {IBS:.0%}). Shares sold down into the close often recover within days",
                                  f"no stop: sells after {MAX_DAYS} trading days whatever the price", f"the first close above the day before's high, {plans.px(h * k)} to start with", "the whole move of one pretend position, no size set",
                                  [x["result"] for x in s["closed"]], f"it should close above {plans.px(h * k)}", h * k)
                s["open"] = dict(plan=plan, id=f"weak-{m}-{day}", market=m, side="long", day=day, opened=close_at.isoformat(), entry=level or c, fund_entry=round(c, 4), stop=None, target=None, due=None,
                                 low=l, high=h, share_of_range=round((c - l) / (h - l), 3), reach_entry=None, reach_entry_from=None, seen_min_after=round(late))
        s["status"] = dict(day=day, close=c, share_of_range=round((c - l) / (h - l), 3) if h > l else None)
        fill(s, d, end, reach, now)
        w = np.cumprod([1.] + [1 + x["result"] / 100 for x in s["closed"]] + ([1 + net(s["open"]["fund_entry"], c, s["open"]["day"], day)] if s.get("open") else []))
        s["best"] = max(s.get("best", 1.), float(w[:len(s["closed"]) + 1].max()), float(w[-1]))
        s["worst_fall_open"] = round(min(s.get("worst_fall_open", 0.), 100 * (float(w[-1]) / s["best"] - 1)), 2)

def score(closed, key="result"):
    x = pd.DataFrame([t for t in closed if t.get(key) is not None])
    if not len(x):
        return None
    r, g = x[key] / 100, pd.PeriodIndex(x.day, freq="W").astype(str)
    e = (r - r.mean()).groupby(g).sum()
    se = (e ** 2).sum() ** .5 / len(r) * (len(e) / max(len(e) - 1, 1)) ** .5
    return dict(n=len(r), avg=100 * r.mean(), won=100 * (r > 0).mean(), t=float(r.mean() / se) if se > 0 and len(e) > 4 else None)


def said(q):
    return "none yet" if not q else f"{q['n']} trades, {q['avg']:+.2f}% average, {q['won']:.0f}% won" + (f", t {q['t']:.1f}" if q["t"] is not None else "")


def text(J, now):
    L = ["# Weak close, on paper", "", f"Updated {now:%Y-%m-%d %H:%M} UTC. No real money. If the day closes in the lowest fifth of its range, buy that close; sell at the first close above the",
         f"day before's high, or after {MAX_DAYS} trading days. Judged once, at {JUDGE_AT} finished US500 trades (about 30 a year).", ""]
    for m, s in J["markets"].items():
        q = s.get("status") or {}
        cov = reach_coverage(s["closed"])
        L += [f"## {m}", "", f"- Last close seen: {q.get('day', 'none')}" + (f", closed {q['share_of_range']:.0%} of the way up its day's range (a buy needs under 20%)" if q.get("share_of_range") is not None else ""),
              f"- Open: {'bought ' + s['open']['day'] if s.get('open') else 'nothing'}", f"- Finished: {said(score(s['closed']))}",
              f"- The same at prices that could be had minutes later: {said(score(s['closed'], 'reach_result'))}",
              f"- Reachable coverage: {cov['priced']}/{cov['total']} priced; {cov['pending']} unresolved (excluded; {cov['outside_history']} outside retrieved history), {cov['legacy']} legacy unpriced (excluded).",
              f"- Deepest fall so far, open trade included: {s.get('worst_fall_open', 0.):.1f}%", f"- Buys missed because the job ran late: {len(s['missed'])}"]
        L += ["- **Stopped: the record fell 20%.**"] * bool(s.get("stopped")) + [""]
    if len(J["markets"].get("US500", {}).get("closed", [])) >= JUDGE_AT:
        L += [f"**{JUDGE_AT} US500 trades are in: judge it now, once, on the first {JUDGE_AT}.**", ""]
    return "\n".join(L)


def main(state, now=None, get=get):
    now = now or pd.Timestamp.now(tz="UTC")
    root = Path(state) / "books"
    root.mkdir(parents=True, exist_ok=True)
    f = root / "weak_close.json"
    J = json.loads(f.read_text(encoding="utf-8")) if f.exists() else dict(rule=RULE, title=TITLE, markets={})
    ny, was = now.tz_convert("America/New_York"), json.dumps(J)
    today = f"{ny:%Y-%m-%d}"
    for m, (fund, index) in MARKETS.items():
        s = J["markets"].setdefault(m, dict(last=None, open=None, closed=[], missed=[]))
        soon = any(now <= pd.Timestamp(f"{day} 16:00", tz="America/New_York").tz_convert("UTC") + pd.Timedelta(minutes=REACH) for _, _, day in waiting(s))
        if (s["last"] == today and not soon) or (s["last"] and s["last"] != today and ny.hour < 13 and s.get("asked") == today):
            continue                                                                    # one look a morning for days that were missed, then from 1 PM on
        try:
            d, end, reach = get(fund)
        except Exception as e:                                                          # no price: try again at the next run, never guess
            print("weak close", m, "no prices:", type(e).__name__)
            continue
        fill(s, d, end, reach, now)
        s["asked"], d = today, ended(d, end, now)
        if not len(d) or d.index[-1] == s["last"]:
            continue
        level = None
        try:                                                                            # the index level, only so the message reads like the owner's chart
            x = get(index)[0]
            level = round(float(x.c[d.index[-1]]), 1)
        except Exception:
            pass
        step(s, m, d, end, reach, now, level)
    J["open"] = [s["open"] for s in J["markets"].values() if s.get("open")]
    J["closed"] = [t for s in J["markets"].values() for t in s["closed"]]
    if json.dumps(J) != was:
        t = f.with_name(f.name + ".tmp")
        t.write_text(json.dumps(J, indent=1), encoding="utf-8")
        os.replace(t, f)
        (root / "WEAK_CLOSE.md").write_text(text(J, now), encoding="utf-8")
    return J


if __name__ == "__main__":
    main(sys.argv[1])
