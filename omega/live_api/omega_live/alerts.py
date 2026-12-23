"""Forwards the bots' alert messages to the owner's Telegram / WhatsApp.

The cloud bots (GitHub Actions) write every alert to bot-state/alerts/outbox.md. They then call
GET /alerts/pump?sha=<commit>; this service reads that file at that exact commit and forwards the entries written in
the last 45 minutes that it has not already sent. What was sent is only remembered while the service is awake, and the free
plan puts it to sleep: after a start it therefore forwards only entries up to 8 minutes old (each alert's own call comes
within a minute or two; the next one about 15 minutes later), so a restart cannot send an alert twice. An entry counts as
sent only once the channel accepted it; otherwise the call answers 502 and the bots' retry sends it again. The channel credentials live only in this service's environment
(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, optional WHATSAPP_PHONE, CALLMEBOT_APIKEY). The endpoint takes no message text,
so calling it can only deliver the bots' own recent messages.
"""
from __future__ import annotations

import datetime as dt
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


def router(client: httpx.Client | None = None) -> APIRouter:
    r = APIRouter(prefix="/alerts")
    c = client or httpx.Client(timeout=20)
    sent: dict = {}           # what was forwarded, and when
    lock, state = threading.Lock(), dict(warm=False)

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

    return r
