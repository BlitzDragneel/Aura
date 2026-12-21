"""GPT-M01: frozen market-specific movement/direction event study (not a trading backtest)."""
import json
import hashlib
import numpy as np
import pandas as pd
from premiss import load_candles

MARKETS=("BTC","ETH","GOLD","SP500")
STEP=pd.Timedelta(hours=1)
TRAIN_END=pd.Timestamp("2023-01-01",tz="UTC")
FINAL_START=pd.Timestamp("2025-01-01",tz="UTC")
END=pd.Timestamp("2026-12-20",tz="UTC")
FEATURES=["range_ratio","r1","r2","body","wick","vol24","atr","hour_sin","hour_cos","weekday_sin","weekday_cos"]
CUTOVERS={"GOLD":pd.Timestamp("2025-12-29",tz="UTC"),"SP500":pd.Timestamp("2026-03-23",tz="UTC"),"BTC":pd.Timestamp("2025-09-29",tz="UTC"),"ETH":pd.Timestamp("2025-09-29",tz="UTC")}

def sig(x):
    return 1/(1+np.exp(-np.clip(x,-35,35)))

def fit(df,label):
    x=df[FEATURES].to_numpy(float)
    y=df[label].to_numpy(float)
    mu=x.mean(axis=0); sd=x.std(axis=0); sd=np.where(sd>1e-10,sd,1)
    x=np.column_stack([np.ones(len(x)),(x-mu)/sd])
    w=np.zeros(x.shape[1]); pen=np.diag([0.0]+[.01]*(x.shape[1]-1))
    for _ in range(60):
        p=sig(x@w)
        g=x.T@(p-y)/len(y)+pen@w
        h=x.T@((p*(1-p))[:,None]*x)/len(y)+pen
        delta=np.linalg.solve(h,g); w-=delta
        if np.max(np.abs(delta))<1e-8: break
    return {"mean":mu,"std":sd,"coef":w,"base":float(y.mean())}

def pred(df,m):
    x=(df[FEATURES].to_numpy(float)-m["mean"])/m["std"]
    return sig(np.column_stack([np.ones(len(x)),x])@m["coef"])

def build(d,market):
    d=d.copy()
    d.index=pd.to_datetime(d.ts,unit="ms",utc=True)
    d=d.sort_index()
    if not d.index.is_unique: raise ValueError("duplicate bars")
    d=d[d.index+STEP<=END]
    o,h,l,c=(d[k].astype(float) for k in ("open","high","low","close"))
    good=(o>0)&(h>=o)&(h>=c)&(l<=o)&(l<=c)&(l>0)&(h>l)&(c>0)
    # In old equity proxy history, do not use half-hour terminal bars as 1h bars.
    proxy=market in ("GOLD","SP500")
    if proxy:
        ny=d.index.tz_convert("America/New_York")
        mins=ny.hour*60+ny.minute
        good &= ((d.index>=CUTOVERS[market])|((mins>=570)&(mins+60<=960)&(ny.weekday<5)))
    ts=pd.Series(d.index,index=d.index)
    contiguous=ts.diff().eq(STEP)
    prior2=good&good.shift(1,fill_value=False)&contiguous
    next_ok=good&good.shift(-1,fill_value=False)&good.shift(-2,fill_value=False)&contiguous.shift(-1,fill_value=False)&contiguous.shift(-2,fill_value=False)
    # For historic stock-session proxy, no next row across civil-date boundary.
    if proxy:
        same=(ts.dt.date==ts.shift(-2).dt.date)
        next_ok &= (d.index>=CUTOVERS[market])|same
    p2=((h.rolling(2).max()-l.rolling(2).min())/c).where(prior2)
    # Historical source regimes may change; do not use a window across the cutover.
    cut=CUTOVERS[market]
    next_ok &= ~((d.index<cut)&(ts.shift(-2)>=cut))
    prior2 &= ~((d.index>=cut)&(ts.shift(1)<cut))
    p2=p2.where(prior2)
    k=480 if market in ("BTC","ETH") else 130
    completed=p2.dropna()
    med=completed.rolling(k,min_periods=k//2).median().reindex(d.index).ffill()
    q80=completed.rolling(k,min_periods=k//2).quantile(.8).reindex(d.index).ffill()
    log=np.log(c)
    r1=log.diff().where(contiguous)
    r2=log.diff(2).where(contiguous&contiguous.shift(1,fill_value=False))
    rng=h-l
    tr=pd.concat([rng,(h-c.shift()).abs(),(l-c.shift()).abs()],axis=1).max(axis=1)
    X=pd.DataFrame(index=d.index)
    X["range_ratio"]=p2/med
    X["r1"]=r1; X["r2"]=r2
    X["body"]=(c-o)/rng
    X["wick"]=(np.minimum(c,o)-l-(h-np.maximum(c,o)))/rng
    X["vol24"]=log.diff().rolling(24).std()
    X["atr"]=tr.rolling(14).mean()/c
    X["hour_sin"]=np.sin(2*np.pi*d.index.hour/24); X["hour_cos"]=np.cos(2*np.pi*d.index.hour/24)
    X["weekday_sin"]=np.sin(2*np.pi*d.index.weekday/7); X["weekday_cos"]=np.cos(2*np.pi*d.index.weekday/7)
    X["how"]=d.index.weekday*24+d.index.hour
    future=(pd.concat([h.shift(-1),h.shift(-2)],axis=1).max(axis=1)-pd.concat([l.shift(-1),l.shift(-2)],axis=1).min(axis=1))/c
    ret=c.shift(-2)/o.shift(-1)-1
    X["future_range"]=future
    X["movement"]=(future>=q80).astype(float)
    X["direction"]=(ret>0).astype(float)
    X["ret"]=ret
    X["outcome_end"]=ts+3*STEP
    # Ensure outcome exists and no incomplete/artificial windows.
    ok=next_ok & prior2 & q80.notna() & np.isfinite(X[FEATURES+["future_range","ret"]]).all(axis=1)
    return X.loc[ok].copy()

def prec(y,flags):
    return float(y[flags].mean()) if flags.any() else None

def top(y,score,k):
    if k==0:return None
    indices=np.argsort(-np.asarray(score),kind="stable")[:k]
    return float(y[indices].mean())

def score(df,mm,dm,cut,sched,scut,vcut):
    p=pred(df,mm); q=pred(df,dm)
    y=df.movement.to_numpy(); z=df.direction.to_numpy()
    a=p>=cut; n=int(a.sum())
    s=df.how.map(sched).fillna(mm["base"]).to_numpy()
    v=df.range_ratio.to_numpy()
    mprec=prec(y,a)
    s_same=top(y,s,n); v_same=top(y,v,n)
    brier=float(np.mean((p-y)**2)); b0=float(np.mean((mm["base"]-y)**2))
    side=np.where(q>=.55,1,np.where(q<=.45,-1,0))*a
    # No overlapping 2h directional markouts per instrument; first eligible wins.
    keep=np.zeros(len(df),dtype=bool); until=None
    for i,t in enumerate(df.index):
        if side[i] and (until is None or t+STEP>=until):
            keep[i]=True; until=t+3*STEP
    rr=df.ret.to_numpy(); gross=side[keep]*rr[keep]
    net=gross-.002; net40=gross-.004
    elig_days=int(df.index[keep].normalize().nunique())
    dc=pd.Series(net,index=df.index[keep].normalize()).groupby(level=0).mean()
    tstat=float(dc.mean()/dc.std(ddof=1)*np.sqrt(len(dc))) if len(dc)>1 and dc.std(ddof=1)>0 else None
    dirb=float(np.mean((q-z)**2)); dirb0=float(np.mean((dm["base"]-z)**2))
    mean=lambda w:float(np.mean(w)) if len(w) else None
    out={"n":len(df),"base":float(y.mean()),"movement_alerts":n,"alert_days":int(df.index[a].normalize().nunique()),
         "movement_precision":mprec,"brier":brier,"base_brier":b0,"clock_fixed_precision":prec(y,s>=scut),
         "clock_fixed_n":int((s>=scut).sum()),"vol_fixed_precision":prec(y,v>=vcut),"vol_fixed_n":int((v>=vcut).sum()),
         "clock_same_count":s_same,"vol_same_count":v_same,"direction_brier":dirb,"direction_base_brier":dirb0,
         "direction_count":int(keep.sum()),"direction_days":elig_days,"direction_accuracy":mean((side[keep]*rr[keep])>0),
         "gross_bp":None if not len(gross) else float(gross.mean()*1e4),
         "net20_bp":None if not len(net) else float(net.mean()*1e4),
         "net40_bp":None if not len(net40) else float(net40.mean()*1e4),
         "always_long_net20_bp":None if not len(net) else float((rr[keep]-.002).mean()*1e4),
         "daily_t":tstat,"daily_mean_bp":None if not len(dc) else float(dc.mean()*1e4)}
    out["movement_pass"]=bool(n>=100 and out["alert_days"]>=50 and mprec is not None and mprec>=2*out["base"]
        and mprec>=max(s_same,v_same)+.05 and brier<b0)
    out["direction_pass"]=bool(elig_days>=100 and out["net20_bp"] is not None and out["net20_bp"]>0 and out["net40_bp"]>0
        and out["net20_bp"]>out["always_long_net20_bp"] and tstat is not None and tstat>=2 and dirb<dirb0)
    return out

def run(market):
    d=load_candles(market+"_1h")
    raw_hash=hashlib.sha256(pd.util.hash_pandas_object(d[["ts","open","high","low","close"]],index=False).values.tobytes()).hexdigest()
    x=build(d,market)
    tr=x[(x.index<TRAIN_END)&(x.outcome_end<=TRAIN_END)]
    va=x[(x.index>=TRAIN_END)&(x.index<FINAL_START)&(x.outcome_end<=FINAL_START)]
    fi=x[x.index>=FINAL_START]
    if min(len(tr),len(va),len(fi))<250: raise ValueError("not enough eligible samples")
    mm=fit(tr,"movement"); dm=fit(tr,"direction")
    cut=float(np.quantile(pred(tr,mm),.90))
    sched=tr.groupby("how").movement.mean()
    scut=float(np.quantile(tr.how.map(sched),.90))
    vcut=float(np.quantile(tr.range_ratio,.90))
    validation=score(va,mm,dm,cut,sched,scut,vcut); final=score(fi,mm,dm,cut,sched,scut,vcut)
    s25=score(fi[fi.index.year==2025],mm,dm,cut,sched,scut,vcut)
    s26=score(fi[fi.index.year==2026],mm,dm,cut,sched,scut,vcut)
    movement_ok=validation["movement_pass"] and final["movement_pass"] and all(s["movement_alerts"]>=50 and s["alert_days"]>=25 and s["movement_precision"]>=2*s["base"] for s in (s25,s26))
    direction_ok=validation["direction_pass"] and final["direction_pass"] and all(s["net20_bp"] is not None and s["net20_bp"]>0 for s in (s25,s26))
    return {"market":market,"rows_raw":len(d),"raw_hash":raw_hash,"eligible_rows":len(x),"train":len(tr),
            "first":str(x.index[0]),"last":str(x.index[-1]),"alert_cut":cut,
            "validation":validation,"final":final,"2025":s25,"2026":s26,
            "movement_verdict":"FORWARD_RESEARCH" if movement_ok else "FAIL",
            "direction_verdict":"FURTHER_PAPER_TEST_ONLY" if direction_ok else "FAIL"}

out={}
for m in MARKETS:
    try: out[m]=run(m)
    except Exception as e: out[m]={"error":type(e).__name__+": "+str(e)}
print(json.dumps(out,allow_nan=False,separators=(",",":")))
