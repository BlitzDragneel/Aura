"""Bitcoin daily paper records: the 20-day breakout (plan E201) and the dip rule (plan E211). Paper only: it never sends a message.
Writes siglab/btctrend.json, BTCTREND.md, btcdip.json and BTCDIP.md. Usage: python -m edges.siglab.btctrend <state_dir>"""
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


def dip_position(c):
    """long or flat after each close, same rule as E210: third lower close in a row above the 200-day average, out above the 5-day average or after 10 days"""
    k = c.diff() < 0; sig = (c > c.rolling(200).mean()) & k & k.shift(fill_value=False) & k.shift(2, fill_value=False); hi = c > c.rolling(5).mean(); held, out = -1, []
    for a, x in zip(sig, hi):
        held = held + 1 if held >= 0 else -1
        if held > 0 and (x or held >= 10): held = -1
        if held < 0 and a: held = 0
        out.append(held >= 0)
    return pd.Series(out, index=c.index)


def trend_words(c):
    return f"A close above {c.iloc[-20:].max():,.0f} is a breakout; a close under {c.iloc[-10:].min():,.0f} ends a trade."


def dip_words(c):
    a = c.iloc[-200:].mean(); return f"200-day average {a:,.0f}: the rule is {'ON' if c.iloc[-1] > a else 'OFF'}. Lower closes in a row: {int((c.diff() < 0)[::-1].cumprod().sum())} (needs 3)."


RULES = {"btctrend": ("Bitcoin 20-day breakout", position, trend_words), "btcdip": ("Bitcoin dip rule", dip_position, dip_words)}


def main(state, now=None, get=fetch, name="btctrend"):
    title, rule, words = RULES[name]; now = now or pd.Timestamp.now(tz="UTC"); root = Path(state) / "siglab"; root.mkdir(parents=True, exist_ok=True); f = root / f"{name}.json"
    J = json.loads(f.read_text()) if f.exists() else dict(last=None, open=None, closed=[]); done = f"{now - pd.Timedelta(days=1):%Y-%m-%d}"
    if J["last"] == done or now.hour == 0 and now.minute < 10:
        return J
    try:
        c = get()
    except Exception as ex:
        print(name, type(ex).__name__); return J
    c = c[c.index <= done]
    if not len(c) or c.index[-1] != done:
        return J
    p = rule(c); before = p.shift(fill_value=False)
    for day in c.index[(c.index >= START) & (c.index > (J["last"] or ""))]:                     # days missed by an outage are caught up in order
        px = round(float(c[day]), 1)
        if J["open"] and not p[day]:
            o = J["open"]; n = (pd.Timestamp(day) - pd.Timestamp(o["day"])).days
            J["closed"].append(dict(o, exit_day=day, exit=px, net_pct=round((px / o["entry"] - 1 - FEE - FUND * n / 365) * 100, 2))); J["open"] = None
        elif not J["open"] and p[day] and not before[day]:
            J["open"] = dict(day=day, entry=px, logged=str(now)[:16])
    J["last"] = done; tmp = f.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(f)
    C = [t["net_pct"] for t in J["closed"]]
    (root / f"{name.upper()}.md").write_text(f"# {title} (paper only)\n\n- Last close {done}: {c.iloc[-1]:,.0f}. {words(c)}\n"
        f"- Rule state: {'long' if p.iloc[-1] else 'flat'}. Paper trade: {'open since ' + J['open']['day'] + ' at ' + format(J['open']['entry'], ',') if J['open'] else 'none'}\n- Closed: {len(C)}" + (f", {sum(v > 0 for v in C)} won, {sum(C):+.1f}% in total" if C else "") + "\n")
    return J


if __name__ == "__main__":
    for k in RULES:
        main(sys.argv[1], name=k)
