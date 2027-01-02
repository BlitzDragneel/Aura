"""The plan each paper trade carries: written before the entry, never changed afterwards, and checked when the trade closes. Paper only.

plan = dict(written, enters, why, out, gain, risk, record, holds, level)
`holds` says, before the entry, what would show the reason was right; `level` is the price that counts (None: simply higher at the end than at the start).
"""
from __future__ import annotations

import math
import os
import re

from edges.alerts import measured

KEYS = ("written", "enters", "why", "out", "gain", "risk", "record", "holds", "level")


def px(p):
    if not isinstance(p, (int, float)) or isinstance(p, bool) or not math.isfinite(p) or p < 0:
        return "?"
    if p >= 1000:
        return f"{p:,.0f}"
    return f"{p:.{max(2, 3 - int(math.floor(math.log10(abs(p)))))}f}" if p else "0"


def record(results):
    """the rule's finished trades so far, wins and losses"""
    r = [x for x in results if x is not None]
    if not r:
        return "no finished trades yet"
    w = sum(x > 0 for x in r)
    return f"{w} won, {len(r) - w} lost, {sum(r) / len(r):+.2f}% average"


def make(now, enters, why, out, gain, risk, results, holds, level=None):
    return dict(written=str(now), enters=enters, why=why, out=out, gain=gain, risk=risk, record=record(results), holds=holds, level=level)


def verdict(t):
    """was the reason right? Only from what was written before the entry and what price then did"""
    p = t.get("plan")
    if not p or t.get("exit") is None or t.get("entry") is None:
        return None
    long = t.get("side", "long") == "long"
    end = (t["exit"] / t["entry"] - 1) * (1 if long else -1)
    if p.get("level"):
        best = max(t.get("best") or 0, t["exit"]) if long else min(t.get("best") or math.inf, t["exit"])
        ok = best >= p["level"] if long else best <= p["level"]
    else:
        ok = end > 0
    if p.get("level"):
        said = f"it reached {px(p['level'])}" if ok else f"it never reached {px(p['level'])}"
    else:
        said = "price went its way" if ok else "price went the other way"
    return ("The reason held" if ok else "The reason didn't hold") + f": {said}" + (", but the trade still lost." if ok and (t.get("result") or 0) <= 0 else ".")


# ------------------------------------------------- the paper bot's own rules: from the order, before it is sent
def pct(x):
    return f"{abs(float(x)):.1f}%"


def upscout_record():
    """how often its picks came true: the paper bot's folder sits beside the scouts' one. A missing record never stops a plan."""
    try:
        from edges.bots import config as C
        t = measured.upscout(os.path.dirname(os.path.abspath(C.home())))
        return f". {t}" if t else ""
    except Exception:
        return ""


def order_why(rule, note):
    n = re.findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", note or "")
    try:
        if rule in ("panic_h1", "panic5m_watch", "panic15m_watch"):
            m = re.search(r"r\d+ (-?[\d.]+)% <= own q\d+ (-?[\d.]+)%", note)
            return f"fell {pct(m[1])} in 24 hours, among its own worst tenth of days ({pct(m[2])} or more). Such falls often overshoot"
        if rule in ("panic_h3", "breadth15m_watch"):
            m, b = re.search(r"r\d+ (-?[\d.]+)%", note), re.search(r"breadth (\d+)%", note)
            return f"fell {pct(m[1])} in 24 hours while {b[1]}% of all coins were having one of their worst days. Panic across the market often bounces"
        if rule == "upscout_watch":
            m = re.search(r"p_up_move ([\d.]+) >= top-2% threshold ([\d.]+)", note)
            float(m[1])
            return f"UpScout ranks it in the top 2% of its readings for a big rise in 24 hours{upscout_record()}"
        if rule == "climax_a":
            m = re.search(r"fell ([\d.]+) sigma on ([\d.]+)x volume, closed at (\d+)%", note)
            return f"fell {m[1]} times its usual hour on {m[2]} times its usual volume, then closed back up at {m[3]}% of the range. Sellers look spent"
        if rule == "btc_gold_invvol":
            return f"monthly mix of bitcoin and gold, the calmer one gets more: {float(n[0]):.0%} in this one"
    except (TypeError, IndexError, ValueError):
        pass
    return note or "the rule's signal"


def for_order(o, closed, now, clock):
    """o: the bot's order record before it is sent; closed: the bot's finished trades"""
    k = 1000 if o["sym"].startswith("1000") else 1
    p0 = (o.get("price") or o.get("ref_price") or 0) / k
    size, step = o["qty"] * (o.get("price") or o.get("ref_price") or 0), dict(zip(("1m", "5m", "15m", "1h", "4h", "1d"), (1, 5, 15, 60, 240, 1440)))[o.get("tf", "1h")]
    hours = o["hold_bars"] * step / 60
    stop = o.get("stop_price")
    res = [100 * c["pnl_usdt"] / (c["qty"] * c["entry"]) for c in closed if c["strategy"] == o["strategy"] and c.get("pnl_usdt") is not None and c.get("qty") and c.get("entry")]
    unit = f" per-token display (/1000); raw {o['sym']} reference {(p0 * k):.12g}" if k == 1000 else " paper reference"
    return make(now, f"if it reaches {px(p0)}{unit} before {clock(o['expires_at'])}" if o["kind"] == "limit" else f"near {px(p0)}{unit}", order_why(o["strategy"], o.get("note")),
                f"at {px(stop / k)}{' per-token display (/1000)' if k == 1000 else ''} ({(stop / k / p0 - 1) * 100:+.0f}%), an emergency stop" if stop and p0 else "no stop, only the clock",
                f"no target: sells after {hours:.0f} hours" if hours < 72 else f"no target: sells after {hours / 24:.0f} days", f"{size:.2f} dollars of pretend money in it", res, "price should be higher when the time is up")


def lines(p, indent="  "):
    return "\n".join(indent + x for x in (f"Why: {p['why']}.", f"Out if wrong: {p['out']}.", f"Takes the gain: {p['gain']}.", f"At risk: {p['risk']}.", f"Rule so far: {p['record']}."))
