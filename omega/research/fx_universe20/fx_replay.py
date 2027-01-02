"""Frozen FX pilot; HistData generic ASCII bid/ask, UTC = fixed EST+5h.
No overnight, no fill guarantees, no broker-specific margin rules. Paper only.
"""
from pathlib import Path
import json, zipfile, hashlib
import numpy as np, pandas as pd
H=3600*10**9; M=60*10**9; DAY=24*H; FIVE=5*M
START=int(pd.Timestamp('2025-06-01',tz='UTC').value); END=int(pd.Timestamp('2025-07-01',tz='UTC').value)
FAMILIES=['breakout','rsi_recovery','trend_pullback','tick_activity_breakout']
LEVS=[5,10,25]
def load(sym):
    parts=[]; quality=[]
    for month in ['202505','202506']:
        p=Path(f'{sym.lower()}_{month}.zip')
        with zipfile.ZipFile(p) as z:
            with z.open(next(n for n in z.namelist() if n.endswith('.csv'))) as f:
                df=pd.read_csv(f,header=None,usecols=[0,1,2],names=['ts','bid','ask'])
        ts=pd.to_datetime(df.ts,format='%Y%m%d %H%M%S%f',utc=True).astype('int64').to_numpy()+5*H
        bid=df.bid.to_numpy(); ask=df.ask.to_numpy()
        invalid=int(np.sum(~np.isfinite(bid)|~np.isfinite(ask)|(bid<=0)|(ask<bid)))
        backwards=int(np.sum(np.diff(ts)<0))
        quality.append(dict(month=month,rows=len(ts),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),invalid=invalid,backwards=backwards))
        assert invalid==backwards==0
        parts.append((ts,bid,ask))
    t,b,a=[np.concatenate([p[i] for p in parts]) for i in range(3)]
    assert np.all(np.diff(t)>=0)
    return t,b,a,quality
def aggregate(t,x,step):
    bins=t//step*step
    i=np.r_[0,np.flatnonzero(np.diff(bins))+1]
    j=np.r_[i[1:]-1,len(t)-1]
    return dict(t=bins[i]+step,open=x[i],close=x[j],lo=np.minimum.reduceat(x,i),hi=np.maximum.reduceat(x,i),n=j-i+1)
def signals(hr):
    c=hr['close']; h=hr['hi']; l=hr['lo']; v=hr['n']; out={f:[] for f in FAMILIES}
    ema20=pd.Series(c).ewm(span=20,adjust=False).mean().to_numpy()
    ema50=pd.Series(c).ewm(span=50,adjust=False).mean().to_numpy()
    d=np.diff(c,prepend=c[0]); g=pd.Series(np.maximum(d,0)).rolling(14).sum().to_numpy(); loss=pd.Series(np.maximum(-d,0)).rolling(14).sum().to_numpy()
    rsi=np.divide(100*g,g+loss,out=np.full_like(g,50.),where=(g+loss)>0)
    for i in range(336,len(c)):
        t=int(hr['t'][i]); ts=pd.Timestamp(t,unit='ns',tz='UTC')
        if not START<=t<END or ts.weekday()>=5 or not 7<=ts.hour<=16: continue
        # Hour must contain activity, and last 24 observations must have full hourly timing (no weekend gap).
        if hr['t'][i]-hr['t'][i-24]!=24*H: continue
        risk=float(np.mean((h[i-335:i+1]-l[i-335:i+1])/c[i-335:i+1])*.5*np.sqrt(24))
        if not 0<risk<.05: continue
        side=1 if c[i]>max(h[i-24:i]) else (-1 if c[i]<min(l[i-24:i]) else 0)
        if side:
            out['breakout'].append((t,side,risk))
            if v[i]>=2*np.median(v[i-24:i]): out['tick_activity_breakout'].append((t,side,risk))
        side=1 if rsi[i-1]<30<=rsi[i] else (-1 if rsi[i-1]>70>=rsi[i] else 0)
        if side: out['rsi_recovery'].append((t,side,risk))
        side=1 if c[i]>ema50[i] and c[i-1]<=ema20[i-1] and c[i]>ema20[i] else (-1 if c[i]<ema50[i] and c[i-1]>=ema20[i-1] and c[i]<ema20[i] else 0)
        if side: out['trend_pullback'].append((t,side,risk))
    return out
def intended(t,b,a,fastB,fastA,sig,slip):
    if not sig:return [],0
    picked=[]; next_ok=0; missed=0
    for when,side,risk_frac in sig:
        if when<next_ok:continue
        i=int(np.searchsorted(t,when+3*10**9))
        if i>=len(t) or t[i]>when+60*10**9: missed+=1;continue
        entry=(a[i]+slip) if side==1 else (b[i]-slip)
        risk=entry*risk_frac; stop=entry-side*risk
        deadline=when//DAY*DAY+20*H
        k=int(np.searchsorted(fastB['t'],when,side='right'))
        j=None; reason='timeout'; max_r=0
        for q in range(k,len(fastB['t'])):
            end=int(fastB['t'][q])
            if end>deadline:break
            # Don't use a bar with any component before entry, or use a mid-bar extreme preceding entry.
            fb=fastB if side==1 else fastA
            use_high=end-FIVE>=t[i]
            mark=float(fb['close'][q])-side*slip
            if end==deadline or side*(mark-stop)<=0:
                j=int(np.searchsorted(t,end+3*10**9));reason='timeout' if end==deadline else 'stop';break
            if use_high:
                extreme=float(fb['hi'][q] if side==1 else fb['lo'][q])-side*slip
                n=min(3,max(0,int(np.floor(side*(extreme-entry)/risk+1e-10))))
                max_r=max(max_r,n)
                if n>=1:
                    new=entry+side*(max(0,n-1)*risk)
                    stop=max(stop,new) if side==1 else min(stop,new)
        if j is None:j=int(np.searchsorted(t,deadline+3*10**9))
        if j>=len(t) or t[j]>deadline+60*10**9 or j<=i:missed+=1;continue
        picked.append(dict(when=int(when),side=side,i=i,j=j,entry=float(entry),risk=float(risk),reason=reason,max_r=max_r))
        next_ok=when+DAY
    return picked,missed
def simulate(sym,t,b,a,trades,lev,slip):
    equity=10000.; peak=equity; dd=0.; closed=[]; liq=0; daystart={}; dayend={}
    for tr in trades:
        i,j,side,entry=tr['i'],tr['j'],tr['side'],tr['entry']
        margin=equity/3; notional=margin*lev
        units=notional if sym=='USDJPY' else notional/entry
        exitp=(b[i:j+1]-slip) if side==1 else(a[i:j+1]+slip)
        pnl=side*units*(exitp-entry)
        if sym=='USDJPY':
            # JPY profit is converted into USD using quoted two-sided conversion.
            pnl=pnl/np.where(pnl>=0,a[i:j+1],b[i:j+1])
        hits=np.flatnonzero(pnl<=-margin)
        n=int(hits[0]) if len(hits) else len(pnl)-1
        liquidated=bool(len(hits));liq+=int(liquidated)
        path=equity+pnl[:n+1]; peaks=np.maximum.accumulate(np.r_[peak,path])[1:]
        dd=max(dd,float(np.max((peaks-path)/peaks)));peak=float(max(peak,np.max(path)))
        old=equity;equity=float(path[-1])
        day=pd.Timestamp(t[i],unit='ns',tz='UTC').strftime('%Y-%m-%d');daystart.setdefault(day,old);dayend[day]=equity
        closed.append(dict(time=pd.Timestamp(t[i],unit='ns',tz='UTC').isoformat(),exit_time=pd.Timestamp(t[i+n],unit='ns',tz='UTC').isoformat(),side=int(side),entry=float(entry),exit_price=float(exitp[n]),reason='isolated_margin_exhausted' if liquidated else tr['reason'],return_pct=(equity/old-1)*100,pnl=float(pnl[n]),peak_r=int(tr['max_r'])))
        if equity<=0:break
    days=[100*(dayend[x]/daystart[x]-1) for x in dayend]
    return dict(trades=len(closed),wins=sum(x['pnl']>0 for x in closed),return_pct=(equity/10000-1)*100,max_drawdown_pct=dd*100,liquidated=liq,best_day=max([0]+days),worst_day=min([0]+days),days_ge20=sum(x>=20 for x in days),records=closed)
def main():
    report={'scope':'June 2025 UTC; May warmup; HistData bid/ask; non-Exness, no live money. FX symmetric entries, 7–16 UTC, exit 20 UTC; 24h embargo, completed hourly signals, 5m close stops; first quote >=3s delay; 1/3 margin, no overnight; continuous sizes, no commissions; observed spread + 0 or 0.5 pip adverse each side; illustrative isolated-margin exhaustion (not broker stopout).','pairs':{}}
    for sym in ('EURUSD','GBPUSD','USDJPY'):
        print('load',sym,flush=True)
        t,b,a,quality=load(sym)
        hr=aggregate(t,(a+b)/2,H);fb=aggregate(t,b,FIVE);fa=aggregate(t,a,FIVE)
        assert np.array_equal(fb['t'],fa['t'])
        sig=signals(hr)
        rows=[]
        for slip in (0.,.005 if sym=='USDJPY' else .00005):
            for family in FAMILIES:
                trades,missed=intended(t,b,a,fb,fa,sig[family],slip)
                for lev in LEVS:
                    ret=simulate(sym,t,b,a,trades,lev,slip);ret.update(family=family,leverage=lev,slippage_pips_each=0 if slip==0 else .5,candidates=len(sig[family]),missed=missed);rows.append(ret)
        report['pairs'][sym]={'qc':quality,'rows':rows}
        print(sym,[(x['family'],x['leverage'],round(x['return_pct'],3),x['trades']) for x in rows if x['slippage_pips_each']==.5],flush=True)
        Path('result.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
