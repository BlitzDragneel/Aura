"""Forwards the bots' alert messages to the owner's Telegram / WhatsApp.

The cloud bots (GitHub Actions) write every alert to bot-state/alerts/outbox.md. They then call
GET /alerts/pump?sha=<commit>; this service reads that file at that exact commit and forwards the entries written in
the last 45 minutes that it has not already sent. What was sent is only remembered while the service is awake, and the free
plan puts it to sleep: after a start it therefore forwards only entries up to 8 minutes old (each alert's own call comes
within a minute or two; the next one about 15 minutes later), so a restart cannot send an alert twice. An entry counts as
sent only once the channel accepted it; otherwise the call answers 502 and the bots' retry sends it again. The channel credentials live only in this service's environment
(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, optional WHATSAPP_PHONE, CALLMEBOT_APIKEY). The endpoint takes no message text,
so calling it can only deliver the bots' own recent messages.

GET /alerts/paper?sha=<commit> delivers the paper bot's trades (bot-state/alerts/paper.json, written by
edges/alerts/paper_trades.py) to the owner's PRIVATE chat and to nothing else. The chat is TELEGRAM_PRIVATE_CHAT_ID when
set, else TELEGRAM_CHAT_ID when that one is private, else the private chat of the person who created the channel the bot
posts in. Telegram itself must say it is a private chat; a group or channel is refused, whatever the settings say.

GET /alerts/alarm delivers the alarm's waiting messages (big days and "OMEGA cannot see the market") to the same private
chat. It takes no text either: it reads them from the OMEGA site's own address (OMEGA_SITE), and only those.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import threading

import httpx
from fastapi import APIRouter, HTTPException, Query

FRESH_MIN, COLD_MIN = 45, 8
RAW = "https://raw.githubusercontent.com/BlitzDragneel/Aura"


def parse(md: str):
    out = []
    for part in md.split("\n## ")[1:]:
        head, _, body = part.partition("\n")
        m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d(?::\d\d)?) UTC", head)
        if m and body.strip():
            ts = m.group(1) + (":00" if len(m.group(1)) == 16 else "")
            out.append((dt.datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc), body.strip()))
    return out


def kind(body: str) -> str:
    """'signal' = a trade plan, its result, or a learning change; everything else is 'info' (news, reads, scouts, alerts
    without a plan, digests)."""
    if "\nSL " in body or " closed: " in body or body.startswith("🔁") or "CALL (" in body:
        return "signal"
    return "info"


def _status(call) -> int:
    try:
        return call().status_code
    except httpx.HTTPError:
        return 0


PAPER_MARK = "\U0001F4C4 Paper"          # every paper message starts with this; anything else is never sent
PAPER_MAX_AGE_H = 3
ENTRY_WINDOW_S = 300
QUOTE_RECEIPT_WINDOW_S = 60
MAX_RECORDED_DRIFT = .0025


def _aware_clock(value):
    """Reject naive, missing, non-string, and malformed timestamps rather than assuming UTC."""
    if not isinstance(value, str):
        raise ValueError("clock missing")
    stamp = dt.datetime.fromisoformat(value)
    if stamp.tzinfo is None or stamp.utcoffset() is None:
        raise ValueError("clock has no timezone")
    return stamp.astimezone(dt.timezone.utc)


def _paper_open_count(header):
    # Every split chunk uses the same header and entry-clock list.
    if header.startswith(PAPER_MARK + " trade opened"):
        return 1
    match = re.match(re.escape(PAPER_MARK) + r" trades: ([1-9][0-9]*) opened(?:,|$| \(more\))", header)
    return int(match.group(1)) if match else 0


def _paper_observation_v3(m, now, header):
    """Return original age and recorded receipt/drift maxima; never a current quote claim."""
    try:
        if type(m.get("timing_version")) is not int or m["timing_version"] != 3:
            return None
        entries = m.get("entry_clocks")
        number = _paper_open_count(header)
        if not isinstance(entries, list) or number == 0 or len(entries) != number:
            return None
        queued = _aware_clock(m.get("at"))
        if now.tzinfo is None or now.utcoffset() is None or queued > now:
            return None
        oldest = None
        max_quote_age = max_drift = 0.0
        ids = set()
        steps = {"5m": 300, "15m": 900, "1h": 3600, "3h": 10800, "4h": 14400, "1d": 86400}
        for item in entries:
            if not isinstance(item, dict):
                return None
            ident = item.get("id")
            if not isinstance(ident, str) or not ident.strip() or ident in ids:
                return None
            ids.add(ident)
            if not all(isinstance(item.get(k), str) and item[k].strip() for k in ("instrument", "rule")):
                return None
            # These are explicitly declared paper-data sources, not execution-venue proof.
            if item.get("source") not in ("okx-swap", "gate-futures", "binance"):
                return None
            if item.get("paper") is not True or item.get("closed") is not False:
                return None
            # Multiplier instruments require a consistent raw-quote unit label.
            # An older normalized quote is not comparable to the raw contract.
            if item["instrument"].startswith("1000"):
                if item.get("price_unit") != "raw_recorded_quote" or type(item.get("display_multiplier")) is not int or item["display_multiplier"] != 1000:
                    return None
            elif "display_multiplier" in item and (type(item["display_multiplier"]) is not int or item["display_multiplier"] != 1 or item.get("price_unit") != "raw_recorded_quote"):
                return None
            fill = _aware_clock(item.get("fill_at"))
            detect = _aware_clock(item.get("detected_at"))
            bar = _aware_clock(item.get("bar_at"))
            step = steps.get(item.get("tf"))
            if not step or fill != bar + dt.timedelta(seconds=step):
                return None
            if not fill <= detect <= queued <= now:
                return None
            late = item.get("late_min")
            # Exact clock delta must agree with the one-decimal-minute ledger value.
            if type(late) not in (int, float) or not math.isfinite(late) or late < 0:
                return None
            lag = (detect - fill).total_seconds()
            if abs(late * 60 - lag) > 3.01 or lag > ENTRY_WINDOW_S:
                return None
            kind = item.get("entry_kind")
            if kind not in ("market", "limit"):
                return None
            # A limit first written during/after its claimed fill candle is not
            # a verified chronological observation (OHLC cannot order the events).
            if kind == "limit" and _aware_clock(item.get("order_written_at")) > bar:
                return None
            received = _aware_clock(item.get("quote_received_at"))
            if not detect <= received <= queued or item.get("quote_source") != item.get("source"):
                return None
            quote_age = (now - received).total_seconds()
            if not 0 <= quote_age <= QUOTE_RECEIPT_WINDOW_S:
                return None
            base, quote = item.get("paper_price"), item.get("quote_price")
            if any(type(v) not in (int, float) or not math.isfinite(v) or v <= 0 for v in (base, quote)):
                return None
            drift = abs(quote / base - 1)
            if not math.isfinite(drift) or drift > MAX_RECORDED_DRIFT + 1e-12:
                return None
            max_quote_age = max(max_quote_age, quote_age)
            max_drift = max(max_drift, drift)
            oldest = fill if oldest is None else min(oldest, fill)
        age = (now - oldest).total_seconds()
        return (age, max_quote_age, max_drift) if 0 <= age <= ENTRY_WINDOW_S else None
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def paper_delivery(m, now):
    """Only consistent original paper clocks can be fresh; preserve closure delivery."""
    text, quiet = m["text"], bool(m.get("quiet"))
    header = text.split("\n", 1)[0]
    if header.startswith(PAPER_MARK + " order") and "waiting" in header:
        return PAPER_MARK + " history • legacy waiting observation omitted; price units and original clocks unverified. No real money.", True
    # Pending old-format batches may still carry imperative labels. Preserve
    # paper results, replace only the exact all-caps direction words.
    text = re.sub(r"\bBUY\b", "paper long", text)
    text = re.sub(r"\bSELL\b", "paper short", text)
    is_entry = ("entry_clocks" in m or "first_open" in m or
                (header.startswith(PAPER_MARK + " trade") and "opened" in header))
    if not is_entry:
        return text, quiet
    evidence = _paper_observation_v3(m, now, header)
    if evidence is not None:
        age, quote_age, drift = evidence
        return (f"{PAPER_MARK} observation • oldest fill {int(age)}s old at dispatch; "
                f"max recorded drift {100*drift:.3f}% (quote received {int(quote_age)}s ago; "
                "provider quote time unverified; paper only; not a live entry)\n" + text, quiet)
    closing = m.get("has_close") is True or "closed" in header
    return (PAPER_MARK + " history • past or unverified fills only, no new entry\n" + text,
            quiet or not closing)

ALARM_MARK = "\U0001F514 OMEGA alarm"
SITE = os.environ.get("OMEGA_SITE", "https://omega-production-819457be.up.railway.app")


def private_chat(c: httpx.Client, tok: str):
    """(chat id, how it was found) of the owner's private chat, or (None, what is missing). Never a group or channel."""
    def ask(method, **p):
        try:
            r = c.post(f"https://api.telegram.org/bot{tok}/{method}", json=p)
            return r.json().get("result") if r.status_code == 200 else None
        except (httpx.HTTPError, ValueError):
            return None
    own, main = (os.environ.get("TELEGRAM_PRIVATE_CHAT_ID") or "").strip(), (os.environ.get("TELEGRAM_CHAT_ID") or "").strip()
    if own:
        cand, how = own, "set by the owner"
    elif re.fullmatch(r"\d+", main):
        cand, how = main, "the bot's usual chat, which is private"
    else:
        admins = ask("getChatAdministrators", chat_id=main)
        if admins is None:
            return None, "Telegram would not say who runs the channel"
        made = [a["user"] for a in admins if a.get("status") == "creator" and not a.get("user", {}).get("is_bot")]
        if len(made) != 1:
            return None, "the channel's owner is hidden"
        cand, how = str(made[0]["id"]), "the person who created the bot's channel"
    if not re.fullmatch(r"\d+", cand):                              # groups and channels have negative ids or @names
        return None, "that chat is a group or a channel, not a private one"
    chat = ask("getChat", chat_id=int(cand))
    if chat is None:
        return None, "the owner has not pressed Start in the bot's own chat yet"
    if chat.get("type") != "private":
        return None, "that chat is a group or a channel, not a private one"
    return int(cand), how


def router(client: httpx.Client | None = None) -> APIRouter:
    r = APIRouter(prefix="/alerts")
    c = client or httpx.Client(timeout=20)
    sent: dict = {}           # what was forwarded, and when
    lock, state = threading.Lock(), dict(warm=False)
    paper_sent: dict = {}
    paper_unknown: dict = {}   # ambiguous delivery: never retry this id while awake
    who: dict = {}
    alarm_sent: dict = {}

    def owner(tok):
        if not who.get("id"):
            who["id"], who["how"] = private_chat(c, tok)
            print(f"private messages: {'private chat found, ' if who['id'] else 'NOT sending, '}{who['how']}", flush=True)
        return who["id"]

    @r.get("/pump")
    def pump(sha: str = Query(..., pattern=r"^[0-9a-f]{40}$")):
        tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
        phone, key = os.environ.get("WHATSAPP_PHONE"), os.environ.get("CALLMEBOT_APIKEY")
        if not ((tok and chat) or (phone and key)):
            raise HTTPException(503, "no channel configured on this service")
        g = c.get(f"{RAW}/{sha}/alerts/outbox.md")
        if g.status_code != 200:
            raise HTTPException(404, "no outbox at that commit")
        now = dt.datetime.now(dt.timezone.utc)
        info_chat = os.environ.get("TELEGRAM_INFO_CHAT_ID")   # optional second group for news and information
        res = dict(forwarded=0, telegram=None, whatsapp=None)
        failed = 0
        with lock:                                                     # two calls at once may not both send
            horizon = (FRESH_MIN if state["warm"] else COLD_MIN) * 60
            for ts, body in parse(g.text):
                k, age = (ts.isoformat(), body), (now - ts).total_seconds()
                if k in sent or age > FRESH_MIN * 60 or ts > now + dt.timedelta(minutes=5):
                    continue
                if age > horizon:                                      # written before this service woke: its own call has been and gone
                    sent[k] = now
                    continue
                ok = []
                if tok and chat:
                    to = info_chat if (info_chat and kind(body) == "info") else chat
                    if to == "off":          # news/info channel not set up yet: hold those messages back
                        sent[k] = now
                        res["forwarded"] += 1
                        continue
                    good = True
                    for i in range(0, len(body), 3900):
                        res["telegram"] = _status(lambda: c.post(f"https://api.telegram.org/bot{tok}/sendMessage", json=dict(chat_id=to, text=body[i:i + 3900])))
                        good = good and res["telegram"] == 200
                    ok.append(good)
                if phone and key:
                    res["whatsapp"] = _status(lambda: c.get("https://api.callmebot.com/whatsapp.php", params=dict(phone=phone, text=body[:1500], apikey=key)))
                    ok.append(res["whatsapp"] == 200)
                if any(ok):
                    sent[k] = now
                    res["forwarded"] += 1
                else:
                    failed += 1
            for k in [k for k, t in sent.items() if (now - t).total_seconds() > 2 * 3600]:
                del sent[k]
            state["warm"] = state["warm"] or not failed
        if failed:
            raise HTTPException(502, f"{failed} message(s) not accepted by the channel; call again")
        return res

    @r.get("/paper")
    def paper(sha: str = Query(..., pattern=r"^[0-9a-f]{40}$")):
        """Answers which message ids went out, so the bots can mark them and never send one twice."""
        tok = os.environ.get("TELEGRAM_BOT_TOKEN")
        if not tok:
            raise HTTPException(503, "no channel configured on this service")
        g = c.get(f"{RAW}/{sha}/alerts/paper.json")
        if g.status_code != 200:
            raise HTTPException(404, "no paper messages at that commit")
        try:
            msgs = json.loads(g.text)["messages"]
            if not isinstance(msgs, list) or any(not isinstance(m, dict) for m in msgs):
                raise ValueError("invalid paper message list")
        except (ValueError, KeyError, TypeError):
            raise HTTPException(422, "that file is not readable")
        now = dt.datetime.now(dt.timezone.utc)
        res = dict(sent=[], refused=[], unknown=[], chat=None)
        with lock:
            owner(tok)
            res["chat"] = who["how"]
            if not who["id"]:
                for m in msgs:
                    if m.get("state") != "new":
                        continue
                    mid = str(m.get("id"))
                    bucket = "sent" if mid in paper_sent else "unknown" if mid in paper_unknown else "refused"
                    res[bucket].append(mid)
                return res
            # Keep the existing per-call bound; older queued items weren't attempted.
            for m in msgs[:-60]:
                if m.get("state") == "new":
                    mid = str(m.get("id"))
                    bucket = "sent" if mid in paper_sent else "unknown" if mid in paper_unknown else "refused"
                    res[bucket].append(mid)
            todo = msgs[-60:]
            for index, m in enumerate(todo):
                mid, text = str(m.get("id", "")), str(m.get("text", ""))
                try:
                    now = dt.datetime.now(dt.timezone.utc)  # after lock, owner lookup and earlier posts
                    age = (now - dt.datetime.fromisoformat(str(m.get("at")))).total_seconds()
                except (ValueError, TypeError):
                    continue
                if m.get("state") != "new" or not mid or not text.startswith(PAPER_MARK) or not -300 < age < PAPER_MAX_AGE_H * 3600:
                    continue
                if mid in paper_sent:
                    res["sent"].append(mid)
                    continue
                if mid in paper_unknown:
                    res["unknown"].append(mid)
                    continue
                text, silent = paper_delivery(m, now)
                code = _status(lambda: c.post(f"https://api.telegram.org/bot{tok}/sendMessage", json=dict(
                    chat_id=who["id"], text=text[:4000], disable_notification=silent)))
                if code == 200:
                    paper_sent[mid] = now
                    res["sent"].append(mid)
                elif 400 <= code < 500 and code != 408:
                    res["refused"].append(mid)
                    if code in (400, 403):                           # blocked, or the chat is gone: look again next time
                        who.clear()
                        # No send was attempted for the remaining messages. Leave them retryable.
                        for x in todo[index + 1:]:
                            if x.get("state") != "new":
                                continue
                            pending = str(x.get("id"))
                            bucket = "sent" if pending in paper_sent else "unknown" if pending in paper_unknown else "refused"
                            res[bucket].append(pending)
                        break
                else:
                    # The request may have reached Telegram before the connection timed out,
                    # or a downstream proxy may have lost its response. Do not retry.
                    paper_unknown[mid] = now
                    res["unknown"].append(mid)
            for seen in (paper_sent, paper_unknown):
                for k in [k for k, t in seen.items() if (now - t).total_seconds() > 24 * 3600]:
                    del seen[k]
        return res

    @r.get("/alarm")
    def alarm():
        """Answers which message ids went out, so the site can cross them off and never send one twice."""
        tok = os.environ.get("TELEGRAM_BOT_TOKEN")
        if not tok:
            raise HTTPException(503, "the Telegram details are not on this service yet")
        try:
            g = c.get(f"{SITE}/watch/phone.json")
            msgs = json.loads(g.text)["messages"] if g.status_code == 200 else None
        except (httpx.HTTPError, ValueError, KeyError, TypeError):
            msgs = None
        if not isinstance(msgs, list):
            raise HTTPException(502, "the site's waiting messages could not be read")
        now = dt.datetime.now(dt.timezone.utc)
        res = dict(sent=[], refused=[], chat=None)
        with lock:
            todo = [m for m in msgs[:10] if isinstance(m, dict) and isinstance(m.get("id"), int) and str(m.get("text", "")).startswith(ALARM_MARK)]
            if todo and not owner(tok):
                return dict(sent=[], refused=[m["id"] for m in todo], chat=who["how"])
            res["chat"] = who.get("how")
            for m in todo:
                k = (m["id"], str(m.get("at")))
                if k not in alarm_sent:
                    code = _status(lambda: c.post(f"https://api.telegram.org/bot{tok}/sendMessage", json=dict(chat_id=who["id"], text=str(m["text"])[:4000])))
                    if code != 200:
                        res["refused"].append(m["id"])
                        if code in (400, 403):
                            res["chat"] = "Telegram refused it: open the bot's own chat and press Start"
                            who.clear()
                            break
                        continue
                    alarm_sent[k] = now
                res["sent"].append(m["id"])
            for k in [k for k, t in alarm_sent.items() if (now - t).total_seconds() > 24 * 3600]:
                del alarm_sent[k]
        return res

    return r
