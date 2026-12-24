"""Bitcoin 20-day breakout paper record (plan edges/plans/E201_btc_breakout_paper.md). Paper only: it never sends a message.
Writes siglab/btctrend.json and siglab/BTCTREND.md. Usage: python -m edges.siglab.btctrend <state_dir>"""
import json
import sys
from pathlib import Path

import httpx
import pandas as pd

START, FEE, FUND = "2026-12-24", .0014, .11


def fetch():
    """finished UTC days: date -> close"""
    r = httpx.get("https://www.bitstamp.net/api/v2/ohlc/btcusd/", params=dict(step=86400, limit=300), timeout=20); r.raise_for_status()
    return pd.Series({pd.Timestamp(int(k["timestamp"]), unit="s").strftime("%Y-%m-%d"): float(k["close"]) for k in r.json()["data"]["ohlc"]}).sort_index()


def position(c):
    """long or flat after each close, same rule as E200 T1"""
    hi, lo = c.shift().rolling(20).max(), c.shift().rolling(10).min(); s, out = False, []
    for v, h, l in zip(c, hi, lo):
        s = True if v > h else (False if v < l else s); out.append(s)
    return pd.Series(out, index=c.index)


def main(state, now=None, get=fetch):
    now = now or pd.Timestamp.now(tz="UTC"); root = Path(state) / "siglab"; root.mkdir(parents=True, exist_ok=True); f = root / "btctrend.json"
    J = json.loads(f.read_text()) if f.exists() else dict(last=None, open=None, closed=[]); done = f"{now - pd.Timedelta(days=1):%Y-%m-%d}"
    if J["last"] == done or now.hour == 0 and now.minute < 10:
        return J
    try:
        c = get()
    except Exception as ex:
        print("btctrend", type(ex).__name__); return J
    c = c[c.index <= done]
    if not len(c) or c.index[-1] != done:
        return J
    p = position(c); before = p.shift(fill_value=False)
    for day in c.index[(c.index >= START) & (c.index > (J["last"] or ""))]:                     # days missed by an outage are caught up in order
        px = round(float(c[day]), 1)
        if J["open"] and not p[day]:
            o = J["open"]; n = (pd.Timestamp(day) - pd.Timestamp(o["day"])).days
            J["closed"].append(dict(o, exit_day=day, exit=px, net_pct=round((px / o["entry"] - 1 - FEE - FUND * n / 365) * 100, 2))); J["open"] = None
        elif not J["open"] and p[day] and not before[day]:
            J["open"] = dict(day=day, entry=px, logged=str(now)[:16])
    J["last"] = done; tmp = f.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(f)
    C = [t["net_pct"] for t in J["closed"]]; hi, lo = c.iloc[-20:].max(), c.iloc[-10:].min()
    (root / "BTCTREND.md").write_text(f"# Bitcoin 20-day breakout (paper only)\n\n- Last close {done}: {c.iloc[-1]:,.0f}. A close above {hi:,.0f} is a breakout; a close under {lo:,.0f} ends a trade.\n"
        f"- Rule state: {'long' if p.iloc[-1] else 'flat'}. Paper trade: {'open since ' + J['open']['day'] + ' at ' + format(J['open']['entry'], ',') if J['open'] else 'none'}\n- Closed: {len(C)}" + (f", {sum(v > 0 for v in C)} won, {sum(C):+.1f}% in total" if C else "") + "\n")
    return J


if __name__ == "__main__":
    main(sys.argv[1])
