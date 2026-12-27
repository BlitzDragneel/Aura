"""What each old paper trade would have cost somebody who acted when the bot really found it. A record BESIDE the paper book, which is never changed.

Why: until 23 Dec 2026 the runs came hours late and wrote trades down at the price of the past candle, and a waiting buy order is written down at its own price
even when the market has moved on by the time the alert goes out. New trades carry that price themselves (`entry_now_price`, live.py); this fills it in for the older ones.

For each trade without it, once: when the run found it (bots_log.jsonl), the price in the first full minute after that, the same for the exit, and for a waiting
order the first minute the exchange traded through its price, the money traded in that minute, and the lowest price on a second exchange over the same candle.
`follow()`: buy at that later price, sell when and where the book did (the time out is known from the start), market fees both ways. None: it was over before it was found.

Written to <home>/entry_audit.json, a few at a time in the quiet minutes of the hour; it stops by itself when every trade has its line.
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

from edges.bots import config as C
from edges.bots.core import TF_SECONDS, tf_delta

FEE, M1, TRIES = .0005, 60_000, 2


def ms(t):
    return int(pd.Timestamp(t).timestamp() * 1000)


def found_times(lines, trades):
    """{trade id: (entry found, exit found)} from the bot's own log. Entry lines are matched on rule, coin, price and time out; exits on rule, coin, price and result"""
    f, x = {}, {}
    for ln in lines:
        if '"filled"' not in ln and '"closed"' not in ln:
            continue
        r = json.loads(ln)
        if r["event"] == "filled":
            f.setdefault((r["strategy"], r["sym"], r["price"], r["exit_due"]), r["t"])
        elif r["event"] == "closed":
            x.setdefault((r["strategy"], r["sym"], r["price"], r["pnl_usdt"]), r["t"])
    return {p["id"]: (p.get("entry_acted_at") or f.get((p["strategy"], p["sym"], p["entry"], p["exit_due"])),
                      p.get("exit_acted_at") or (x.get((p["strategy"], p["sym"], p.get("exit"), p.get("pnl_usdt"))) if p.get("exit") else None)) for p in trades}


class Prices:
    """one-minute candles from OKX, and the same hour from Gate to compare"""

    def __init__(self, market):
        self.alt, self.sym = market._alt_crypto(), market._alt_symbol

    def minutes(self, sym, start, end):
        """[(time, low, close, open, high, dollars traded)] of the one-minute candles that open in [start, end)"""
        s, k = self.sym(sym)
        from omega_live.providers import okx_swap
        n = max(1, min(300, (end - start) // M1))
        d = self.alt.h.get("okx", f"{self.alt.OKX}/api/v5/market/history-candles", instId=okx_swap(s), bar="1m", after=end, limit=n)
        if d.get("code") != "0":
            raise ValueError(d.get("msg") or "refused")
        return sorted((int(c[0]), float(c[3]) * k, float(c[4]) * k, float(c[1]) * k, float(c[2]) * k, float(c[7])) for c in d["data"] if start <= int(c[0]) < end)

    def second(self, sym, start, tf):
        """(low, high) of that candle on Gate"""
        s, k = self.sym(sym)
        from omega_live.providers import gate_contract
        d = self.alt.h.get("gate", f"{self.alt.GATE}/futures/usdt/candlesticks", contract=gate_contract(s), interval=tf, **{"from": start // 1000, "to": start // 1000 + TF_SECONDS[tf]})
        d = [c for c in d if int(c["t"]) * 1000 == start]
        return (float(d[0]["l"]) * k, float(d[0]["h"]) * k) if d else None


def look(p, found, px):
    """one trade's line"""
    out, side = dict(found=found[0], late_min=None), 1 if p["side"] == "long" else -1
    tf = p.get("tf") or "1h"
    step = int(tf_delta(tf).total_seconds() * 1000)
    bar = ms(p["entry_bar"]) if p.get("entry_bar") else None
    if bar and found[0]:
        out["late_min"] = round((ms(found[0]) - bar - step) / M1, 1)

    def at(t):
        m = (ms(t) // M1 + 1) * M1                                                   # the first full minute after it was found
        r = px.minutes(p["sym"], m, m + 5 * M1)
        return r[0][3] if r else None
    if found[0]:
        out["price"] = at(found[0])
    if found[1]:
        out["exit_price"] = at(found[1])
    if p["entry_kind"] == "limit" and bar:
        r = px.minutes(p["sym"], bar, bar + step)
        hit = [c for c in r if (c[1] < p["entry"] if side == 1 else c[4] > p["entry"])]
        out["touch"] = dict(minutes=len(r), through=len(hit), first=hit[0][0] if hit else None, usd=round(hit[0][5]) if hit else None, best=(min(c[1] for c in r) if side == 1 else max(c[4] for c in r)) if r else None)
        out["touch"].update(compare(p, px))
    return out


def compare(p, px):
    """the best price of the candle that filled it on a second exchange: far from the first one, the fill was one exchange's own spike"""
    try:
        g = px.second(p["sym"], ms(p["entry_bar"]), p.get("tf") or "1h")
        return dict(second=g[0 if p["side"] == "long" else 1]) if g else dict(second=None, second_error="no such candle")
    except Exception as e:
        return dict(second=None, second_error=str(e)[:80])


def follow(p, a):
    """percent for somebody who bought at the later price and sold with the book, or None: over before it was found, or no price"""
    if not a or not a.get("price") or not p.get("exit") or not a.get("found") or not p.get("exit_time"):
        return None
    if pd.Timestamp(a["found"]) >= pd.Timestamp(p["exit_time"]):
        return None
    side = 1 if p["side"] == "long" else -1
    if p.get("stop_price") and (a["price"] - p["stop_price"]) * side <= 0:
        return None
    return round(100 * (side * (p["exit"] / a["price"] - 1) - 2 * FEE), 4)


def run(state, market, seconds=150, workers=6, px=None, clock=time.time):
    f = C.path("entry_audit.json")
    J = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else dict(about=__doc__.split("\n\n")[0], trades={})
    T = J["trades"]
    left = lambda a: a is None or ("error" in a and a["tries"] < TRIES)
    todo = [p for p in list(state["closed"]) + list(state["positions"].values()) if p.get("entry_now_price") is None and left(T.get(p["id"]))]
    half = lambda a: a and a.get("touch") and a["touch"].get("second") is None and "second_error" not in a["touch"]      # looked at before the second exchange answered
    again = [p for p in state["closed"] if half(T.get(p["id"]))]
    if not todo and not again:
        return 0
    t0 = clock()
    with open(C.path("bots_log.jsonl"), encoding="utf-8") as g:
        found = found_times(g, todo)
    px = px or Prices(market)

    def one(p):
        if clock() - t0 > seconds:
            return p, None
        try:
            return p, look(p, found[p["id"]], px)
        except Exception as e:
            return p, dict(error=f"{type(e).__name__}: {e}"[:120], found=found[p["id"]][0], tries=T.get(p["id"], {}).get("tries", 0) + 1)
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(one, todo))
    for p in again:
        if clock() - t0 > seconds:
            break
        T[p["id"]]["touch"].update(compare(p, px))
    n = 0
    for p, a in res:
        if a is not None:
            T[p["id"]] = a
            n += 1
    with open(f + ".tmp", "w", encoding="utf-8") as g:
        json.dump(J, g, separators=(",", ":"))
    os.replace(f + ".tmp", f)
    return n
