"""E82 prospective FastUp paper audit; no trading interfaces.

Record decisions before outcomes; score only with contiguous same-source closed
bars. Ledger fields describing the forecast and simulated entry never change.
"""
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd

STEP = pd.Timedelta(minutes=15)
HORIZON = pd.Timedelta(hours=4)
COSTS = (.002, .004)
MAX_DELAY = pd.Timedelta(minutes=45)
MISSING_AFTER = pd.Timedelta(hours=12)


def model_digest(directory, targets):
    h = hashlib.sha256()
    for name in ["meta.json"] + [f"{t}.txt" for t in targets]:
        h.update(name.encode() + b"\0" + Path(directory, name).read_bytes())
    return h.hexdigest()


def advance(ledger, predictions, bars, sources, now):
    now = pd.Timestamp(now)
    if now.tz is None:
        raise ValueError("now must be timezone-aware")
    now = now.tz_convert("UTC")
    records = [dict(r) for r in ledger]
    seen = {r["id"] for r in records}
    if len(seen) != len(records):
        raise ValueError("duplicate prospective ledger IDs")
    # Only newly published rows qualify. Old CSVs lack issuance/model identity.
    for p in predictions.sort_values(["time", "sym"]).to_dict("records"):
        if p.get("flag_up_move") != 1 or pd.isna(p.get("issued_at")) or pd.isna(p.get("model_sha256")):
            continue
        close = pd.Timestamp(p["time"]) + STEP
        issued = pd.Timestamp(p["issued_at"])
        key = f'{p["time"]}|{p["sym"]}'
        if key in seen:
            continue
        seen.add(key)
        due = now.floor("15min") + STEP
        expires = due + HORIZON
        conflict = p.get("flag_down_move") == 1
        status = "PENDING"
        if conflict:
            status = "BLOCKED_CONFLICT"
        elif not (close <= issued <= now and now-close <= MAX_DELAY):
            status = "BLOCKED_STALE_OR_FUTURE"
        elif any(r["symbol"] == p["sym"] and r["status"] in ("PENDING", "SCORED", "DATA_MISSING")
                 and pd.Timestamp(r["entry_due"]) <= due < pd.Timestamp(r["exit_due"]) for r in records):
            status = "BLOCKED_OVERLAP"
        records.append(dict(id=key, symbol=p["sym"], forecast_bar=str(p["time"]),
             issued_at=issued.isoformat(), locked_at=now.isoformat(), source=p["source"], model_sha256=str(p["model_sha256"]),
             p_up_event=float(p["p_up_move"]),p_down_event=float(p["p_down_move"]),
             entry_due=due.isoformat(),exit_due=expires.isoformat(),status=status))
    for r in records:
        if r["status"] != "PENDING":
            continue
        entry, exit_due = pd.Timestamp(r["entry_due"]), pd.Timestamp(r["exit_due"])
        if now < exit_due:
            continue
        d = bars.get(r["symbol"])
        wanted = pd.date_range(entry, exit_due-STEP, freq=STEP)
        if (d is not None and sources.get(r["symbol"]) == r["source"]
                and d.index.is_unique and wanted.isin(d.index).all()):
            a, b = float(d.loc[entry, "o"]), float(d.loc[exit_due-STEP, "c"])
            if np.isfinite(a) and np.isfinite(b) and a > 0 and b > 0:
                gross = b/a-1
                r.update(status="SCORED", entry_open=a, exit_close=b, gross_return=gross,
                         net20=gross-COSTS[0],net40=gross-COSTS[1],scored_at=now.isoformat())
                continue
        if now >= exit_due+MISSING_AFTER:
            r.update(status="DATA_MISSING", scored_at=now.isoformat())
    return records


def summarize(records):
    """Report independent day clusters and model cohorts, not 59 independent wins."""
    cohorts = {}
    for r in records:
        cohorts.setdefault(r["model_sha256"], []).append(r)
    output = []
    for digest, rows in cohorts.items():
        resolved = [r for r in rows if r["status"] == "SCORED"]
        counts = pd.Series([r["status"] for r in rows]).value_counts().to_dict()
        item = dict(model_sha256=digest,counts={k:int(v) for k,v in counts.items()},
                    scored=len(resolved),verdict="WATCH_ONLY")
        if resolved:
            d = pd.DataFrame(resolved)
            d["day"] = pd.to_datetime(d.entry_due,utc=True).dt.floor("D")
            daily = d.groupby("day").net20.mean().sort_index()
            rng = np.random.default_rng(168)
            # Bootstrap day clusters, not individual asset calls.
            lower=float(np.quantile(rng.choice(daily.to_numpy(),size=(10000,len(daily)),replace=True).mean(axis=1), .025))
            item.update(active_days=len(daily),mean_net20_bp=float(d.net20.mean()*1e4),
                        mean_net40_bp=float(d.net40.mean()*1e4),
                        daily_bootstrap_lower_bp=lower*1e4,
                        wins_net20=float((d.net20>0).mean()),
                        candidate_sample_met=len(daily)>=100 and len(d)>=200,
                        # No auto-promotion: accuracy/calibration, actual fees/funding,
                        # publication delay and capacity still need independent audit.
                        note="Paper markouts only; fixed assumed costs; no live or automatic promotion.")
        output.append(item)
    return {"mode":"PAPER_RESEARCH_ONLY","cohorts":output,"trade_signal":"NO TRADE"}


def update(state, predictions, bars, sources, now):
    path=Path(state)/"prospective_fastup.json"
    ledger=json.loads(path.read_text()) if path.exists() else []
    result=advance(ledger,predictions,bars,sources,now)
    # Each write is replaced atomically; GitHub state commits provide history.
    temp=path.with_name(path.name+".tmp")
    temp.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    temp.replace(path)
    summary=Path(state)/"prospective_fastup_summary.json"
    temp=summary.with_name(summary.name+".tmp")
    temp.write_text(json.dumps(summarize(result),indent=2,allow_nan=False)+"\n")
    temp.replace(summary)
    return result
