"""NAS100 dip signal (E193 D3, frozen; plan edges/plans/E195_dip_forward.md). Swing trade: buy after three lower closes in a row while the index is above
its 200-day average, sell at the first close above its 5-day average (10 days at most), safety stop 3 daily ATR.
Tested 2005-2026 with the stop: 198 trades, 72% won, +0.40% a trade after costs, about 9 a year (+0.51% without a stop). US30 is on paper only (too weak to send).
Booked at the index close, as tested. The close is only known after it has traded, so each trade also keeps the next session's open (`next_open`, `exit_next_open`)
and the score from open to open (`net_open_pct`). After a missed run the days in between are read one by one, so an exit gets its own day, price and nights.
`worst_fall` is the deepest fall of the sent trades from their best point; the pause stays on the running total, as planned.
Writes siglab/dip.json and siglab/DIP.md. Usage: python -m edges.siglab.dip <state_dir>"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import httpx
import numpy as np
import pandas as pd

from edges.alerts.notify import send as notify
from edges.lead.e193_index_dip_daily import COST, FIN, prep

MK = {"NAS100": ("^NDX", True), "US30": ("^DJI", False)}
PAUSE = -.12
STEP = .75      # guide levels in the message only: TP1 to TP3 are one, two and three times this many daily ATR above the entry. Picked so that they can be reached
#                 (165 past trades on the Nasdaq fund QQQ, 2007 to 2026: touched in 63%, 22% and 4% before the exit), never by what they would have earned


def fetch(sym):
    """daily bars (New York dates) and the end of today's cash session"""
    r = httpx.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}", params=dict(range="2y", interval="1d"), headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
    j = r.json()["chart"]["result"][0]; q = j["indicators"]["quote"][0]
    x = pd.DataFrame(dict(o=q["open"], h=q["high"], l=q["low"], c=q["close"]), index=pd.to_datetime(j["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d")).dropna(subset=["h", "l", "c"])
    return x[~x.index.duplicated(keep="last")], pd.Timestamp(j["meta"]["currentTradingPeriod"]["regular"]["end"], unit="s", tz="UTC")


def leave(p, x):
    """(day, price, why) of the first exit since the buy, day by day, or None"""
    stop = p["entry"] - p["stop_pts"]
    for k, (d, b) in enumerate(x[x.index > p["day"]].iterrows(), 1):
        if b.l <= stop:
            return d, min(stop, float(b.o)), "the safety stop was reached"
        if b.c > b.s5:
            return d, float(b.c), "it closed back above its 5-day average"
        if k >= 10:
            return d, float(b.c), "10 days are up"


def after(x, day):
    """(day, open) of the first session after `day`, or None"""
    y = x[x.index > day] if "o" in x and len(x) and x.index[0] <= day else x[:0]      # bars that don't reach back to `day` can't tell which open was next
    return (y.index[0], round(float(y.o.iloc[0]), 1)) if len(y) and y.o.iloc[0] == y.o.iloc[0] else None


def opens(s, x):
    """keep the open that followed each buy and sell. Once written it is never changed; trades from before this was kept are left alone"""
    for t in [s["open"]] * bool(s.get("open")) + s["closed"]:
        if "next_open" in t and t["next_open"] is None and after(x, t["day"]):
            t["next_open_day"], t["next_open"] = after(x, t["day"])
        if t.get("next_open") is not None and t["next_open"] <= t["entry"] - t["stop_pts"]:
            t["open_note"] = "opened below the stop: not bought at the open"; t.pop("exit_next_open", None); continue
        if t.get("exit_next_open", 0) is None:
            if "stop" in t["why"]:                                       # a stop is filled on the day it is hit
                t["exit_next_open_day"], t["exit_next_open"] = t["exit_day"], t["exit"]
            elif after(x, t["exit_day"]):
                t["exit_next_open_day"], t["exit_next_open"] = after(x, t["exit_day"])
        if t.get("exit_next_open") is not None and t.get("next_open") is not None and "net_open_pct" not in t:      # either price can be the last to come
            n = (pd.Timestamp(t["exit_next_open_day"]) - pd.Timestamp(t["next_open_day"])).days
            t["net_open_pct"] = round((t["exit_next_open"] / t["next_open"] - 1 - COST - FIN * n) * 100, 2)


def guides(c, a, s5):
    """TP1 to TP3, the time out and what really closes the trade, for the message. Display only: the rule never sells by them and nothing is kept in the book"""
    return "\n".join([f"TP{k}: about {c + STEP * a * k:,.0f} (guide)" for k in (1, 2, 3)] + [
        "Time out: the 10th trading day's close",
        f"What really closes it: the first day that closes above its 5-day average (about {s5:,.0f} today, it moves each day), the SL or the time out. I will message you when to close.",
        "The guides are only a yardstick: the rule was not tested with them and does not sell by them. Past trades touched TP1 in 63%, TP2 in 22% and TP3 in 4%."])


def worst_fall(closed):
    w = np.cumsum([0.] + [t["net_pct"] for t in closed if t["sent"]]); return round(float((w - np.maximum.accumulate(w)).min()), 2)


def step(m, s, x, day, now, live):
    """one decision after the close of `day`. Returns messages for the channel."""
    x = prep(x.copy()); c, a = float(x.c.iloc[-1]), float(x.atr.iloc[-1]); out = []; p = s.get("open")
    if p:
        got = leave(p, x)
        if got:
            on, px, why = got; hit = "stop" in why; n = (pd.Timestamp(on) - pd.Timestamp(p["day"])).days
            net = px / p["entry"] - 1 - COST - FIN * n
            s["closed"].append(dict(p, exit=round(px, 1), exit_day=on, net_pct=round(net * 100, 2), why=why, exit_next_open=None, seen_day=day)); s["open"] = None
            C = [t["net_pct"] for t in s["closed"] if t["sent"]]
            if p["sent"]:
                late = "" if on == day else f" That was on {on}; I missed that day, so this message is late."
                act = f"{why}. Your stop should have closed it; check that it did.{late}" if hit else f"SELL NOW, {why}.{late}" + (" If you miss it, the next US open has been just as good." if on == day else "")
                out.append(f"{'✅' if net > 0 else '❌'} {m} dip trade closed: {act}\n{(px - p['entry']):+,.0f} points ({net * 100:+.2f}% after costs), held {n} days.\nLive record: {sum(v > 0 for v in C)}/{len(C)} won, {sum(C):+.1f}% in total.")
    elif len(x) >= 210 and c > x.s200.iloc[-1] and bool(x.d3.iloc[-1]):
        pts = round(3 * a); total = sum(t["net_pct"] for t in s["closed"] if t["sent"]) / 100; go = live and total > PAUSE
        s["open"] = dict(day=day, entry=round(c, 1), stop_pts=pts, sent=go, at=str(now)[:16], next_open=None)
        if go:
            out.append(f"🟢 {m} BUY (swing trade, about 5 days)\nIndex at {c:,.0f}. Enter now, or {'when the market reopens on Sunday evening' if pd.Timestamp(day).weekday() == 4 else 'later this evening'}: both did as well in tests on real NAS100 CFD prices. After 3am New York, skip this one: by the US open about half the profit was gone.\nSL {pts:,} points below your entry (about {c - pts:,.0f}), the rule's own\n{guides(c, a, float(x.s5.iloc[-1]))}\n"
                       f"Why: 3 lower closes in a row inside a long-term uptrend.\nTested 2005-2026: 198 trades, 72% won, average +0.4%. NEW live, so keep it small.\n"
                       f"Size: 0.01 lot risks about ${pts * .01:,.0f} at the stop if 1 lot = $1 a point at your broker (check this first). Risk 1% of your account, 2% at most.\n"
                       f"The market can gap past the stop overnight: the worst case since 2005 lost 2.8 times the planned risk.")
    return out


def main(state, now=None, get=fetch, send=notify):
    now = now or pd.Timestamp.now(tz="UTC"); ny = now.tz_convert("America/New_York"); root = Path(state) / "siglab"; root.mkdir(parents=True, exist_ok=True)
    f = root / "dip.json"; J = json.loads(f.read_text()) if f.exists() else {}
    if ny.weekday() > 4 or not 13 <= ny.hour <= 19:                       # closes are at 16:00, or 13:00 on half days; an evening entry is as good as the close (E219)
        return J
    day = f"{ny:%Y-%m-%d}"; msgs = []; L = ["# Dip signal", "", f"Updated {now:%Y-%m-%d %H:%M} UTC. Swing trades of a few days, about 9 a year on NAS100. US30 is paper only.", ""]
    for m, (sym, live) in MK.items():
        s = J.setdefault(m, dict(open=None, closed=[], last=None))
        if s["last"] == day:
            continue
        try:
            x, end = get(sym)
        except Exception as ex:
            print("dip", m, type(ex).__name__); continue
        late = (now - end) / pd.Timedelta("1min")
        if not len(x) or x.index[-1] != day or late < 15 or (late > 240 and not s["open"]):   # late runs may still send an entry the same evening
            continue
        new = step(m, s, x, day, now, live); opens(s, x); s["worst_fall"] = worst_fall(s["closed"]); y = prep(x.copy()); s["last"] = day; msgs += new
        s["status"] = dict(day=day, close=round(float(y.c.iloc[-1]), 1), avg200=round(float(y.s200.iloc[-1]), 1), lower_closes=int(np.argmax(~(y.c.diff() < 0).values[::-1])))
    for m, s in J.items():
        q = s.get("status")
        if q:
            on = q["close"] > q["avg200"]; C = [t["net_pct"] for t in s["closed"]]; O = [t["net_open_pct"] for t in s["closed"] if t.get("net_open_pct") is not None]; V = sum("open_note" in t for t in s["closed"])
            L += [f"## {m}", "", f"- {q['day']}: close {q['close']:,}, 200-day average {q['avg200']:,}: the rule is **{'ON' if on else 'OFF'}**" + ("" if on else f" until it closes {(q['avg200'] / q['close'] - 1) * 100:.1f}% higher"),
                  f"- Lower closes in a row: {q['lower_closes']} (needs 3)", f"- Open: {'none' if not s['open'] else str(s['open']['entry']) + ' since ' + s['open']['day']}", f"- Closed: {len(C)}" + (f", {sum(C):+.1f}% in total" if C else ""),
                  f"- Same trades bought and sold at the next open: {len(O)}" + (f", {sum(O):+.1f}% in total" if O else "") + (f"; {V} not bought, opened below the stop" if V else "") + (f"; {len(C) - len(O) - V} still without a price" if len(C) > len(O) + V else ""), f"- Deepest fall of the sent trades: {s.get('worst_fall', 0.):.1f}%", ""]
    tmp = f.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(f)
    if any(s.get("status") for s in J.values()):
        (root / "DIP.md").write_text("\n".join(L) + "\n")
    for t in msgs:
        send(t)
    return J


if __name__ == "__main__":
    main(sys.argv[1])
