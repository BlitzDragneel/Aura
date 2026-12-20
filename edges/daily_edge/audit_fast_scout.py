"""Descriptive audit of frozen forward log, not strategy selection or a live entry."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

def audit(path):
    d=pd.read_csv(path)
    d["time"]=pd.to_datetime(d.time,utc=True)
    if d.duplicated(["time","sym"]).any():
        raise ValueError("duplicate prediction identifiers")
    s=d.dropna(subset=["fwd","y_up_move","y_down_move"]).copy()
    f=s[s.flag_up_move==1].copy()
    if f.empty:
        raise ValueError("no scored up flags")
    f["gross"]=np.expm1(f.fwd)
    f["net14"]=f.gross-.0014
    f["net20"]=f.gross-.002
    f["net40"]=f.gross-.004
    f["day"]=f.time.dt.floor("D")
    per_day=f.groupby("day").net20.mean()
    per_time=f.groupby("time").net20.mean()
    vals=per_day.to_numpy()
    rng=np.random.default_rng(167)
    # Equal-weight active-day resampling: clusters are days, not 59 independent calls.
    boot=rng.choice(vals,size=(20000,len(vals)),replace=True).mean(axis=1)
    # A descriptive sensitivity for overlapping windows: deterministic first call per
    # coin then 4h cooldown. No threshold or rule change is claimed.
    keep=[]
    for sym, rows in f.sort_values("time").groupby("sym"):
        last=None
        for idx, r in rows.iterrows():
            if last is None or r.time>=last+pd.Timedelta(hours=4):
                keep.append(idx)
                last=r.time
    best=f.sort_values("net20",ascending=False)
    dual=f[f.flag_down_move==1]
    return {"source":"bot-state/fast_scouts/predictions.csv",
            "source_sha256":hashlib.sha256(Path(path).read_bytes()).hexdigest(),
            "predictions":len(d),"scored":len(s),"scored_up_flags":len(f),
            "first_flag":str(f.time.min()),"last_flag":str(f.time.max()),
            "up_event_hit_rate":float(f.y_up_move.mean()),"baseline_up_event_rate":float(s.y_up_move.mean()),
            "mean_predicted_p":float(f.p_up_move.mean()),
            "profit_win_rate_net20":float((f.net20>0).mean()),
            "mean_net_bp_14":float(f.net14.mean()*1e4),
            "mean_net_bp_20":float(f.net20.mean()*1e4),
            "mean_net_bp_40":float(f.net40.mean()*1e4),
            "unique_flag_times":len(per_time),"unique_flag_utc_days":len(per_day),
            "equal_active_day_net20_bp":float(per_day.mean()*1e4),
            "active_day_bootstrap_ci_95_bp":[float(x*1e4) for x in np.quantile(boot,[.025,.975])],
            "largest_day_count":int(f.groupby("day").size().max()),
            "net20_excluding_largest_5_calls_bp":float(best.iloc[5:].net20.mean()*1e4),
            "nonoverlap_per_coin_n":len(keep),
            "nonoverlap_per_coin_mean_net20_bp":float(f.loc[keep].net20.mean()*1e4),
            "dual_flag_count":len(dual),
            "dual_flag_mean_net20_bp":float(dual.net20.mean()*1e4) if len(dual) else None,
            "latest_bar_open_utc":str(d.time.max()),
            "latest_flags":d.loc[(d.time==d.time.max())&(d.flag_up_move==1),
              ["sym","close","p_up_move","p_down_move","flag_down_move"]].to_dict("records"),
            "verdict":"WATCH_ONLY",
            "limitations":["Post-hoc descriptive audit; source records close-to-close returns, not attainable fills.",
             "Funding, actual latency, spread, and execution not captured; overlapping coins/time and few active UTC days.",
             "Flags are thresholded event probabilities, not win probabilities; board reports model trained-to date, not immutable per-row model version.",
             "No promotion; preregister prospective evaluation with new locked forecasts and execution-aware marks."]}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("out")
    a=p.parse_args()
    result=audit(a.csv)
    Path(a.out).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result,indent=2))
