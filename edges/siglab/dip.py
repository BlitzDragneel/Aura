"""NAS100 dip signal (E193 D3, frozen; plan edges/plans/E195_dip_forward.md). Swing trade: buy after three lower closes in a row while the index is above
its 200-day average, sell at the first close above its 5-day average (10 days at most), safety stop 3 daily ATR.
Tested 2005-2026 with the stop: 198 trades, 72% won, +0.40% a trade after costs, about 9 a year (+0.51% without a stop). US30 is on paper only (too weak to send).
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


def fetch(sym):
    """daily bars (New York dates) and the end of today's cash session"""
    r = httpx.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}", params=dict(range="2y", interval="1d"), headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
    j = r.json()["chart"]["result"][0]; q = j["indicators"]["quote"][0]
    x = pd.DataFrame(dict(o=q["open"], h=q["high"], l=q["low"], c=q["close"]), index=pd.to_datetime(j["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d")).dropna()
    return x[~x.index.duplicated(keep="last")], pd.Timestamp(j["meta"]["currentTradingPeriod"]["regular"]["end"], unit="s", tz="UTC")


def step(m, s, x, day, now, live):
    """one decision after the close of `day`. Returns messages for the channel."""
    x = prep(x.copy()); c, a = float(x.c.iloc[-1]), float(x.atr.iloc[-1]); out = []; p = s.get("open")
    if p:
        held = len(x) - 1 - x.index.get_loc(p["day"]); stop = p["entry"] - p["stop_pts"]
        lows = x[x.index > p["day"]]; hit = lows[lows.l <= stop]
        why = "the safety stop was reached" if len(hit) else ("it closed back above its 5-day average" if c > x.s5.iloc[-1] else ("10 days are up" if held >= 10 else None))
        if why:
            px = min(stop, float(hit.o.iloc[0])) if len(hit) else c; n = (pd.Timestamp(day) - pd.Timestamp(p["day"])).days
            net = px / p["entry"] - 1 - COST - FIN * n
            s["closed"].append(dict(p, exit=round(px, 1), exit_day=day, net_pct=round(net * 100, 2), why=why)); s["open"] = None
            C = [t["net_pct"] for t in s["closed"] if t["sent"]]
            if p["sent"]:
                act = f"{why}. Your stop should have closed it; check that it did." if len(hit) else f"SELL NOW, {why}. If you miss it, the next US open has been just as good."
                out.append(f"{'✅' if net > 0 else '❌'} {m} dip trade closed: {act}\n{(px - p['entry']):+,.0f} points ({net * 100:+.2f}% after costs), held {n} days.\nLive record: {sum(v > 0 for v in C)}/{len(C)} won, {sum(C):+.1f}% in total.")
    elif len(x) >= 210 and c > x.s200.iloc[-1] and bool(x.d3.iloc[-1]):
        pts = round(3 * a); total = sum(t["net_pct"] for t in s["closed"] if t["sent"]) / 100; go = live and total > PAUSE
        s["open"] = dict(day=day, entry=round(c, 1), stop_pts=pts, sent=go, at=str(now)[:16])
        if go:
            out.append(f"🟢 {m} BUY (swing trade, about 5 days)\nIndex at {c:,.0f}. Enter now, or {'when the market reopens on Sunday evening' if pd.Timestamp(day).weekday() == 4 else 'later this evening'}: both did as well in tests on real NAS100 CFD prices. After 3am New York, skip this one: by the US open about half the profit was gone.\nSL {pts:,} points below your entry (about {c - pts:,.0f})\nTP: none. I will message you when to close.\n"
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
        new = step(m, s, x, day, now, live); y = prep(x.copy()); s["last"] = day; msgs += new
        s["status"] = dict(day=day, close=round(float(y.c.iloc[-1]), 1), avg200=round(float(y.s200.iloc[-1]), 1), lower_closes=int(np.argmax(~(y.c.diff() < 0).values[::-1])))
    for m, s in J.items():
        q = s.get("status")
        if q:
            on = q["close"] > q["avg200"]; C = [t["net_pct"] for t in s["closed"]]
            L += [f"## {m}", "", f"- {q['day']}: close {q['close']:,}, 200-day average {q['avg200']:,}: the rule is **{'ON' if on else 'OFF'}**" + ("" if on else f" until it closes {(q['avg200'] / q['close'] - 1) * 100:.1f}% higher"),
                  f"- Lower closes in a row: {q['lower_closes']} (needs 3)", f"- Open: {'none' if not s['open'] else str(s['open']['entry']) + ' since ' + s['open']['day']}", f"- Closed: {len(C)}" + (f", {sum(C):+.1f}% in total" if C else ""), ""]
    tmp = f.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(f)
    if any(s.get("status") for s in J.values()):
        (root / "DIP.md").write_text("\n".join(L) + "\n")
    for t in msgs:
        send(t)
    return J


if __name__ == "__main__":
    main(sys.argv[1])
