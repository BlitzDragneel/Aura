"""Paper trades as short Telegram messages for the owner's private chat (nobody else's, and never the channel).

  python -m edges.alerts.paper_trades <state_dir>                      look for trades opened or closed since the last run
  python -m edges.alerts.paper_trades <state_dir> --answer FILE        mark what the Live API says it delivered

It only reads the paper books and writes <state_dir>/alerts/paper.json. The paper bot's job commits that file, calls the
Live API's /alerts/paper with the commit, and commits the answer. Each message has an id and a state: "new" (to send) -> "sent"; "unknown" when delivery is uncertain (it may have gone
out, so it is not sent again; the evening summary covers it); "too old" after 3 hours. Recovered historical trades are
recorded but not broadcast as new entries. The delivery API deduplicates while awake; no exactly-once guarantee across restarts. All trades of one run go in one message. Evening summary: first run
after 8 PM in Trinidad.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import sys
from pathlib import Path

from edges.alerts import levels, moves, plans
from edges.bots import entry_audit

MARK = "\U0001F4C4 Paper"
UTC, LOCAL = dt.timezone.utc, dt.timezone(dt.timedelta(hours=-4))          # Trinidad has no summer time
FIXED = dt.datetime(2026, 12, 24, 2, 45, tzinfo=UTC)                       # from here on the bot runs on time
SPLIT, MAX_AGE_H, EVENING, FULL = 3500, 3, 20, 4               # FULL: with more new trades than this in one run, each plan is one line
RULES = {"upscout_watch": "UpScout", "panic_h1": "Panic bounce, 1-hour", "panic_h3": "Market panic, 1-hour",
         "panic5m_watch": "Panic bounce, 5-minute", "panic15m_watch": "Panic bounce, 15-minute",
         "breadth15m_watch": "Market panic, 15-minute", "climax_a": "Climax reversal", "btc_gold_invvol": "Bitcoin and gold mix",
         "oi_move": "Gold and silver, open interest"}
QUIET = json.loads(Path(__file__).with_name("quiet.json").read_text(encoding="utf-8"))      # rules that are recorded but not sent
UNREAD = []                                                                # books that could not be read in this run
VENUE = {"okx-swap": "OKX", "gate-futures": "Gate", "binance": "Binance"}
WHY = {"time": "time was up", "stop": "hit the stop", "target": "hit the target", "kill": "switched off"}


def when(x):
    if x is None or x == "":
        return None
    if isinstance(x, (int, float)):
        return dt.datetime.fromtimestamp(x / 1000, UTC)
    t = dt.datetime.fromisoformat(str(x).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=UTC)


def recent_event(row, field, now):
    """A recovered historical fill is not a fresh paper event, even if first discovered now."""
    try:
        event = when(row.get(field))
    except (OverflowError, OSError, ValueError, TypeError):
        return False
    late = row.get("entry_late_min" if field == "opened" else "exit_late_min")
    if isinstance(late, (int, float)) and late > MAX_AGE_H * 60:
        return False
    return event is not None and dt.timedelta(0) <= now - event <= dt.timedelta(hours=MAX_AGE_H)


def price(p):
    if not isinstance(p, (int, float)) or isinstance(p, bool) or not math.isfinite(p) or p < 0:
        return "?"
    if p >= 1000:
        return f"{p:,.0f}"
    return f"{p:.{max(2, 3 - int(math.floor(math.log10(abs(p)))))}f}" if p else "0"


def clock(t, now):
    t, n = t.astimezone(LOCAL), now.astimezone(LOCAL)
    h = t.strftime("%I:%M %p").lstrip("0")
    return h if t.date() == n.date() else f"{t:%b} {t.day}, {h}"


def hushed(t):
    """a rule that is kept off Telegram. A trade that was announced before the list began still gets its closing message"""
    return t["rule"] in QUIET["rules"] and when(t["opened"]) >= when(QUIET["since"])


def coin(sym):
    s = sym[:-4] if sym.endswith("USDT") else sym
    return s[4:] if s.startswith("1000") else s


def instrument_context(t):
    """Paper display unit is not an executable contract quote or certified venue ID."""
    sym = t.get("sym")
    if not sym:
        return "  Instrument/venue not independently verified; paper reference only.\n"
    source = t.get("fill_source") or "unknown source"
    scale = t.get("scale", 1)
    if scale == 1000:
        raw = t.get("raw_entry")
        raw_text = f"{raw:.12g}" if type(raw) in (int, float) and math.isfinite(raw) else "unknown"
        exit_px = t.get("raw_exit")
        raw_exit = f"; raw recorded exit {exit_px:.12g}" if type(exit_px) in (int, float) and math.isfinite(exit_px) else ""
        return (f"  Recorded symbol: {sym} ({source}); prices below are normalized per-token references (/1000). "
                f"Raw ledger entry {raw_text}{raw_exit}; not an executable quote.\n")
    return f"  Recorded symbol: {sym} ({source}); paper reference only, not an executable quote.\n"


def order_reference(o):
    sym, raw = o["sym"], o["price"]
    k = 1000 if sym.startswith("1000") else 1
    if k == 1000:
        return f"{sym} raw ledger quote {raw:.12g} (per-token display {price(raw / k)})"
    return f"{sym} paper reference {price(raw)}"


# ---------------------------------------------------------------- the paper books
def bot_book(root):
    f = Path(root) / "home" / "state.json"
    if not f.exists():
        return [], []
    d = json.loads(f.read_text(encoding="utf-8"))
    if d.get("mode") not in (None, "paper"):
        return [], []
    g = f.with_name("entry_audit.json")
    late = json.loads(g.read_text(encoding="utf-8"))["trades"] if g.exists() else {}      # what the older trades cost when they were really found

    def row(p):
        size = (p.get("qty") or 0) * (p.get("entry") or 0)
        x1000 = 1000 if p["sym"].startswith("1000") else 1
        res = None if p.get("pnl_usdt") is None or not size else 100 * p["pnl_usdt"] / size
        near = p.get("entry_now_price") or (late.get(p["id"]) or {}).get("price")
        got = 100 * p["pnl_now_usdt"] / size if p.get("pnl_now_usdt") is not None and size else entry_audit.follow(p, late.get(p["id"]))
        return dict(id=p["id"], rule=p["strategy"], market=coin(p["sym"]), sym=p["sym"], side=p["side"], entry=p["entry"] / x1000,
                    stop=p["stop_price"] / x1000 if p.get("stop_price") else None,
                    stop_far=bool(p.get("stop_price")) and abs(p["stop_price"] / p["entry"] - 1) > .3,
                    target=p["target_price"] / x1000 if p.get("target_price") is not None else None, due=p.get("exit_due"), opened=p.get("entry_acted_at") or p.get("entry_time"),
                    closed=p.get("exit_acted_at") or p.get("exit_time"), result=res, why=p.get("exit_reason"), plan=p.get("plan"),
                    exit=p["exit"] / x1000 if p.get("exit") else None,
                    raw_entry=p["entry"], raw_exit=p.get("exit"), scale=x1000,
                    raw_quote=p.get("entry_now_price"), settlement_pending=p.get("settlement_pending"),
                    # Original reported fill/bar and detection are independent clocks. Keep the
                    # original display clock for historical summaries, not for fresh classification.
                    fill_at=p.get("entry_time"), detected_at=p.get("entry_acted_at"),
                    fill_bar=p.get("entry_bar"), fill_tf=p.get("tf"),
                    fill_source=p.get("entry_source"), paper_record=(isinstance(p.get("exchange_ids"), dict) and p["exchange_ids"].get("paper") is True),
                    # Do not use the legacy audit's fallback quote for timing eligibility.
                    quote_price=(p["entry_now_price"] / x1000 if type(p.get("entry_now_price")) in (int, float) else None),
                    quote_source=p.get("entry_now_source"), quote_received_at=p.get("entry_quote_received_at"),
                    entry_kind=p.get("entry_kind"),
                    entry_late_min=p.get("entry_late_min"), exit_late_min=p.get("exit_late_min"),
                    entry_reach=p["entry_reach_price"] / x1000 if p.get("entry_reach_price") else None,
                    order=p.get("entry_kind") == "limit", order_at=p.get("order_written_at"), fill_until=p.get("fill_until"),
                    now_price=near / x1000 if near else None, venue=VENUE.get(p.get("entry_now_source") or p.get("entry_source")), follow=got)
    def is_paper(p):
        ids = p.get("exchange_ids")
        return ids is None or (isinstance(ids, dict) and ids.get("paper") is True)
    return [row(p) for p in d["positions"].values() if is_paper(p)], [row(p) for p in d["closed"] if is_paper(p)]


def metals_book(root):
    out, shut = [], []
    for a, name in (("XAU", "Gold"), ("XAG", "Silver")):
        f = Path(root) / "watch" / f"oi_move_okx_{a}.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        for o, to in ([(d.get("open"), out)] if d.get("open") else []) + [(x, shut) for x in d.get("closed") or []]:
            if o.get("entry") is None:
                continue
            to.append(dict(id=f"oi-{a}-{o['bar']}", rule="oi_move", market=name, side="long" if o["dir"] == 1 else "short",
                           entry=o["entry"], stop=o.get("stop"), stop_far=False, target=o.get("target"),
                           due=o["entry_t"] + 4 * 3600_000, opened=o["entry_t"], closed=o.get("exit_t"), result=o.get("net_pct"), why=o.get("why"), plan=o.get("plan"), exit=o.get("exit")))
    return out, shut


def extra_books(root):
    """Any other paper book saved as state/books/<name>.json: {"rule","title","open":[...],"closed":[...]} in the same rows."""
    out, shut = [], []
    for f in sorted((Path(root) / "books").glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            RULES.setdefault(d["rule"], d.get("title", d["rule"]))
            a, b = [dict(x, rule=d["rule"]) for x in d.get("open") or []], [dict(x, rule=d["rule"]) for x in d.get("closed") or []]
        except (KeyError, ValueError, TypeError, OSError) as e:             # one unreadable book must not silence the other books
            print(f"paper messages: {f.name} could not be read: {type(e).__name__}: {e}")
            UNREAD.append(f.name)
            continue
        out += a
        shut += b
    return out, shut


def books(root):
    out, shut = [], []
    UNREAD.clear()
    for fn in (bot_book, metals_book, extra_books):
        try:
            a, b = fn(root)
            out += a
            shut += b
        except (KeyError, ValueError, TypeError, OSError) as e:             # one unreadable book must not silence the others
            print(f"paper messages: {fn.__name__} could not be read: {type(e).__name__}: {e}")
            UNREAD.append(fn.__name__)
    return out, shut


def waiting_for(root, now):
    """(quiet rules left out) what each rule is close to buying, with the price or time that would set it off: one line a rule"""
    root, L = Path(root), []

    def load(p):
        f = root / p
        return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    for f in sorted((root / "books").glob("fifty_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        w = d.get("waiting") or {}
        if d.get("finished"):
            L.append(f"{d['title']}: this pretend 50 has ended")
        elif w.get("list") or w.get("none"):
            L.append(f"{d['title']}: " + ("; or ".join(w["list"]) if w.get("list") else w["none"]) + (f"; and {w['more']} more further away" if w.get("more") else ""))
    if (root / "books" / "fifty_trend.json").exists() and not (root / "books" / "fifty_crash.json").exists():       # its own job saves its first look a minute later
        L.insert(0, "Crash buy, HIGH RISK pretend 50: at least 6 of 29 coins fall about 7% or more within an hour")
    by = {}
    for o in waiting_orders(root):
        if o["strategy"] not in QUIET["rules"] and o.get("price") and when(o.get("expires_at")) and when(o["expires_at"]) > now:
            by.setdefault(o["strategy"], []).append(f"{order_reference(o)} before {clock(when(o['expires_at']), now)}")
    L += [f"{name(r)}: {'; or '.join(x[:3])}" for r, x in sorted(by.items())]
    looks = sorted((root / "alarm" / "looks").glob("*.json"))
    if looks:
        x = json.loads(looks[-1].read_text(encoding="utf-8"))
        x = [r for r in (x if isinstance(x, list) else next((v for v in x.values() if isinstance(v, list)), [])) if (r.get("look") or {}).get("upscout")]
        if x and now - when(x[-1]["look"]["looked_at"]) < dt.timedelta(hours=24):
            u = x[-1]["look"]["upscout"]
            if u.get("best"):
                c, s = max(u["best"].items(), key=lambda i: i[1])
                L.append(f"UpScout: a coin's score reaches {u['needs']:.0%} (closest {clock(when(x[-1]['look']['looked_at']), now)}: {c}, {s:.0%})")
    m = (load("books/weak_close.json") or {}).get("markets") or {}
    if m:
        L.append("Weak close: " + "; ".join(f"{k} is held until it closes above the day before's high" if s.get("open") else f"{k} closes in the lowest fifth of its day" for k, s in m.items()))
    if (root / "books" / "month_end_bonds.json").exists():
        from edges.bots.month_end_bonds import START, window
        day = now.astimezone(LOCAL).date()
        for _ in range(3):
            a, b = window(str(day))
            if a >= max(START, str(now.astimezone(LOCAL).date())):
                L.append(f"Month-end bonds, both sets: buys at the close of {dt.date.fromisoformat(a):%b} {dt.date.fromisoformat(a).day}, sells {dt.date.fromisoformat(b):%b} {dt.date.fromisoformat(b).day}")
                break
            day = (day.replace(day=1) + dt.timedelta(days=32)).replace(day=1)
    return L


# ---------------------------------------------------------------- the words
def record(shut, rule, since=None, key="result"):
    r = [t[key] for t in shut if t["rule"] == rule and t.get(key) is not None and (since is None or when(t["opened"]) >= since)]
    if not r:
        return None
    return dict(n=len(r), avg=sum(r) / len(r), won=100 * sum(x > 0 for x in r) / len(r))


def said(r):
    return f"{r['n']} trade{'s' if r['n'] != 1 else ''}, {r['avg']:+.2f}% average, {r['won']:.0f}% won"


def reachable(shut, rule, since=None):
    """the same trades using detection-time estimates, and how many of them that is known for"""
    a, b = record(shut, rule, since), record(shut, rule, since, "follow")
    return f" Estimated from bot detection price: {b['avg']:+.2f}%" + (f" ({b['n']} of {a['n']} priced)" if b["n"] < a["n"] else "") + "." if a and b else ""


def offer(t, at):
    """is the entry still to be had: a waiting order fills hours after it was set, and the market has moved on by the time the message goes out"""
    x, on = t.get("now_price"), f" on {t['venue']}" if t.get("venue") else ""
    gap = f"{price(x)} ({100 * (x / t['entry'] - 1):+.1f}%)" if x and t.get("entry") else None
    if t.get("order"):
        set_at = f" set {at(t['order_at'])}" if t.get("order_at") else ""
        done = f", filled some time before {at(t['fill_until'])}" if t.get("fill_until") else ", already filled"
        return f"  That entry is a waiting order{set_at}{done}{on}. " + (f"Recorded comparison price (not live): {gap}." if gap else "The price now may be different.") + "\n"
    return f"  Recorded comparison price{on} (not live): {gap}.\n" if gap else ""


def name(rule):
    return RULES.get(rule, rule.replace("_", " "))


def opened_line(t, now, short=False, lv=None, move=None):
    """Entry, levels and the plan as written before the entry; expose the age of the paper fill."""
    p, at = t.get("plan"), lambda x: clock(when(x), now)
    stamp = f"  Paper event: {at(t['opened'])} Trinidad"
    if t.get("fill_at") and t.get("detected_at"):
        try:
            stamp = f"  Recorded paper fill: {at(t['fill_at'])}; discovered: {at(t['detected_at'])} Trinidad"
        except (TypeError, ValueError, OverflowError):
            pass
    late = t.get("entry_late_min")
    if isinstance(late, (int, float)) and late > 15:
        stamp += f"; recorded price was {late:.0f} min old"
        if t.get("entry_reach") is not None:
            stamp += f", observed then {price(t['entry_reach'])}"
    stamp = offer(t, at) + stamp
    if short:
        at_move = f"  {moves.words(move, t.get('side', 'long'))}.\n" if move else ""
        return f"• {t['market']} {levels.short(t, lv, at)}\n{instrument_context(t)}{at_move}{stamp}.\n  {name(t['rule'])}" + (f": {p['why']}." if p else ".")
    block = f"• {t['market']} {t['side']}\n{instrument_context(t)}{levels.lines(t, lv, at, move=move)}\n{stamp}.\n  Rule: {name(t['rule'])}."
    if p:
        block += f" Original paper plan (not an order instruction): {p['enters']}.\n  Why: {p['why']}.\n  At risk: {p['risk']}.\n  Rule so far: {p['record']}."
    return block


def closed_line(t, shut, sofar=True, lv=None):
    r = record(shut, t["rule"])
    v = t.get("verdict") or plans.verdict(t)
    held = "".join(f"  {x}\n" for x in (v, levels.reached(lv)) if x)
    res = "result unknown" if t.get("result") is None else f"{t['result']:+.2f}%"
    way = f"  Entry {price(t['entry'])}, closed at {price(t['exit'])}.\n" if t.get("exit") and t.get("entry") else ""
    if t.get("follow") is not None and t.get("result") is not None and abs(t["follow"] - t["result"]) >= .05:
        way += f"  Estimated from bot detection price: {t['follow']:+.2f}%.\n"
    if lv and lv.get("thirds") is not None:
        held += f"  Sold in thirds at TP1, TP2 and TP3 it would have made {lv['thirds']:+.2f}% (a side record, not the rule).\n"
    line = f"• {t['market']} {t['side']} {res} ({WHY.get(t.get('why'), t.get('why') or 'closed')})\n{instrument_context(t)}{way}{held}"
    return line + f"  {name(t['rule'])} so far: {said(r) if r else 'no finished trades'}.{reachable(shut, t['rule'])}" if sofar else line.rstrip("\n")


def pieces(head, blocks, tail):
    """One message, or several only when Telegram's length limit forces it."""
    out, cur = [], head
    footer = "\n\n" + tail
    for b in blocks:
        if len(cur) + len(b) + len(footer) + 1 > SPLIT:
            out.append(cur + footer)
            cur = head + " (more)"
        cur += "\n" + b
    return out + [cur + footer]


def stalled_line(t, r, now):
    """information about an open trade: it was ahead and has made no new best close for a while"""
    d, L = 1 if t.get("side", "long") == "long" else -1, r["levels"]
    pct, top = lambda x: f"{100 * (x / L['entry'] - 1) * d:+.2f}%", L["entry"] + d * r["best"] * L["risk"]
    wait = moves.patience(t, levels.lasts(t))
    long = f"{wait / dt.timedelta(days=1):.0f} days" if wait >= dt.timedelta(days=2) else f"{wait / dt.timedelta(hours=1):.0f} hour{'s' if wait > dt.timedelta(hours=1) else ''}"
    stop_line = (f"Actual emergency stop: {price(L['emergency'])}; guide stop: {price(L['stop'])}"
                 if L.get("emergency") else f"Stop: {price(L['stop'])} ({'actual' if L['stop_own'] else 'guide only'})")
    tps = ", ".join(f"TP{i+1} {price(v)} ({'actual target' if i==2 and L['goal_own'] else 'guide only'})" for i,v in enumerate(L["tp"]))
    return (f"• {t['market']} {t['side']}: no new best close for {long}.\n{instrument_context(t)}"
            f"  Entry {price(L['entry'])}, best price {price(top)} ({pct(top)}), recorded comparison {price(r['last_close'])} ({pct(r['last_close'])}).\n"
            f"  {stop_line}. {tps}.\n  Rule: {name(t['rule'])}. It stays in until: {levels.closes(t, L)}.")


def stalled_text(rows, now):
    return pieces(f"{MARK} trade{'s' if len(rows) > 1 else ''} stalled, still open", [stalled_line(t, r, now) for t, r in rows],
                  "Information only: in tests, getting out on a stall did not earn more, so no rule acts on it.\nNo real money.")


def trades_text(new, done, shut, now, lv=None):
    a = [f"{len(new)} opened"] * bool(new) + [f"{len(done)} closed"] * bool(done)
    one = len(new) + len(done) == 1
    head = f"{MARK} trade {'opened' if new else 'closed'}" if one else f"{MARK} trades: {', '.join(a)}"
    done = sorted(done, key=lambda t: t["rule"])                            # the rule's record once, under its last trade
    ends, lv = {t["rule"]: t["id"] for t in done}, lv or {}
    lev = lambda t: (lv.get(t["id"]) or {}).get("levels")
    blocks = ([] if one or not new else ["\nOpened"]) + [opened_line(t, now, len(new) > FULL, lev(t), (lv.get(t["id"]) or {}).get("move")) for t in new] + ([] if one or not done else ["\nClosed"]) + [closed_line(t, shut, ends[t["rule"]] == t["id"], lv.get(t["id"])) for t in done]
    tail = "Lines marked guide are only a yardstick, not a signal: the rule does not trade by them.\n" if new else ""
    return pieces(head, blocks, tail + "No real money.")


def earned_back(shut, rule):
    """100 new ended trades since the rule went quiet, above zero after costs with t 2 or more by day (quiet.json, back_when)"""
    r = [t for t in shut if t["rule"] == rule and hushed(t) and t.get("result") is not None]
    if len(r) < 100:
        return False
    avg, by = sum(t["result"] for t in r) / len(r), {}
    for t in r:
        d = when(t["opened"]).date()
        by[d] = by.get(d, 0.) + t["result"] - avg
    k = len(by)
    return k > 1 and avg > 0 and avg >= 2 * math.sqrt(sum(x * x for x in by.values()) * k / (k - 1)) / len(r)


def quiet_text(shut, low, low_out, today):
    """the rules kept off Telegram, in three lines, so nothing is hidden"""
    old = [t["result"] for t in shut if t["rule"] in QUIET["rules"] and not hushed(t) and t.get("result") is not None]
    s = f"Kept quiet, still recorded: {', '.join(name(r) for r in sorted(QUIET['rules'], key=name))}."
    if old:
        s += f"\nBefore they went quiet: {len(old)} trade{'s' if len(old) != 1 else ''}, {sum(old) / len(old):+.2f}% average."
    s += f"\nSince then: " + (f"{len(low)} trade{'s' if len(low) != 1 else ''}, {sum(t['result'] for t in low) / len(low):+.2f}% average" if low else "no finished trades yet") + f" ({len(today)} closed today, {len(low_out)} open)."
    back = [name(r) for r in QUIET["rules"] if earned_back(shut, r)]
    return s + (f"\nWorth a new look, it has earned it back: {', '.join(back)}." if back else "")


def evening_text(out, shut, now, waiting=(), unread=()):
    end = now.astimezone(LOCAL).replace(hour=EVENING, minute=0, second=0, microsecond=0)
    beg = end - dt.timedelta(days=1)
    inn = lambda x: x is not None and beg <= x.astimezone(LOCAL) < end
    off = lambda t: t["rule"] in QUIET["rules"]
    low, low_out = [t for t in shut if hushed(t) and t.get("result") is not None], [t for t in out if hushed(t)]
    out = [t for t in out if not hushed(t)]
    o = [t for t in out + shut if inn(when(t["opened"])) and not hushed(t)]
    c = [t for t in shut if not hushed(t) and inn(when(t["closed"])) and t.get("result") is not None]
    head = f"{MARK} day, {end:%a %b} {end.day}: {len(o)} opened, {len(c)} closed"
    B = []
    if unread:
        B.append("Incomplete coverage: paper book(s) could not be read: " + ", ".join(sorted(unread)) + ". Counts may be incomplete.")
    if c:
        best, worst = max(c, key=lambda t: t["result"]), min(c, key=lambda t: t["result"])
        B.append(f"Today's closed trades: {sum(t['result'] for t in c) / len(c):+.2f}% average, {sum(t['result'] > 0 for t in c)} of {len(c)} won."
                 + (f"\nBest {best['market']} {best['result']:+.1f}%, worst {worst['market']} {worst['result']:+.1f}%." if len(c) > 1 else ""))
    coins = sorted({t["market"] for t in out})
    B.append(f"Open now: {len(out)}" + (f" ({', '.join(coins[:12])}{f' and {len(coins) - 12} more' if len(coins) > 12 else ''})" if out else ""))
    pending = sum(bool(t.get("settlement_pending")) for t in out)
    if pending:
        B.append(f"{pending} paper positions awaiting settlement evidence; not an executable open-trade count.")
    if waiting:
        B.append("\nPaper observations being watched (not entry instructions):")
        B += [f"• {x}" for x in waiting]
    B.append("\nEach rule since the bot runs on time (Dec 23):")
    rules = sorted({t["rule"] for t in out + shut if not off(t)}, key=name)
    fresh = [(r, record(shut, r, FIXED)) for r in rules]
    B += [f"• {name(r)}: {said(x)}.{reachable(shut, r, FIXED)}" for r, x in fresh if x] or ["• no finished trades yet"]
    B.append("\nBefore that, written down hours late, so nobody could have had these prices:")
    early = [t for t in shut if when(t['opened']) < FIXED]
    old = [(r, record(early, r)) for r in rules]
    B += [f"• {name(r)}: {said(x)}.{reachable(early, r)}" for r, x in old if x]
    if QUIET["rules"]:
        B.append("\n" + quiet_text(shut, low, low_out, [t for t in low if inn(when(t["closed"]))]))
    return pieces(head, B, "No real money. No rule here has passed for real trading.")


def waiting_orders(root):
    """the bot's buy orders that wait for a lower price (quiet rules left out)"""
    f = Path(root) / "home" / "state.json"
    d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    if d.get("mode") not in (None, "paper"):
        return []
    return [o for o in (d.get("orders") or {}).values() if (o.get("exchange_ids") is None or (isinstance(o.get("exchange_ids"), dict) and o["exchange_ids"].get("paper") is True)) and o.get("kind") == "limit" and o.get("price") and o["strategy"] not in QUIET["rules"]]


def orders_text(rows, now):
    """sent when an order is set, because the message that it filled comes too late to get its price"""
    def one(o):
        k = 1000 if o["sym"].startswith("1000") else 1
        ref = f" Recorded reference {price(o['ref_price'] / k)} ({100 * (o['price'] / o['ref_price'] - 1):+.1f}% to level)." if o.get("ref_price") else ""
        return f"• {o['side']} observation: {order_reference(o)}, expires {clock(when(o['expires_at']), now)}.{ref}\n  Rule: {name(o['strategy'])}." + (f" Why: {o['plan']['why']}." if o.get("plan") else "")
    return pieces(f"{MARK} waiting observation{'s' if len(rows) > 1 else ''}, not an order instruction", [one(o) for o in rows], "No real money.")


# ---------------------------------------------------------------- one run
def paper_entry_timing(new, done):
    """Retain each paper row's independent clocks, never invent missing evidence.
    
    Legacy receivers must always treat these new-format batches as history: they
    only know the acted clock. V3 receivers inspect original clocks and the recorded quote receipt.
    The metadata proves timing consistency of a paper record, not an executable fill.
    """
    if not new:
        return {}
    entries = [dict(id=t.get("id"), rule=t.get("rule"), instrument=t.get("sym"),
                    source=t.get("fill_source"), paper=t.get("paper_record"),
                    fill_at=t.get("fill_at"), detected_at=t.get("detected_at"),
                    bar_at=t.get("fill_bar"), tf=t.get("fill_tf"),
                    late_min=t.get("entry_late_min"), closed=bool(t.get("closed")),
                    entry_kind=t.get("entry_kind"), order_written_at=t.get("order_at"),
                    paper_price=t.get("raw_entry", t.get("entry")), quote_price=t.get("raw_quote", t.get("quote_price")),
                    price_unit="raw_recorded_quote", display_multiplier=t.get("scale", 1),
                    quote_source=t.get("quote_source"), quote_received_at=t.get("quote_received_at")) for t in new]
    return dict(timing_version=3, entry_clocks=entries, has_close=bool(done),
                first_open=min(when(t["opened"]) for t in new).isoformat(),
                last_open=max(when(t["opened"]) for t in new).isoformat(),
                recovered=True)  # old receiver is deliberately fail-closed


def run(root, now=None, get=None):
    now = now or dt.datetime.now(UTC)
    f = Path(root) / "alerts" / "paper.json"
    out, shut = books(root)
    first = not f.exists()
    m = json.loads(f.read_text(encoding="utf-8")) if not first else dict(v=1, open=[], closed=[], messages=[])
    know_o, know_c = set(m["open"]), set(m["closed"])
    local = now.astimezone(LOCAL)
    quiet = local.hour >= 23 or local.hour < 7                              # no sound at night

    def add(kind, texts, **timing):
        for i, t in enumerate(texts):
            m["messages"].append(dict(id=f"{kind}-{now:%Y%m%dT%H%M%S}-{i}", at=now.isoformat(), state="new", quiet=quiet, text=t, **timing))
    if first:
        add("test", [f"{MARK} trade TEST\nThis is only a test, no trade was made.\n\nFrom now on you get one message here each time the paper bot "
                     f"opens or closes trades, and a summary at 8 PM. Right now {len(out)} paper trades are open.\n\nNo real money."])
        m["evening"] = str(local.date() if local.hour >= EVENING else local.date() - dt.timedelta(days=1))
    else:
        found_closed = [t for t in shut if t["id"] not in know_c]
        # A book restored after downtime may contain old fills. The paper record/recap
        # still includes them, but the notification must never imply a fresh entry.
        done = [t for t in found_closed if recent_event(t, "closed", now)]
        new = [t for t in out + found_closed
               if t["id"] not in know_o and t["id"] not in know_c
               and recent_event(t, "opened", now)]
        try:                                                                # display-only level tracking stays independent of the alert
            lv = levels.update(root, out, shut, now, get, new={t["id"] for t in new})
        except Exception as e:
            print(f"paper messages: no levels: {type(e).__name__}: {e}")
            lv = {}
        new, done = [t for t in new if not hushed(t)], [t for t in done if not hushed(t)]
        if new or done:
            # Every chunk shares all entry metadata, so a single stale entry makes
            # the whole batch historical. Close notifications remain audible.
            add("trades", trades_text(new, done, shut, now, lv), **paper_entry_timing(new, done))
        try:
            wait_o = waiting_orders(root)
            fresh_o = [o for o in wait_o if o["id"] not in m["orders"] and when(o["expires_at"]) > now] if "orders" in m else []
            if fresh_o:
                add("orders", orders_text(fresh_o, now))
            m["orders"] = sorted(o["id"] for o in wait_o)
        except Exception as e:
            print(f"paper messages: no waiting orders: {type(e).__name__}: {e}")
        try:                                                                # an extra: a trade's own messages never wait for it
            slow = [(t, lv[t["id"]]) for t in out if not hushed(t) and (lv.get(t["id"]) or {}).get("stall") == now.isoformat()]
            if slow:
                add("stalled", stalled_text(slow, now))
        except Exception as e:
            print(f"paper messages: no stall note: {type(e).__name__}: {e}")
        if local.hour >= EVENING and m.get("evening") != str(local.date()):
            try:
                wait = waiting_for(root, now)
            except Exception as e:                                          # the list is an extra: the summary goes out without it
                print(f"paper messages: no waiting list: {type(e).__name__}: {e}")
                wait = []
            add("evening", evening_text(out, shut, now, wait, UNREAD))
            m["evening"] = str(local.date())
    have, gone = {t["id"] for t in out}, {t["id"] for t in shut}             # a book that could not be read forgets nothing, and nothing goes out twice
    # Preserve observed open ids until their close is explicitly recorded, even
    # if a source temporarily disappears rather than raising a read error.
    m["open"] = sorted((have | know_o) - gone)
    m["closed"] = m["closed"] + [t["id"] for t in shut if t["id"] not in know_c]
    for x in m["messages"]:
        if x["state"] == "new" and x["id"].startswith("test-"):
            x.update(at=now.isoformat(), quiet=quiet)                       # the test waits until the messenger is ready for it
        if x["state"] == "new" and now - when(x["at"]) > dt.timedelta(hours=MAX_AGE_H):
            x["state"] = "too old"
    m["messages"] = m["messages"][-200:]
    save(f, m)
    return m


def answer(root, reply_file):
    """Mark what was delivered. No readable answer: it may have gone out, so it is never sent again."""
    f = Path(root) / "alerts" / "paper.json"
    m = json.loads(f.read_text(encoding="utf-8"))
    try:
        raw = Path(reply_file).read_text(encoding="utf-8")
        a = json.loads(raw)
    except (OSError, ValueError):
        raw, a = "", None
    waiting = [x for x in m["messages"] if x["state"] == "new"]
    # Only a definite refusal or a known error raised before any sends is safe to retry.
    # A missing/partial/malformed answer (including proxy errors) may follow a delivered message.
    pre_send_errors = {"no channel configured on this service", "no paper messages at that commit", "that file is not readable"}
    def reported(key):
        items = a.get(key) if isinstance(a, dict) else None
        return set(v for v in items if isinstance(v, str)) if isinstance(items, list) else set()
    sent, refused, unknown = (reported(key) for key in ("sent", "refused", "unknown"))
    pre_send = isinstance(a, dict) and isinstance(a.get("detail"), str) and a["detail"] in pre_send_errors
    for x in waiting:
        x["tries"] = x.get("tries", 0) + 1
        mid = x["id"]
        if mid in sent:
            x["state"] = "sent"
        elif mid in unknown or (mid not in refused and not pre_send):
            x["state"] = "unknown"
        # Definitive refusal: leave as new until the next attempt or expiry.
    m["last_answer"] = dict(at=dt.datetime.now(UTC).isoformat(), said=(a.get("chat") or a.get("detail")) if isinstance(a, dict) else "no answer")
    save(f, m)
    return m


def save(f, m):
    f.parent.mkdir(parents=True, exist_ok=True)
    t = f.with_name(f.name + ".tmp")
    t.write_text(json.dumps(m, indent=0, ensure_ascii=False), encoding="utf-8")
    os.replace(t, f)


def main(argv):
    if len(argv) == 3 and argv[1] == "--answer":
        m = answer(argv[0], argv[2])
        print("paper messages:", m["last_answer"], {s: sum(x["state"] == s for x in m["messages"]) for s in ("new", "sent", "unknown", "too old")})
        return
    m = run(argv[0])
    print("paper messages waiting:", sum(x["state"] == "new" for x in m["messages"]))


if __name__ == "__main__":
    main(sys.argv[1:])
