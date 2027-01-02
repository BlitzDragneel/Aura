"""Entry, stop loss, TP1 to TP3 and time out for every paper trade shown to the owner, and a record of which of them price touched first. DISPLAY ONLY.

No rule enters, sizes or leaves by anything in this file, and no paper book is changed. The levels and what price did are kept in <state>/alerts/levels.json.
  own      the rule's own stop, line or target is shown as its own; TP1 and TP2 are then a third and two thirds of the way to its target
  guide    a rule without one gets a guide. One step = half the market's normal move over the time the trade may last: its average range over the 14 days before
           the entry (hourly for coins, daily for funds) times the square root of that time. Stop one step away, TP1 to TP3 one, two and three steps
Why half: over 748 past paper trades (Nov 16 to Dec 19, 2026) TP1, TP2 and TP3 were then touched in 40%, 19% and 6%, the stop in 66%; a whole move gave 19%, 1% and 0%.
The crash buy is different, because a crash moves far more than usual: its step is a third of the range of the hour before the buy (1,664 past buys: TP1 touched in 40%, the stop in 30%).
Both were chosen so that the levels can be reached, never by what they would have earned. Taking profit in parts is a rule of its own, with its own plan and test.
Levels are set from prices before the entry and never changed afterwards. When one 5-minute bar touches the stop and a target, the stop counts as first.
"""
from __future__ import annotations

import json
import math
import re
import time
from pathlib import Path

import pandas as pd

from edges.alerts import moves
from edges.alerts.plans import px

STEP, DAYS, FIVE, WAIT = .5, 14, pd.Timedelta("5min"), pd.Timedelta("2D")
LASTS = {"fifty_boom": 240, "fifty_dip": 168}                                       # hours a trade may last, where the book itself gives no time
FUND = {"US500": "SPY", "US30": "DIA", "US government bonds": "TLT", "Other US bond funds": "LQD"}
OUT = {"fifty_boom": "after 10 days at most", "fifty_dip": "after 7 days at most", "weak_close": "after 10 trading days at most"}
OWN_LINE = {"fifty_trend": "a day closing below the stop loss, which moves up with the price", "fifty_boom": "a day closing below the stop loss, which moves to each new day's low"}


def ts(x):
    if x is None or x == "":
        return None
    t = pd.Timestamp(x, unit="ms", tz="UTC") if isinstance(x, (int, float)) else pd.Timestamp(x)
    return t if t.tzinfo else t.tz_localize("UTC")


def lasts(t):
    """days the trade may last (trading days for funds), or None when only price ends it"""
    if t["rule"] == "weak_close":
        return 10.
    a, b = ts(t.get("opened")), ts(t.get("due"))
    if t["market"] in FUND and b is not None:
        return float(len(pd.bdate_range(a.date(), b.date())) - 1)
    return LASTS[t["rule"]] / 24 if t["rule"] in LASTS else (b - a) / pd.Timedelta("1D") if a is not None and b is not None and b > a else None


def own(t):
    """the rule's own prices: (stop, what kind, target)"""
    p = t.get("plan") or {}
    if t["rule"] in OWN_LINE:
        m = re.search(r"now ([\d.,]+) \(", p.get("out") or "")
        return (float(m[1].replace(",", "")) if m else None), "line", None
    goal = p.get("level") if t["rule"] in ("fifty_dip", "weak_close") else t.get("target")
    return t.get("stop"), "emergency" if t.get("stop_far") else "stop", goal


def normal(bars, before, days, step):
    """the market's normal move over that many days, as a share of price, from bars that had ended before the entry. None: too few of them"""
    d = bars[(bars.index + step <= before) & (bars.index >= before - pd.Timedelta(days=DAYS + (7 if step > pd.Timedelta("1h") else 0)))]
    if len(d) < (8 if step > pd.Timedelta("1h") else 100):
        return None
    return float(((d.h - d.l) / d.c).mean()) * math.sqrt(days / (step / pd.Timedelta("1D")))


def make(t, move):
    """the levels of one trade. move: the normal move as a share of price, or None"""
    e, d = t["entry"], 1 if t.get("side", "long") == "long" else -1
    stop, kind, goal = own(t)
    right = lambda x, way: x is not None and (x - e) * d * way > 0
    stop, goal = stop if right(stop, -1) else None, goal if right(goal, 1) else None       # a level already on the wrong side of the entry is no level
    risk = abs(e - stop) if stop and kind != "emergency" else STEP * move * e if move else None
    if risk is None and goal:
        risk = abs(goal - e) / 3                                                    # no prices to measure the market: a third of the way to its own target
        if not stop:
            kind = "third"
    if risk is None:
        return None
    L = dict(entry=e, side=d, risk=risk, stop_own=bool(stop), stop_kind=kind if stop or kind == "third" else "guide", stop=stop if stop and kind != "emergency" else max(e - d * risk, 0.), goal_own=bool(goal))
    if stop and kind == "emergency":
        L["emergency"] = stop
    L["tp"] = [e + (goal - e) * k / 3 for k in (1, 2, 3)] if goal else [max(e + d * risk * k, 0.) for k in (1, 2, 3)]
    L["tp"] = [float(x) for x in L["tp"]]
    return L


def ends(t, clock):
    if t["rule"] in OUT:
        return OUT[t["rule"]]
    due = ts(t.get("due"))
    return clock(due) if due is not None else "none, only price ends it"


def closes(t, L):
    """what really ends this trade"""
    r = t["rule"]
    if r in OWN_LINE:
        return OWN_LINE[r] + (", or 10 days" if r == "fifty_boom" else "")
    if r == "weak_close":
        return "the first day closing above the day before's high (TP3 to start with, it moves each day), or the time out"
    if r == "fifty_dip":
        return "a day closing above TP3, or the time out"
    if t.get("plan"):
        return f"{t['plan']['out']}; {t['plan']['gain']}"                           # as it was written before the entry
    if L["goal_own"] and L["stop_own"]:
        return "the stop loss, TP3 or the time out, whichever comes first"
    return "the time out" + (", or the emergency stop" if L.get("emergency") else "")


def lines(t, L, clock, indent="  ", move=None):
    """the block under a new trade"""
    side = "Paper long" if t.get("side", "long") == "long" else "Paper short"
    out = [f"{side}, entry: {px(t['entry'])}"]
    if L is None:
        stop, kind, _ = own(t)
        out += [f"Stop loss: {px(stop)}" + (" (the rule's own, for emergencies)" if kind == "emergency" else " (the rule's own)") if stop else "Stop loss: the rule itself has no stop, and no guide this time: prices to measure it were missing",
                "TP1, TP2, TP3: no guide this time, prices to measure them were missing"]
    else:
        out += [f"Stop loss: {px(L['emergency'])} (the rule's own, for emergencies only). Guide stop: {px(L['stop'])}" if L.get("emergency") else f"Stop loss: {px(L['stop'])} " + ("(the rule's own)" if L["stop_own"] else "(guide, the rule itself has no stop)")]
        out += [f"TP{k + 1}: {px(x)} " + ("(the rule's own target)" if L["goal_own"] and k == 2 else "(guide)") for k, x in enumerate(L["tp"])]
    out += [f"Time out: {ends(t, clock)}"]
    if L is not None or t.get("plan"):
        out += [f"What really closes it: {closes(t, L)}"]
    out += [x for x in [moves.words(move, t.get("side", "long"))] if x]
    return "\n".join(indent + x for x in out)


def short(t, L, clock):
    """one trade in two lines, for a run that opened many"""
    side = "Paper long" if t.get("side", "long") == "long" else "Paper short"
    if L is None:
        return f"{side} {px(t['entry'])}, stop loss {px(own(t)[0]) if own(t)[0] else 'not measured'}, TP1 to TP3 not measured, time out {ends(t, clock)}"
    stop = (f"actual emergency stop {px(L['emergency'])}, guide stop {px(L['stop'])}" if L.get("emergency")
            else f"stop {px(L['stop'])} ({'actual' if L['stop_own'] else 'guide only'})")
    tps = ", ".join(f"TP{i+1} {px(v)} ({'actual target' if i==2 and L['goal_own'] else 'guide only'})" for i,v in enumerate(L["tp"]))
    return f"{side} {px(t['entry'])}, {stop}, {tps}, time out {ends(t, clock)}"


# ---------------------------------------------------------------- what price touched
def walk(r, bars, upto, now=None, always_open=False):
    """go through finished 5-minute (or longer) bars not seen yet. r: the kept row of one trade; its levels stay as they are
    A bar that ends after `upto` (the close of the trade) is left out: what it shows may have come after the close.
    always_open: a market that never shuts, so a missing bar is a hole. The walk waits there for later runs, and after two days goes on and says so"""
    L, scale, step = r["levels"], r.get("scale") or 1., pd.Timedelta(r["bar"])
    d, seen = L["side"], ts(r["seen"])
    for at, b in bars[(bars.index >= seen) & (bars.index + step <= upto)].iterrows():
        if always_open and at > ts(r["seen"]):
            if at - ts(r["seen"]) < step and step > FIVE:
                pass                                                                # the first hourly bar after a 5-minute one starts at the full hour
            elif now is None or now - ts(r["seen"]) <= WAIT:
                break
            r["holes"] = r.get("holes", 0) + 1
        hi, lo = float(b.h) * scale, float(b.l) * scale
        up, dn = (hi, lo) if d == 1 else (lo, hi)
        r["best"], r["worst"] = max(r["best"], (up - L["entry"]) * d / L["risk"]), min(r["worst"], (dn - L["entry"]) * d / L["risk"])
        hit = [n for n, x in [("stop", L["stop"])] + [(f"tp{k + 1}", v) for k, v in enumerate(L["tp"])]
               if n not in r["touched"] and ((dn - x) * d <= 0 if n == "stop" else (up - x) * d >= 0)]
        for n in hit:                                                               # the stop stands first in the list
            r["touched"][n] = at.isoformat()
            r["order"].append(n)
        if "stop" in hit and len(hit) > 1:
            r["unclear"], r["unclear_bar"] = True, r["bar"]
        r["seen"] = (at + pd.Timedelta(r["bar"])).isoformat()
        shut_at = float(b.c) * scale
        if "best_close" not in r:                                                   # the entry counts as the first best close
            r["best_close"], r["best_close_at"] = L["entry"], at.isoformat()
        if (shut_at - r["best_close"]) * d > 0:
            r["best_close"], r["best_close_at"] = shut_at, r["seen"]
        r["last_close"] = shut_at
    r["best"], r["worst"] = round(r["best"], 3), round(r["worst"], 3)
    return r


def reached(r):
    """in words, for the message when the trade closes"""
    if not r or not r.get("complete") or not r.get("levels") or r.get("no_prices"):
        return None
    holes = " Some prices were missing, so a touch may not show here." if r.get("holes") else ""
    if not r["order"]:
        return "On the way it touched none of the levels" + (" in the prices there were." if holes else ".") + holes
    L = r["levels"]
    names = {"stop": "the stop loss" if L.get("stop_own") and L.get("stop_kind") != "emergency" else "the guide stop", "tp1": "guide TP1", "tp2": "guide TP2", "tp3": "actual TP3 target" if L.get("goal_own") else "guide TP3"}
    o = [names[x] for x in r["order"]]
    s = "On the way it touched " + (o[0] if len(o) == 1 else f"{o[0]} first, then {', '.join(o[1:])}") + "."
    return s + (f" Two came within {'an hour' if r.get('unclear_bar', r.get('bar')) == '1h' else '5 minutes'}, so the stop is counted first." if r.get("unclear") else "") + holes


def stalled(t, r, days):
    """an open trade that was at least one step ahead and has had no new best close for a quarter of its time (moves.py). Information only"""
    wait = moves.patience(t, days)
    if wait is None or not r.get("levels") or r.get("stall") or "best_close" not in r or r["best"] < 1:
        return False
    return ts(r["seen"]) - ts(r["best_close_at"]) >= wait


def thirds(t, r):
    """crash buys only, a record beside the real exit: a third sold at each of TP1, TP2 and TP3, whatever is left at the real exit. In %, same costs as the real one"""
    L, e = r.get("levels"), t["entry"]
    if t["rule"] != "fifty_crash" or not L or r.get("no_prices") or not t.get("exit") or t.get("result") is None:
        return None
    end = t["exit"] / e - 1
    got = [(x / e - 1) if f"tp{k + 1}" in r["touched"] else end for k, x in enumerate(L["tp"])]
    return round(t["result"] + 100 * (sum(got) / 3 - end), 3)


# ---------------------------------------------------------------- prices
class Prices:
    """bars for any market of the paper books: a frame with h, l, c. Raises when there are none"""

    def __init__(self, now):
        self.now, self.M, self.kept = pd.Timestamp(now), None, {}

    def __call__(self, t, tf, n):
        k = (t["market"], tf, n)
        if k not in self.kept:
            self.kept[k] = self._get(t, tf, n)
        return self.kept[k]

    def _get(self, t, tf, n):
        import httpx
        m = t["market"]
        if m in FUND:
            r = dict(interval="1d", range="3mo" if n <= 60 else "5y") if tf == "1d" else dict(interval="5m", range="1mo")
            j = httpx.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{FUND[m]}", params=r, headers={"User-Agent": "Mozilla/5.0"}, timeout=20).json()["chart"]["result"][0]
            q = j["indicators"]["quote"][0]
            d = pd.DataFrame(dict(h=q["high"], l=q["low"], c=q["close"]), index=pd.to_datetime(j["timestamp"], unit="s", utc=True)).dropna()
            return d[~d.index.duplicated(keep="last")]
        if m in ("Gold", "Silver"):
            okx = {"Gold": "XAU-USDT-SWAP", "Silver": "XAG-USDT-SWAP"}[m]
            q, x = dict(instId=okx, bar={"1h": "1H", "1d": "1Dutc"}.get(tf, tf), limit=str(min(n, 300))), []
            while True:
                y = httpx.get("https://www.okx.com/api/v5/market/candles", params=q, timeout=20).json()["data"]
                x += y
                if len(x) >= n or len(y) < 300:                                     # enough, or no more to have (1,440 at most)
                    break
                q["after"] = y[-1][0]
            d = pd.DataFrame([[int(a[0])] + [float(v) for v in a[2:5]] for a in x if a[8] == "1"], columns=["t", "h", "l", "c"]).sort_values("t").set_index("t")
            d.index = pd.to_datetime(d.index, unit="ms", utc=True)
            return d
        from edges.bots.exchange_binance import MarketData
        self.M = self.M or MarketData()
        k = 1000. if t.get("sym", "").startswith("1000") or (not t.get("sym") and m in THOUSAND) else 1.
        d = self.M.history(t.get("sym") or ("1000" if k > 1 else "") + m + "USDT", tf, n, int(self.now.timestamp() * 1000))
        return d[["h", "l", "c"]] / k


THOUSAND = {"PEPE", "SHIB", "BONK", "FLOKI", "LUNC"}


def measure(t, get):
    """the levels of a new trade, only from prices before its entry"""
    days, (stop, kind, goal) = lasts(t), own(t)
    fund = t["market"] in FUND
    move = None
    if t["rule"] == "fifty_crash":
        try:
            b, a = get(t, "5m", 24), ts(t["opened"])
            b = b[(b.index + FIVE <= a) & (b.index >= a - pd.Timedelta("65min"))]
            move = float((b.h.max() - b.l.min()) / t["entry"]) / 3 / STEP if len(b) >= 10 else None
        except Exception as e:
            print(f"levels: {t['market']}: no prices to measure with: {type(e).__name__}")
    elif not (stop and kind != "emergency") and days:
        try:
            opened, now = ts(t["opened"]), getattr(get, "now", None) or pd.Timestamp.now(tz="UTC")
            b = get(t, "1d" if fund else "1h", 60 if fund else min(DAYS * 24 + 24 + max(0, int((now - opened) / pd.Timedelta("1h"))), 1400))      # also for a trade that has been open for weeks
            move = normal(b, opened.floor("D") if fund else opened, days, pd.Timedelta("1D" if fund else "1h"))
        except Exception as e:
            print(f"levels: {t['market']}: no prices to measure with: {type(e).__name__}")
    return make(t, move)


def over_long(t, over, now):
    """a trade that ended a while ago needs no reading any more"""
    return over and now - ts(t["closed"]) > pd.Timedelta("1h")


def update(root, out, shut, now, get=None, seconds=90, new=()):
    """set the levels of new trades and follow the open and the just closed ones. Returns {id: row}. Never raises for one trade's sake"""
    f = Path(root) / "alerts" / "levels.json"
    J = json.loads(f.read_text(encoding="utf-8")) if f.exists() else dict(about="Levels shown beside each paper trade and what price touched first. For display and a later test only: no rule trades by them.", trades={})
    T, now, get, t0, begun = J["trades"], pd.Timestamp(now), get or Prices(now), time.monotonic(), f.exists()
    todo = [(t, False) for t in out] + [(t, True) for t in shut if (t["id"] in T and not T[t["id"]].get("complete")) or t["id"] in new]
    todo.sort(key=lambda x: x[0]["id"] in T)                                        # new ones first: their message is about to go out
    for t, over in todo:
        try:
            r, late = T.get(t["id"]), time.monotonic() - t0 > seconds
            if r is None or (r["levels"] is None and not late):
                again = r is not None
                r = T[t["id"]] = dict(rule=t["rule"], market=t["market"], opened=str(t["opened"]), levels=make(t, None) if late else measure(t, get), seen=ts(t["opened"]).ceil("5min").isoformat(),
                                      scale=t["entry"] / t["fund_entry"] if t.get("fund_entry") else 1., bar="5min", best=0., worst=0., touched={}, order=[])
                if again or not begun or t["id"] not in new:
                    r["set_later"] = now.isoformat()                                # not on the message of its opening. Set from prices before its entry all the same
            if "move" not in r and r["levels"] is not None and not over_long(t, over, now) and not late:      # also once for a trade that was open before this was kept
                try:
                    r["move"] = moves.measure(t, get, ts(t["opened"]))
                except Exception as e:                                              # an extra: the levels stand without it
                    print(f"levels: {t['market']}: the move could not be measured: {type(e).__name__}: {e}")
            if r["levels"] is not None and not late:
                end = min(ts(t["closed"]), now) if over and t.get("closed") else now
                n, long_ago = int((now - ts(r["seen"])) / FIVE) + 1, t["market"] not in FUND | {"Gold": 1, "Silver": 1}
                if ts(r["seen"]) + FIVE <= end:
                    tf = "1h" if long_ago and n > 1400 else "5m"
                    r["bar"] = "1h" if tf == "1h" else "5min"
                    b = get(t, tf, min(n // 12 + 2 if tf == "1h" else n + 2, 1400))
                    walk(r, b[b.index + pd.Timedelta(r["bar"]) <= now], end, now, long_ago)
            if over and r["levels"] is not None and not late:
                left, none_yet = ts(t["closed"]) - ts(r["seen"]), ts(r["seen"]) == ts(t["opened"]).ceil("5min")
                if left >= (pd.Timedelta(r["bar"]) if long_ago else FIVE) and (long_ago or none_yet):
                    if now - ts(t["closed"]) <= WAIT:
                        raise LookupError("prices up to the close are not all there yet")
                    r["no_prices"] = none_yet
                if long_ago and left >= FIVE:
                    r["holes"] = r.get("holes", 0) + 1
            if not over and stalled(t, r, lasts(t)):
                r["stall"] = now.isoformat()
            if over and (not late or r["levels"] is None):
                r.update(complete=True, closed=str(t["closed"]), why=t.get("why"), result=t.get("result"))
                if thirds(t, r) is not None:
                    r["thirds"] = thirds(t, r)
        except Exception as e:                                                      # no price this time: the next run goes on from where it stopped
            print(f"levels: {t.get('market')}: {type(e).__name__}: {e}")
            r = T.get(t["id"])
            if r and over and now - ts(t["closed"]) > WAIT:
                r.update(complete=True, closed=str(t["closed"]), no_prices=True)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_name(f.name + ".tmp")
    tmp.write_text(json.dumps(J, indent=0, ensure_ascii=False), encoding="utf-8")
    tmp.replace(f)
    return T
