"""Offline, review-only FastScout probability/label cohort report.
Inputs are projected stored records, never candles or prices. No trading or runner.
"""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from math import isfinite
import re

HASH = re.compile(r"[0-9a-f]{64}")
SIDES = ("up", "down")
def clock(x):
    if not isinstance(x, str) or not x:
        raise ValueError("missing clock")
    d = datetime.fromisoformat(x.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("naive clock")
    return d.astimezone(timezone.utc)

def auc(rows):
    rows = sorted(rows)
    n = len(rows)
    pos = sum(y for p,y in rows)
    if not pos or pos == n:
        return None
    ranks = 0
    i = 0
    while i < n:
        j = i+1
        while j < n and rows[j][0] == rows[i][0]:
            j += 1
        ranks += sum(y for p,y in rows[i:j])*(i+j+1)/2
        i = j
    return (ranks-pos*(pos+1)/2)/(pos*(n-pos))

def stats(rows, side):
    s = [(r["p_"+side], r["y_"+side], r["flag_"+side], r["day"])
         for r in rows if r["y_"+side] is not None]
    n = len(s)
    f = [r for r in s if r[2]]
    if not n:
        return {"scored":0,"flags":0,"auc":None,"flag_hit_rate":None}
    mean = lambda xs: sum(xs)/len(xs)
    base = mean([y for p,y,flag,d in s])
    brier = mean([(p-y)**2 for p,y,flag,d in s])
    by_day = defaultdict(list)
    for p,y,flag,d in f:
        by_day[d].append(y)
    bins = []
    for lo in range(10):
        b = [(p,y) for p,y,flag,d in s if min(int(p*10),9)==lo]
        if b:
            bins.append({"lower":lo/10,"n":len(b),"mean_probability":mean([p for p,y in b]),"event_rate":mean([y for p,y in b])})
    return {"scored":n,"events":sum(y for p,y,flag,d in s),"auc":auc([(p,y) for p,y,flag,d in s]),
            "base_rate":base,"mean_probability":mean([p for p,y,flag,d in s]),"brier":brier,
            "descriptive_brier_skill":1-brier/(base*(1-base)) if 0<base<1 else None,
            "flags":len(f),"flag_hits":sum(y for p,y,flag,d in f),
            "flag_hit_rate":mean([y for p,y,flag,d in f]) if f else None,
            "flag_mean_probability":mean([p for p,y,flag,d in f]) if f else None,
            "scored_days":len({d for p,y,flag,d in s}),"flagged_days":len(by_day),
            "flag_hit_days":sum(any(v) for v in by_day.values()),
            "flag_counts_and_hits_by_day":{d:{"flags":len(v),"hits":sum(v)} for d,v in sorted(by_day.items())},
            "calibration_bins":bins}

def report(records, current_hash):
    if not isinstance(current_hash,str) or not HASH.fullmatch(current_hash):
        raise ValueError("explicit current hash required")
    seen = set()
    groups = defaultdict(list)
    excluded = defaultdict(int)
    for raw in records:
        t = clock(raw["time"])
        if t.minute%15 or t.second or t.microsecond:
            raise ValueError("not a 15-minute bar open")
        key = (t,raw["sym"])
        if not raw["sym"] or key in seen:
            raise ValueError("duplicate or missing identifier")
        seen.add(key)
        h = raw.get("model_sha256","")
        issued = raw.get("issued_at","")
        source = raw.get("source","")
        if not h and not issued:
            cohort = "LEGACY_UNKNOWN"
        elif not isinstance(h,str) or not HASH.fullmatch(h) or not issued:
            excluded["incomplete_model_or_issue"] += 1
            continue
        else:
            try:
                q = clock(issued)
            except (ValueError, TypeError):
                excluded["invalid_issue_clock"] += 1
                continue
            # The source predictor enforces at least bar-close time;
            # no outcomes may already have completed at issuance.
            if not t+timedelta(minutes=15) <= q < t+timedelta(minutes=255):
                excluded["issue_outside_observation_window"] += 1
                continue
            cohort = h
        if not isinstance(source,str) or not source.strip():
            excluded["missing_source"] += 1
            continue
        r = {"day":t.date().isoformat()}
        try:
            for side in SIDES:
                p = float(raw["p_"+side])
                f = raw["flag_"+side]
                y = raw.get("y_"+side)
                if not isfinite(p) or not 0 <= p <= 1 or f not in (0,1) or y not in (None,0,1):
                    raise ValueError
                r.update({"p_"+side:p,"flag_"+side:f,"y_"+side:y})
            if (r["y_up"] is None)!=(r["y_down"] is None) or (r["y_up"]==r["y_down"]==1):
                raise ValueError
        except (TypeError,ValueError,KeyError):
            excluded["invalid_probability_flag_label"] += 1
            continue
        groups[(cohort,source)].append(r)
    result = []
    for (cohort,source),rows in sorted(groups.items()):
        result.append({"model":cohort,"source":source,"current":cohort==current_hash,
                      "predictions":len(rows),"up":stats(rows,"up"),"down":stats(rows,"down")})
    return {"paper_only":True,"current_hash":current_hash,"input_rows":len(seen),
            "reported_rows":sum(r["predictions"] for r in result),"excluded":dict(excluded),
            "cohorts":result,"verdict":"REVIEW_ONLY_NO_PROMOTION",
            "limitations":"Recorded probability/label diagnostics only; clustered rows, no verified provider receipt, execution, returns, or independent future skill."}
