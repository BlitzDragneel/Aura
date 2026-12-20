"""E167: read-only daily probability study. No exchange/order client."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd

SYMS = ("BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT")
FIELDS = ["ts", "open", "high", "low", "close", "qv", "taker_qv", "close_ts"]
FEATURES = ["relative_1d", "relative_5d", "return_20d", "taker_bias", "volume_ratio", "range_ratio"]
DAY = 86_400_000
TRAIN_END = pd.Timestamp("2024-01-01", tz="UTC")
FINAL_START = pd.Timestamp("2025-01-01", tz="UTC")
L2 = 0.01
CUT = 0.60


def load_data(directory, asof):
    frames, hashes = {}, {}
    for sym in SYMS:
        path = Path(directory) / (sym + ".csv")
        hashes[sym] = hashlib.sha256(path.read_bytes()).hexdigest()
        d = pd.read_csv(path, names=FIELDS)
        if d.empty or d.isna().any().any() or not np.isfinite(d.to_numpy()).all():
            raise ValueError(f"{sym}: bad data")
        if (d.ts % DAY != 0).any() or d.ts.duplicated().any() or not (d.close_ts == d.ts+DAY-1).all():
            raise ValueError(f"{sym}: bad timestamps")
        d = d.loc[d.close_ts < int(asof.timestamp()*1000)].sort_values("ts")
        if not (d.ts.diff().dropna() == DAY).all():
            raise ValueError(f"{sym}: candle gap")
        if ((d[["open","high","low","close","qv"]] <= 0).any().any()
            or (d.high < d[["open","close","low"]].max(axis=1)).any()
            or (d.low > d[["open","close","high"]].min(axis=1)).any()
            or (d.taker_qv < 0).any() or (d.taker_qv > d.qv).any()):
            raise ValueError(f"{sym}: invalid OHLC or volumes")
        d.index = pd.to_datetime(d.ts, unit="ms", utc=True)
        frames[sym] = d
    common = frames[SYMS[0]].index
    for d in frames.values():
        common = common.intersection(d.index)
    if len(common) < 220 or not (common.to_series().diff().dropna() == pd.Timedelta(days=1)).all():
        raise ValueError("insufficient contiguous common dates")
    if common[-1]+pd.Timedelta(days=1) != asof.floor("D"):
        raise ValueError("stale or incomplete common series")
    return {s:d.loc[common].copy() for s,d in frames.items()}, hashes


def build_rows(frames):
    btc = np.log(frames["BTCUSDT"].close)
    rows = []
    for s, d in frames.items():
        p = np.log(d.close)
        rng = np.log(d.high/d.low)
        if (rng <= 0).any():
            raise ValueError(f"{s}: zero range")
        f = pd.DataFrame(index=d.index)
        f["relative_1d"] = p.diff() - btc.diff()
        f["relative_5d"] = p.diff(5) - btc.diff(5)
        f["return_20d"] = p.diff(20)
        f["taker_bias"] = d.taker_qv/d.qv - 0.5
        f["volume_ratio"] = np.log(d.qv/d.qv.shift(1).rolling(20).mean())
        f["range_ratio"] = np.log(rng/rng.shift(1).rolling(20).mean())
        f["return"] = (d.close/d.open-1).shift(-1)
        f["target_date"] = d.index + pd.Timedelta(days=1)
        f["symbol"] = s
        f["reference_close"] = d.close
        rows.append(f.dropna(subset=FEATURES))
    return pd.concat(rows).sort_values(["target_date","symbol"])


def sigmoid(z):
    return 1/(1+np.exp(-np.clip(z,-35,35)))


def fit(train):
    x = train[FEATURES].to_numpy(float)
    y = (train["return"].to_numpy() > 0).astype(float)
    mu, std = x.mean(axis=0), x.std(axis=0)
    std = np.where(std < 1e-9, 1.0, std)
    x = np.column_stack([np.ones(len(x)),(x-mu)/std])
    beta = np.zeros(x.shape[1])
    penalty = np.diag([0.0]+[L2]*(x.shape[1]-1))
    for _ in range(50):
        p = sigmoid(x@beta)
        grad = x.T@(p-y)/len(y)+penalty@beta
        hess = x.T@((p*(1-p))[:,None]*x)/len(y)+penalty
        step = np.linalg.solve(hess,grad)
        beta -= step
        if np.max(np.abs(step)) < 1e-9:
            break
    return {"mean":mu.tolist(),"std":std.tolist(),"coefficients":beta.tolist(),"base_rate":float(y.mean())}


def predict(frame, model):
    x=(frame[FEATURES].to_numpy(float)-np.array(model["mean"]))/np.array(model["std"])
    return sigmoid(np.column_stack([np.ones(len(x)),x])@np.array(model["coefficients"]))


def metrics(frame, model):
    f=frame.copy()
    f["p"]=predict(f,model)
    f["side"]=np.where(f.p>=CUT,1,np.where(f.p<=1-CUT,-1,0))
    y=(f["return"]>0).astype(float)
    c=f[f.side!=0].copy()
    c["gross"]=c.side*c["return"]
    c["net20"]=c.gross-.002
    c["net40"]=c.gross-.004
    # Daily portfolio holds each of the five fixed asset slots at 20% notional;
    # unused slots remain cash. One daily observation per clustered UTC day.
    daily=c.groupby("target_date").net20.sum().reindex(sorted(f.target_date.unique()),fill_value=0)/len(SYMS)
    equity=(1+daily).cumprod()
    dd=equity/equity.cummax().clip(lower=1)-1
    t=float(daily.mean()/daily.std(ddof=1)*np.sqrt(len(daily))) if daily.std(ddof=1)>0 else 0.
    per={}
    for s in SYMS:
        z=c[c.symbol==s]
        per[s]={"n":len(z),"net20_bp":float(z.net20.mean()*10000) if len(z) else None,
                "net20_sum":float(z.net20.sum())}
    pos=[max(0,v["net20_sum"]) for v in per.values()]
    out={"rows":len(f),"days":int(f.target_date.nunique()),"brier":float(np.mean((f.p-y)**2)),
         "baseline_brier":float(np.mean((model["base_rate"]-y)**2)),
         "accuracy":float(np.mean((f.p>=.5)==y.astype(bool))),
         "calls":len(c),"signal_days":int(c.target_date.nunique()),
         "win_rate_net20":float((c.net20>0).mean()) if len(c) else None,
         "gross_bp":float(c.gross.mean()*10000) if len(c) else None,
         "net20_bp":float(c.net20.mean()*10000) if len(c) else None,
         "net40_bp":float(c.net40.mean()*10000) if len(c) else None,
         "same_timestamps_long_net20_bp":float((c["return"]-.002).mean()*10000) if len(c) else None,
         "daily_t":t,"daily_mean_bp":float(daily.mean()*10000),"max_drawdown":float(dd.min()),
         "max_positive_asset_share":max(pos)/sum(pos) if sum(pos)>0 else 1.,
         "per_asset":per}
    checks={"sample":out["signal_days"]>=100,"brier":out["brier"]<out["baseline_brier"],
            "net20":(out["net20_bp"] or 0)>0,"net40":(out["net40_bp"] or 0)>0,
            "beats_long":len(c)>0 and out["net20_bp"]>out["same_timestamps_long_net20_bp"],
            "daily_t":t>=2 and daily.mean()>0,"diversification":out["max_positive_asset_share"]<=.5}
    out["checks"]=checks
    out["pass"]=all(checks.values())
    return out


def run(directory,asof):
    frames, hashes=load_data(directory,asof)
    rows=build_rows(frames)
    scored=rows.dropna(subset=["return"])
    # Label must be known before split cutoff (target at day end).
    train=scored[scored.target_date<TRAIN_END]
    val=scored[(scored.target_date>=TRAIN_END)&(scored.target_date<FINAL_START)]
    final=scored[scored.target_date>=FINAL_START]
    if train.target_date.nunique()<180 or val.empty or final.empty:
        raise ValueError("insufficient training or evaluation history")
    model=fit(train)
    validation=metrics(val,model)
    holdout=metrics(final,model)
    passed=validation["pass"] and holdout["pass"]
    latest=rows[rows.target_date==rows.target_date.max()].copy()
    latest["p"]=predict(latest,model)
    # Replay produced later than forecast origin; never present as timely entry.
    watch=[{"symbol":r.symbol,"p_up":float(r.p),"reference_close":float(r.reference_close),
            "watch":"UP" if r.p>=CUT else "DOWN" if r.p<=1-CUT else "NEUTRAL"}
           for r in latest.itertuples()]
    return {"experiment":"E167","mode":"PAPER_RESEARCH_ONLY","asof":asof.isoformat(),
            "data_source":"Binance USDT-M futures daily OHLC + quote taker volume",
            "raw_csv_sha256":hashes,"bars_per_asset":len(frames["BTCUSDT"]),
            "first_bar":str(frames["BTCUSDT"].index[0]),"last_bar":str(frames["BTCUSDT"].index[-1]),
            "training_rows":len(train),"training_days":int(train.target_date.nunique()),
            "model":model,"validation":validation,"final":holdout,"verdict":"FORWARD_PAPER_ONLY" if passed else "FAIL",
            "watch_target_utc":str(latest.target_date.iloc[0]),"watch":watch,
            "watch_note":"Uncommitted retrospective snapshot, not a new entry. No actual funding/spread/fill model.",
            "trade_signal":"NO TRADE — research only; live promotion prohibited"}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",required=True,help="directory of headerless feature CSVs with E167 schema")
    p.add_argument("--asof",required=True,help="explicit UTC evaluation time")
    p.add_argument("--out",required=True)
    a=p.parse_args()
    asof=pd.Timestamp(a.asof)
    if asof.tz is None:
        p.error("asof must have timezone")
    result=run(a.data,asof.tz_convert("UTC"))
    Path(a.out).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(result["verdict"],result["validation"],result["final"])
