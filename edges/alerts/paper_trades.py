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

from edges.alerts import levels, plans

MARK = "\U0001F4C4 Paper"
UTC, LOCAL = dt.timezone.utc, dt.timezone(dt.timedelta(hours=-4))          # Trinidad has no summer time
FIXED = dt.datetime(2026, 12, 24, 2, 45, tzinfo=UTC)                       # from here on the bot runs on time
SPLIT, MAX_AGE_H, EVENING, FULL = 3500, 3, 20, 4               # FULL: with more new trades than this in one run, each plan is one line
RULES = {"upscout_watch": "UpScout", "panic_h1": "Panic bounce, 1-hour", "panic_h3": "Market panic, 1-hour",
         "panic5m_watch": "Panic bounce, 5-minute", "panic15m_watch": "Panic bounce, 15-minute",
         "breadth15m_watch": "Market panic, 15-minute", "climax_a": "Climax reversal", "btc_gold_invvol": "Bitcoin and gold mix",
         "oi_move": "Gold and silver, open interest"}
UNREAD = []                                                                # books that could not be read in this run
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
    if p is None:
        return "?"
    if p >= 1000:
        return f"{p:,.0f}"
    return f"{p:.{max(2, 3 - int(math.floor(math.log10(abs(p)))))}f}" if p else "0"


def clock(t, now):
    t, n = t.astimezone(LOCAL), now.astimezone(LOCAL)
    h = t.strftime("%I:%M %p").lstrip("0")
    return h if t.date() == n.date() else f"{t:%b} {t.day}, {h}"


def coin(sym):
    s = sym[:-4] if sym.endswith("USDT") else sym
    return s[4:] if s.startswith("1000") else s


# ---------------------------------------------------------------- the paper books
def bot_book(root):
    f = Path(root) / "home" / "state.json"
    if not f.exists():
        return [], []
    d = json.loads(f.read_text(encoding="utf-8"))

    def row(p):
        size = (p.get("qty") or 0) * (p.get("entry") or 0)
        x1000 = 1000 if p["sym"].startswith("1000") else 1
        res = None if p.get("pnl_usdt") is None or not size else 100 * p["pnl_usdt"] / size
        return dict(id=p["id"], rule=p["strategy"], market=coin(p["sym"]), sym=p["sym"], side=p["side"], entry=p["entry"] / x1000,
                    stop=p["stop_price"] / x1000 if p.get("stop_price") else None,
                    stop_far=bool(p.get("stop_price")) and abs(p["stop_price"] / p["entry"] - 1) > .3,
                    target=p.get("target_price"), due=p.get("exit_due"), opened=p.get("entry_acted_at") or p.get("entry_time"),
                    closed=p.get("exit_acted_at") or p.get("exit_time"), result=res, why=p.get("exit_reason"), plan=p.get("plan"),
                    exit=p["exit"] / x1000 if p.get("exit") else None,
                    entry_late_min=p.get("entry_late_min"), exit_late_min=p.get("exit_late_min"),
                    entry_reach=p["entry_reach_price"] / x1000 if p.get("entry_reach_price") else None)
    return [row(p) for p in d["positions"].values()], [row(p) for p in d["closed"]]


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
    """what each rule is close to buying, with the price or time that would set it off: one line a rule"""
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
    d = load("home/state.json")
    by = {}
    for o in (d.get("orders") or {}).values():
        if o.get("price") and when(o.get("expires_at")) and when(o["expires_at"]) > now:
            by.setdefault(o["strategy"], []).append(f"{coin(o['sym'])} falls to {price(o['price'] / (1000 if o['sym'].startswith('1000') else 1))} before {clock(when(o['expires_at']), now)}")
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
                L.append(f"Month-end bonds: buys at the close of {dt.date.fromisoformat(a):%b} {dt.date.fromisoformat(a).day}, sells {dt.date.fromisoformat(b):%b} {dt.date.fromisoformat(b).day}")
                break
            day = (day.replace(day=1) + dt.timedelta(days=32)).replace(day=1)
    return L


# ---------------------------------------------------------------- the words
def record(shut, rule, since=None):
    r = [t["result"] for t in shut if t["rule"] == rule and t.get("result") is not None and (since is None or when(t["opened"]) >= since)]
    if not r:
        return None
    return dict(n=len(r), avg=sum(r) / len(r), won=100 * sum(x > 0 for x in r) / len(r))


def said(r):
    return f"{r['n']} trade{'s' if r['n'] != 1 else ''}, {r['avg']:+.2f}% average, {r['won']:.0f}% won"


def name(rule):
    return RULES.get(rule, rule.replace("_", " "))


def opened_line(t, now, short=False, lv=None):
    """Entry, levels and the plan as written before the entry; expose the age of the paper fill."""
    p, at = t.get("plan"), lambda x: clock(when(x), now)
    stamp = f"  Paper event: {at(t['opened'])} Trinidad"
    late = t.get("entry_late_min")
    if isinstance(late, (int, float)) and late > 15:
        stamp += f"; recorded price was {late:.0f} min old"
        if t.get("entry_reach") is not None:
            stamp += f", observed then {price(t['entry_reach'])}"
    if short:
        return f"• {t['market']} {levels.short(t, lv, at)}\n{stamp}.\n  {name(t['rule'])}" + (f": {p['why']}." if p else ".")
    block = f"• {t['market']} {t['side']}\n{levels.lines(t, lv, at)}\n{stamp}.\n  Rule: {name(t['rule'])}."
    if p:
        block += f" Planned entry: {p['enters']}.\n  Why: {p['why']}.\n  At risk: {p['risk']}.\n  Rule so far: {p['record']}."
    return block


def closed_line(t, shut, sofar=True, lv=None):
    r = record(shut, t["rule"])
    v = t.get("verdict") or plans.verdict(t)
    held = "".join(f"  {x}\n" for x in (v, levels.reached(lv)) if x)
    res = "result unknown" if t.get("result") is None else f"{t['result']:+.2f}%"
    way = f"  Entry {price(t['entry'])}, closed at {price(t['exit'])}.\n" if t.get("exit") and t.get("entry") else ""
    line = f"• {t['market']} {t['side']} {res} ({WHY.get(t.get('why'), t.get('why') or 'closed')})\n{way}{held}"
    return line + f"  {name(t['rule'])} so far: {said(r) if r else 'no finished trades'}." if sofar else line.rstrip("\n")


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


def trades_text(new, done, shut, now, lv=None):
    a = [f"{len(new)} opened"] * bool(new) + [f"{len(done)} closed"] * bool(done)
    one = len(new) + len(done) == 1
    head = f"{MARK} trade {'opened' if new else 'closed'}" if one else f"{MARK} trades: {', '.join(a)}"
    done = sorted(done, key=lambda t: t["rule"])                            # the rule's record once, under its last trade
    ends, lv = {t["rule"]: t["id"] for t in done}, lv or {}
    lev = lambda t: (lv.get(t["id"]) or {}).get("levels")
    blocks = ([] if one or not new else ["\nOpened"]) + [opened_line(t, now, len(new) > FULL, lev(t)) for t in new] + ([] if one or not done else ["\nClosed"]) + [closed_line(t, shut, ends[t["rule"]] == t["id"], lv.get(t["id"])) for t in done]
    tail = "Levels marked guide are only a yardstick: the rule was not tested with them and does not trade by them.\n" if new else ""
    return pieces(head, blocks, tail + "No real money.")


def evening_text(out, shut, now, waiting=(), unread=()):
    end = now.astimezone(LOCAL).replace(hour=EVENING, minute=0, second=0, microsecond=0)
    beg = end - dt.timedelta(days=1)
    inn = lambda x: x is not None and beg <= x.astimezone(LOCAL) < end
    o = [t for t in out + shut if inn(when(t["opened"]))]
    c = [t for t in shut if inn(when(t["closed"])) and t.get("result") is not None]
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
    if waiting:
        B.append("\nWaiting for, before the next buy:")
        B += [f"• {x}" for x in waiting]
    B.append("\nEach rule since the bot runs on time (Dec 23):")
    rules = sorted({t["rule"] for t in out + shut}, key=name)
    fresh = [(r, record(shut, r, FIXED)) for r in rules]
    B += [f"• {name(r)}: {said(x)}" for r, x in fresh if x] or ["• no finished trades yet"]
    B.append("\nBefore that, with late prices:")
    old = [(r, record([t for t in shut if when(t['opened']) < FIXED], r)) for r in rules]
    B += [f"• {name(r)}: {said(x)}" for r, x in old if x]
    return pieces(head, B, "No real money. No rule here has passed for real trading.")


# ---------------------------------------------------------------- one run
def run(root, now=None, get=None):
    now = now or dt.datetime.now(UTC)
    f = Path(root) / "alerts" / "paper.json"
    out, shut = books(root)
    first = not f.exists()
    m = json.loads(f.read_text(encoding="utf-8")) if not first else dict(v=1, open=[], closed=[], messages=[])
    know_o, know_c = set(m["open"]), set(m["closed"])
    local = now.astimezone(LOCAL)
    quiet = local.hour >= 23 or local.hour < 7                              # no sound at night

    def add(kind, texts):
        for i, t in enumerate(texts):
            m["messages"].append(dict(id=f"{kind}-{now:%Y%m%dT%H%M%S}-{i}", at=now.isoformat(), state="new", quiet=quiet, text=t))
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
        if new or done:
            add("trades", trades_text(new, done, shut, now, lv))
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
