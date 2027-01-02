"""Read-only event evidence ledger for a bounded source scan, not a trade signal engine."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import tempfile
import os
from urllib.parse import urlsplit

UTC = dt.timezone.utc
VERSION = "omega-catalyst-evidence-v1"
CATEGORIES = {"geopolitics_energy", "macro_policy", "credit_liquidity", "market_infrastructure", "weather_supply", "company_sector"}
STATUSES = {"reported", "confirmed", "threat", "forecast", "scheduled", "revised", "resolved"}
ALLOWED_MARKETS = {"WTI", "BRENT", "NATGAS", "XAU", "XAG", "USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "NZD",
                   "CNY", "EMFX", "BTC", "ETH", "ALTCOINS", "US500", "NAS100", "US30", "GLOBAL_EQUITIES",
                   "BONDS", "ENERGY_EQUITIES", "TRANSPORT_EQUITIES", "AGRICULTURE", "INDUSTRIAL_METALS"}

def aware(value):
    if not isinstance(value, str):
        raise ValueError("timezone-aware timestamp required")
    t = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("naive timestamp")
    return t.astimezone(UTC)

def text(value, limit):
    if not isinstance(value, str) or not value.strip() or len(value)>limit:
        raise ValueError("missing/invalid text")
    return value.strip()

def source(item, receipt):
    url = text(item.get("url"),1024)
    u=urlsplit(url)
    if u.scheme!="https" or not u.hostname or u.username or u.password or u.fragment:
        raise ValueError("not an approved HTTPS source reference")
    pub = item.get("published_at")
    if pub is not None and aware(pub)>receipt:
        raise ValueError("claimed publication after receipt")
    day = item.get("publication_date")
    if day is not None:
        if dt.date.fromisoformat(day)>receipt.date():
            raise ValueError("claimed publication date after receipt")
    if pub is not None and day is not None and aware(pub).date()!=dt.date.fromisoformat(day):
        raise ValueError("publication date conflicts")
    return dict(publisher=text(item.get("publisher"),100),url=url,published_at=pub,publication_date=day)

def clean(event,receipt):
    event_id=text(event.get("event_id"),180)
    category,status=event.get("category"),event.get("status")
    if category not in CATEGORIES or status not in STATUSES:
        raise ValueError("unknown category/status")
    occurred=event.get("event_at")
    if occurred is not None and aware(occurred)>receipt and status not in {"scheduled","forecast"}:
        raise ValueError("future occurrence claimed as observed")
    markets=event.get("markets")
    if not isinstance(markets,list) or not markets or any(m not in ALLOWED_MARKETS for m in markets):
        raise ValueError("unknown/missing exposure market")
    sources=event.get("sources")
    if not isinstance(sources,list) or not 1<=len(sources)<=6:
        raise ValueError("bounded source list required")
    sources=[source(x,receipt) for x in sources]
    if len({x["url"] for x in sources})!=len(sources):
        raise ValueError("duplicate source reference")
    # status is a recorded source claim, not an automated verification or trade instruction.
    return dict(event_id=event_id,category=category,status=status,event_at=occurred,
                summary=text(event.get("summary"),1000),markets=sorted(set(markets)),
                mechanism=text(event.get("mechanism"),800),sources=sorted(sources,key=lambda x:x["url"]),
                market_clock=text(event.get("market_clock"),250),
                trade_signal=False, executable_quote=False)

def blank(): return dict(version=VERSION,paper_only=True,events={},scan_history=[])

def ingest(ledger,event,received_at):
    if ledger.get("version")!=VERSION or ledger.get("paper_only") is not True:
        raise ValueError("bad ledger")
    receipt=aware(received_at)
    payload=clean(event,receipt)
    key=payload["event_id"]
    record=ledger["events"].get(key)
    if record is not None and aware(record["last_seen_at"])>receipt:
        raise ValueError("backdated receipt")
    content_hash=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    if record is None:
        record=dict(first_seen_at=received_at,last_seen_at=received_at,versions=[])
        ledger["events"][key]=record
    same=bool(record["versions"] and record["versions"][-1]["content_hash"]==content_hash)
    if not same:
        record["versions"].append(dict(received_at=received_at,content_hash=content_hash,**payload))
    record["last_seen_at"]=received_at
    return not same

def append_scan(ledger,coverage,received_at):
    receipt=aware(received_at)
    if set(coverage)!=CATEGORIES or any(v not in {"checked","blocked","partial","not_checked"} for v in coverage.values()):
        raise ValueError("explicit coverage for each category required")
    if ledger["scan_history"] and aware(ledger["scan_history"][-1]["received_at"])>receipt:
        raise ValueError("backdated scan")
    ledger["scan_history"].append(dict(received_at=received_at,coverage=coverage.copy()))
    # Bound scan diagnostics, not the evidence ledger.
    ledger["scan_history"]=ledger["scan_history"][-500:]

def save(path,ledger):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,mode="w",encoding="utf-8",delete=False) as f:
        name=f.name
        json.dump(ledger,f,indent=2,allow_nan=False)
    try: os.replace(name,path)
    finally:
        if os.path.exists(name): os.remove(name)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ledger",required=True)
    p.add_argument("--scan",required=True)
    a=p.parse_args()
    path=Path(a.ledger);ledger=json.loads(path.read_text()) if path.exists() else blank()
    scan=json.loads(Path(a.scan).read_text())
    receipt=scan["received_at"]
    # Validate a local scan atomically; a failed row must not overwrite the ledger.
    candidate=json.loads(json.dumps(ledger))
    changed=sum(ingest(candidate,e,receipt) for e in scan["events"])
    append_scan(candidate,scan["coverage"],receipt)
    save(path,candidate)
    print(json.dumps(dict(changed=changed,events=len(candidate["events"]),trade_signals=0,paper_only=True)))
if __name__=="__main__": main()
