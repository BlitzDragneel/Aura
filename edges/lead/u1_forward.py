"""U1 weak-market UpScout forward evaluator. Offline, paper research only.

Reads independently obtained, timestamped snapshots; never contacts an exchange,
sends a signal, places an order, or mutates the OMEGA paper book.
See U1_FORWARD.md for input contract and invocation.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

UTC = timezone.utc
H = timedelta(hours=1)
CONTEXT = ("BTCUSDT", "ETHUSDT", "SOLUSDT")
VERSION = "U1-v1"
BASELINE_SHA = "231202955bcc28b3decb6aa62345c9bcec6576e6"
BASELINE_IDS_SHA256 = "b879e602562037ba7f375a46075477ecca5de8273401c08f1c4fc2fe957a5f43"
SOURCE = "binance-usdm"
COST = .002
STRESS = .005
BOUNDARY = timedelta(seconds=10)
MISSING_AFTER = timedelta(hours=48)
SHA = re.compile(r"^[a-f0-9]{40}$")

def stamp(x):
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return datetime.fromtimestamp(x / 1000, UTC)
    if isinstance(x, datetime):
        out = x
    elif isinstance(x, str):
        out = datetime.fromisoformat(x.replace("Z", "+00:00"))
    else:
        raise ValueError("missing or invalid timestamp")
    if out.tzinfo is None:
        raise ValueError("naive timestamp")
    return out.astimezone(UTC)

def iso(x):
    return stamp(x).isoformat()

def hour(x):
    return stamp(x).replace(minute=0, second=0, microsecond=0)

def finite(x, positive=False):
    if isinstance(x, bool):
        raise ValueError("boolean is not numeric evidence")
    n = float(x)
    if not math.isfinite(n) or (positive and n <= 0):
        raise ValueError("invalid numeric evidence")
    return n

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",",":"),
                                     allow_nan=False).encode()).hexdigest()

def sha(x):
    if not isinstance(x, str) or not SHA.fullmatch(x):
        raise ValueError("a full pinned Git commit SHA is required")
    return x

def trades(book):
    """All historical/active/pending UpScout longs, with unique ledger IDs."""
    result = {}
    for bucket in ("closed", "positions", "orders"):
        seq = book[bucket]
        if isinstance(seq, dict):
            seq = seq.values()
        for t in seq:
            if t.get("strategy") != "upscout_watch" or t.get("side") != "long":
                continue
            k = t["id"]
            if not isinstance(k, str) or not k or k in result:
                raise ValueError("missing/duplicate UpScout ID")
            result[k] = (bucket,t)
    return result

def market_check(market, now):
    if market.get("source") != SOURCE:
        raise ValueError("not declared Binance USD-M data")
    observed = stamp(market["retrieved_at"])
    if observed > now:
        raise ValueError("future-dated market snapshot")
    return observed

def candles(market, sym):
    result = {}
    for row in market["bars"].get(sym, []):
        t = stamp(row[0])
        if t != hour(t) or t in result:
            raise ValueError("misaligned or duplicate candle")
        # Binance kline format: open time, open, high, low, close, volume, close time...
        if len(row) < 7 or stamp(row[6]) != t + H - timedelta(milliseconds=1):
            raise ValueError("invalid hourly close timestamp")
        result[t] = (finite(row[1], True), finite(row[4], True))
    return result

def freeze_classification(market, scheduled, observed):
    retrieved = market_check(market, observed)
    if observed - retrieved > timedelta(minutes=5):
        raise ValueError("market snapshot older than five minutes")
    # Context close immediately preceding scheduled entry, and 24 bars earlier.
    latest = scheduled - H
    older = latest - 24 * H
    if latest + H > retrieved:
        raise ValueError("context candle not closed at retrieval")
    context = {}
    for sym in CONTEXT:
        bars = candles(market, sym)
        if any(older + i * H not in bars for i in range(25)):
            raise ValueError(f"{sym}: missing context bars")
        context[sym] = {"latest_close": bars[latest][1], "older_close": bars[older][1],
                        "latest_open_time": iso(latest), "older_open_time": iso(older)}
    count = sum(x["latest_close"] > x["older_close"] for x in context.values())
    return count, context

def freeze_row(t, bucket, snapshot_sha, market, now):
    # The frozen portion is never edited; settlement is a separate field.
    f = {"id": t["id"], "symbol": t.get("sym"), "source_sha": sha(snapshot_sha),
         "observed_at": iso(now), "original_entry": t.get("entry_time"),
         "original_timeout": t.get("exit_due"), "scheduled_day": None,
         "entry_due": None, "market_source": SOURCE, "evidence_sha256": None,
         "market_retrieved_at": None, "classification": None,
         "breadth_count": None, "context": None, "decision": "SKIPPED", "reason": None}
    try:
        e,z = stamp(t["entry_time"]),stamp(t["exit_due"])
        if e == hour(e):
            f["scheduled_day"] = e.date().isoformat()
        if bucket != "positions" or t.get("status") != "open":
            raise ValueError("not an open position at first observation")
        if e != hour(e) or z != hour(z) or e > now or z <= e:
            raise ValueError("invalid scheduled entry or timeout")
        if stamp(t["entry_bar"]) != e-H:
            raise ValueError("entry_bar does not precede scheduled entry")
        f["scheduled_day"] = e.date().isoformat()
        due = hour(now)+H
        f["entry_due"] = iso(due)
        if due >= z:
            raise ValueError("expired before next hourly entry")
        if not isinstance(f["symbol"], str) or not re.fullmatch(r"[A-Z0-9]+USDT", f["symbol"]):
            raise ValueError("symbol not a USDT contract")
        n,ctx = freeze_classification(market, e, now)
        # Verify the candidate contract also has the scheduled closed candle.
        if e-H not in candles(market, f["symbol"]):
            raise ValueError("candidate contract unavailable at scheduled bar")
        f.update(classification="weak" if n <= 1 else "comparison", breadth_count=n,
                 context=ctx, market_retrieved_at=iso(market["retrieved_at"]),
                 evidence_sha256=digest(market), decision="LOCKED")
    except (KeyError, TypeError, ValueError, OverflowError) as exc:
        f["reason"] = str(exc)
    return {"frozen":f, "freeze_sha256":digest(f), "settlement":None}

def initialize(baseline, baseline_sha, current, current_sha, now):
    """Preserve the task's pinned baseline; never relabel intervening observations."""
    now=stamp(now)
    if sha(baseline_sha) != BASELINE_SHA:
        raise ValueError("U1 requires the existing frozen baseline commit")
    original=trades(baseline)
    if len(original) != 124 or digest(sorted(original)) != BASELINE_IDS_SHA256:
        raise ValueError("baseline IDs do not match pinned 124-ID fingerprint")
    current_ids=trades(current)
    ledger={"version":VERSION,"mode":"PAPER_RESEARCH_ONLY","baseline_sha":baseline_sha,
            "baseline_ids":sorted(original),"activated_at":iso(now),
            "last_observation":iso(now),"last_state_sha":sha(current_sha),"records":{},
            "checkpoints":[{"observed_at":iso(now),"state_sha":sha(current_sha)}]}
    for k,(bucket,t) in current_ids.items():
        if k in original:
            continue
        # Initialization cannot prove a decision had been recorded before outcomes.
        # Record all intervening IDs as missed (even if still open).
        r=freeze_row(t,"missed",current_sha,{},now)
        r["frozen"]["reason"]="present before evaluator activation; no retrospective entry"
        r["freeze_sha256"]=digest(r["frozen"])
        ledger["records"][k]=r
    return ledger

def validate(ledger):
    if ledger.get("version") != VERSION or ledger.get("baseline_sha") != BASELINE_SHA:
        raise ValueError("wrong U1 protocol or baseline")
    if len(set(ledger["baseline_ids"])) != len(ledger["baseline_ids"]):
        raise ValueError("duplicate baseline IDs")
    if len(ledger["baseline_ids"]) != 124 or digest(sorted(ledger["baseline_ids"])) != BASELINE_IDS_SHA256:
        raise ValueError("baseline changed")
    if set(ledger["baseline_ids"]) & set(ledger["records"]):
        raise ValueError("baseline trade cannot become forward observation")
    checks=ledger["checkpoints"]
    if not checks or checks[-1]["observed_at"]!=ledger["last_observation"] or checks[-1]["state_sha"]!=ledger["last_state_sha"]:
        raise ValueError("checkpoint history does not match last observation")
    clocks=[stamp(c["observed_at"]) for c in checks]
    if any(b<=a for a,b in zip(clocks,clocks[1:])):
        raise ValueError("nonmonotonic checkpoints")
    for k,r in ledger["records"].items():
        if r["frozen"]["id"] != k or digest(r["frozen"]) != r["freeze_sha256"]:
            raise ValueError("frozen event changed")
        if r["settlement"] is not None and digest(r["settlement"]) != r.get("settlement_sha256"):
            raise ValueError("settlement changed")

def funding_cost(market, sym, e, z, entry):
    f=market["funding"][sym]
    if f.get("complete") is not True or stamp(f["start"])>e-BOUNDARY or stamp(f["end"])<z+BOUNDARY:
        raise ValueError("funding query coverage not established")
    if stamp(f["end"])>stamp(market["retrieved_at"]):
        raise ValueError("funding query extends beyond retrieval")
    interior=[]; boundary=[]; seen=set()
    for p in f["rows"]:
        t=stamp(p["fundingTime"])
        if t in seen or t>stamp(market["retrieved_at"]):
            raise ValueError("duplicate or future funding event")
        seen.add(t)
        if abs(t-e)<=BOUNDARY or abs(t-z)<=BOUNDARY:
            boundary.append(finite(p["fundingRate"])*finite(p["markPrice"],True)/entry)
        elif e+BOUNDARY<t<z-BOUNDARY:
            interior.append((t,finite(p["fundingRate"])*finite(p["markPrice"],True)/entry))
    seq=[e]+sorted(t for t,_ in interior)+[z]
    if max(b-a for a,b in zip(seq,seq[1:]))>8*H+2*BOUNDARY:
        raise ValueError("funding interval gap exceeds eight hours")
    return sum(v for _,v in interior), sum(max(0,v) for v in boundary), len(interior), len(boundary)

def markout(market,sym,e,z):
    retrieved=stamp(market["retrieved_at"])
    if z+BOUNDARY>retrieved:
        raise ValueError("exit/funding boundary not yet available")
    b=candles(market,sym)
    n=int((z-e)/H)
    if any(e+i*H not in b for i in range(n+1)):
        raise ValueError("missing entry/exit or intervening candle")
    a,end=b[e][0],b[z][0]
    funding,bound,events,boundaries=funding_cost(market,sym,e,z,a)
    gross=end/a-1
    return {"entry_open":a,"exit_open":end,"gross":gross,"funding_cost":funding,
            "funding_events":events,"ambiguous_boundaries":boundaries,
            "adverse_boundary_cost":bound,"net20":gross-COST-funding,
            "net50":gross-STRESS-funding-bound}

def advance(ledger, book, current_sha, market, now):
    validate(ledger)
    now=stamp(now)
    if now<=stamp(ledger["last_observation"]):
        raise ValueError("observation must move strictly forward")
    # JSON copy makes a failed invocation leave the caller's ledger untouched.
    out=json.loads(json.dumps(ledger,allow_nan=False))
    seen=set(out["baseline_ids"])|set(out["records"])
    for k,(bucket,t) in trades(book).items():
        if k in seen or bucket == "orders":
            continue
        out["records"][k]=freeze_row(t,bucket,current_sha,market,now)
    for r in out["records"].values():
        f=r["frozen"]
        if f["decision"]!="LOCKED" or r["settlement"] is not None:
            continue
        e,z=stamp(f["entry_due"]),stamp(f["original_timeout"])
        if now<z+BOUNDARY:
            continue
        try:
            market_check(market,now)
            a=markout(market,f["symbol"],e,z)
            b=markout(market,"BTCUSDT",e,z)
            result={"status":"SCORED","scored_at":iso(now),"evidence_sha256":digest(market),
                    "asset":a,"btc":b}
        except (KeyError,TypeError,ValueError,OverflowError) as exc:
            if now<z+MISSING_AFTER:
                continue
            result={"status":"DATA_MISSING","scored_at":iso(now),"reason":str(exc)}
        r["settlement"]=result
        r["settlement_sha256"]=digest(result)
    out.update(last_observation=iso(now),last_state_sha=sha(current_sha))
    out["checkpoints"].append({"observed_at":iso(now),"state_sha":sha(current_sha)})
    validate(out)
    return out

def mean(xs):
    return statistics.fmean(xs) if xs else None

def stats(scored, restrict=None):
    daily=defaultdict(list)
    for r in scored:
        day=r["frozen"]["scheduled_day"]
        if restrict is None or day in restrict:
            daily[day].append(r["settlement"])
    values=[]
    for d,rs in sorted(daily.items()):
        values.append({"day":d,"trades":len(rs),
            "net20":mean([a["asset"]["net20"] for a in rs]),
            "net50":mean([a["asset"]["net50"] for a in rs]),
            "btc20":mean([a["btc"]["net20"] for a in rs])})
    p=peak=1.; dd=0.
    for d in values:
        p*=1+d["net20"]; peak=max(peak,p); dd=min(dd,p/peak-1)
    n=len(values)
    wins=[d["net20"] for d in values]
    return {"active_days":n,"trades":sum(d["trades"] for d in values),
        "mean_day_net20":mean(wins),"mean_day_net50":mean([d["net50"] for d in values]),
        "mean_day_btc20":mean([d["btc20"] for d in values]),
        "mean_paired_day_excess":mean([d["net20"]-d["btc20"] for d in values]),
        "mean_excluding_best3_days":mean(sorted(wins)[:-3]) if n>3 else None,
        "daily_standard_error":statistics.stdev(wins)/math.sqrt(n) if n>1 else None,
        "hypothetical_daily_compounded_drawdown":dd if n else None,"days":values}

def summarize(ledger):
    validate(ledger)
    records=list(ledger["records"].values())
    resolved=[r for r in records if (r["settlement"] or {}).get("status")=="SCORED"]
    weak=[r for r in resolved if r["frozen"]["classification"]=="weak"]
    weak_days={r["frozen"]["scheduled_day"] for r in weak}
    # Count only distinct weak days for which all locked observations on that day
    # have resolved. A data-missing event means that day is not review-complete.
    incomplete={r["frozen"]["scheduled_day"] for r in records if
                (r["frozen"]["scheduled_day"] is not None and
                 (r["settlement"] or {}).get("status")!="SCORED")}
    clocks=[stamp(c["observed_at"]) for c in ledger["checkpoints"]]
    gaps=[{"from":iso(a),"to":iso(b),"minutes":(b-a).total_seconds()/60}
          for a,b in zip(clocks,clocks[1:]) if b-a>timedelta(minutes=90)]
    # Do not imply that an unobserved interval was a flat day.
    complete_weak=weak_days-incomplete
    statuses=Counter((r["settlement"] or {}).get("status",r["frozen"]["decision"]) for r in records)
    return {"mode":"PAPER_RESEARCH_ONLY","version":VERSION,"baseline_count":len(ledger["baseline_ids"]),
        "counts":dict(statuses),"skipped_reasons":dict(Counter(r["frozen"]["reason"] for r in records
                                                               if r["frozen"]["decision"]=="SKIPPED")),
        "complete_weak_days":len(complete_weak),"review_after":30,
        "review_sample_met":len(complete_weak)>=30,"verdict":"WATCH_ONLY_NO_AUTOMATIC_PROMOTION",
        "weak":stats(weak),"comparison":stats([r for r in resolved if r["frozen"]["classification"]=="comparison"]),
        "unfiltered_same_weak_days":stats(resolved,weak_days),"unfiltered_all_active_days":stats(resolved),
        "incomplete_scheduled_days":sorted(incomplete),
        "checkpoint_count":len(clocks),"observation_gaps_over_90m":gaps,
        "calendar_day_profitability":"not estimated across unknown observation coverage",
        "note":"Opening-price markouts, not fills or account P&L; no live signals or orders."}

def audit_linkage(book, rows):
    """Exact signal-hour and coin match, independent cohorts; never infer a missing flag."""
    idx=defaultdict(list)
    for p in rows:
        try:
            idx[(p["sym"],stamp(p["time"]))].append(p)
        except (KeyError,TypeError,ValueError):
            continue
    counts=Counter(); sources=Counter()
    for bucket,t in trades(book).values():
        if bucket!="closed":
            continue
        counts["closed"]+=1
        try:
            matches=idx[(t["sym"],stamp(t["entry_bar"]))]
        except (KeyError,TypeError,ValueError):
            counts["invalid_trade_clock"]+=1; continue
        if len(matches)!=1:
            counts["missing" if not matches else "ambiguous"]+=1; continue
        p=matches[0]; counts["exact"]+=1
        counts["flagged" if str(p.get("flag_up_move"))=="1" else "not_flagged"]+=1
        sources[p.get("source") or "unknown"]+=1
        if not p.get("issued_at") or not p.get("model_sha256"):
            counts["missing_issuance_or_model"]+=1
    return {"counts":dict(counts),"prediction_sources":dict(sources),
            "note":"Exact time/coin match is not proof of the same model invocation or trade fill."}

def read(path):
    return json.loads(Path(path).read_text())

def write_atomic(path,data):
    dest=Path(path); tmp=dest.with_name(dest.name+".tmp")
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,dest)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    init=sub.add_parser("init")
    init.add_argument("--ledger",required=True); init.add_argument("--baseline",required=True)
    init.add_argument("--book",required=True); init.add_argument("--sha",required=True)
    adv=sub.add_parser("advance")
    adv.add_argument("--ledger",required=True); adv.add_argument("--book",required=True)
    adv.add_argument("--sha",required=True); adv.add_argument("--market",required=True)
    show=sub.add_parser("summary"); show.add_argument("--ledger",required=True)
    link=sub.add_parser("linkage"); link.add_argument("--book",required=True); link.add_argument("--predictions",required=True)
    a=p.parse_args()
    if a.cmd=="linkage":
        with open(a.predictions,newline="") as f:
            print(json.dumps(audit_linkage(read(a.book),csv.DictReader(f)),indent=2)); return
    path=Path(a.ledger)
    now=datetime.now(UTC)
    if a.cmd=="init":
        if path.exists():
            p.error("ledger exists; never reset it")
        result=initialize(read(a.baseline),BASELINE_SHA,read(a.book),a.sha,now)
        # Exclusive creation prevents accidental overwrite by a second init.
        with path.open("x") as f:
            json.dump(result,f,indent=2,allow_nan=False); f.write("\n")
    elif a.cmd=="advance":
        result=advance(read(path),read(a.book),a.sha,read(a.market),now)
        write_atomic(path,result)
    else:
        result=read(path)
    print(json.dumps(summarize(result),indent=2,allow_nan=False))

if __name__=="__main__":
    main()
