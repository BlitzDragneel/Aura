"""Fail-closed read-only OMEGA daily signal briefing from the existing FastScout ledger."""
import argparse
import hashlib
import json
from zoneinfo import ZoneInfo
from pathlib import Path
import pandas as pd

MAX_AGE_MIN=45
HORIZON_H=4

def generate(path, now):
    now=pd.Timestamp(now)
    if now.tz is None:
        raise ValueError("now must be timezone-aware")
    now=now.tz_convert("UTC")
    d=pd.read_csv(path)
    required={"time","sym","close","p_up_move","p_down_move","flag_up_move","flag_down_move"}
    if not required.issubset(d.columns) or d.empty:
        raise ValueError("missing prediction fields")
    d["time"]=pd.to_datetime(d.time,utc=True)
    if d.duplicated(["time","sym"]).any():
        raise ValueError("duplicate prediction ID")
    latest=d.time.max()
    closed=latest+pd.Timedelta(minutes=15)
    expiry=closed+pd.Timedelta(hours=HORIZON_H)
    age=(now-closed).total_seconds()/60
    result={"generated_utc":str(now),"last_bar_open_utc":str(latest),
            "bar_close_utc":str(closed),"original_horizon_ends_utc":str(expiry),
            "source_sha256":hashlib.sha256(Path(path).read_bytes()).hexdigest(),
            "mode":"PAPER_RESEARCH_ONLY","trade_signal":"NO TRADE","watch":[]}
    if age<0 or age>MAX_AGE_MIN:
        result["reason"]="Unclosed or stale scout bar; no new signal."
        return result
    for r in d[d.time==latest].itertuples():
        if r.flag_up_move not in (0,1) or r.flag_down_move not in (0,1):
            raise ValueError("invalid flags")
        if not (0<=r.p_up_move<=1 and 0<=r.p_down_move<=1 and r.close>0):
            raise ValueError("invalid forecast values")
        if r.flag_up_move!=1:
            continue
        result["watch"].append({"symbol":r.sym,"reference_close":float(r.close),
             "p_up_event":float(r.p_up_move),"p_down_event":float(r.p_down_move),
             "classification":"BLOCKED_CONFLICT" if r.flag_down_move==1 else "UNVALIDATED_UP_WATCH",
             "reason":"Both event flags fired; no directional call." if r.flag_down_move==1 else
                      "FastUp positive but only descriptive forward evidence; no execution authorization."})
    result["watch"].sort(key=lambda x:x["p_up_event"],reverse=True)
    result["reason"]=("No eligible unconflicted research watch." if not any(
        w["classification"]=="UNVALIDATED_UP_WATCH" for w in result["watch"])
        else "Research watches only; direction and fills not independently validated.")
    return result

def publish(state, now):
    """On the existing paper runner: refresh latest; lock first report after 09:00 Trinidad daily."""
    state=Path(state)
    now=pd.Timestamp(now)
    try:
        result=generate(state/"predictions.csv",now)
    except (ValueError,KeyError,OSError,TypeError) as e:
        result={"generated_utc":str(now),"mode":"PAPER_RESEARCH_ONLY","trade_signal":"NO TRADE",
                "watch":[],"reason":str(e)}
    local=now.tz_convert(ZoneInfo("America/Port_of_Spain"))
    result["generated_trinidad"]=local.isoformat()
    latest=state/"latest_brief.json"
    temp=latest.with_name(latest.name+".tmp")
    temp.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    temp.replace(latest)
    folder=state/"daily_briefs"
    if local.hour>=9:
        folder.mkdir(exist_ok=True)
        daily=folder/(local.strftime("%Y-%m-%d")+".json")
        # Exclusive create: never retrospectively overwrite the daily report.
        try:
            with daily.open("x") as f:
                f.write(json.dumps(result,indent=2,allow_nan=False)+"\n")
        except FileExistsError:
            pass
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--now",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args()
    try:
        result=generate(a.csv,a.now)
    except (ValueError,KeyError,OSError,TypeError) as e:
        result={"mode":"PAPER_RESEARCH_ONLY","trade_signal":"NO TRADE","watch":[],"reason":str(e)}
    Path(a.out).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result,indent=2))
