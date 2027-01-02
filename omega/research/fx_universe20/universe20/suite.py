"""20 frozen entry hypotheses, independently simulated per asset/strategy/leverage.
Generic market concepts combined into deterministic research rules, not live guidance.
"""
import sys, json, hashlib, zipfile
from pathlib import Path
import numpy as np,pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import fx_replay as base
H=base.H; DAY=base.DAY
SYMS=['EURUSD','GBPUSD','USDJPY','XAUUSD','XAGUSD']
FAMILIES=['channel24','rsi14_recovery','ema20_pullback','tick_activity_channel24','channel6','channel48','inside_bar_expansion','two_close_confirmation','compressed_range_break','liquidity_sweep12','failed_channel24','sma20_50_cross','ema8_21_cross','macd_cross','bollinger_reentry','london_open_range','prior_day_sweep','prior_day_followthrough','range_rejection_activity','aligned_momentum']
PERIODS={'202506':('202505','202506','2025-06-01','2025-07-01'),'202510':('202509','202510','2025-10-01','2025-11-01')}
def ema(x,n):return pd.Series(x).ewm(span=n,adjust=False).mean().to_numpy()
def sma(x,n):return pd.Series(x).rolling(n).mean().to_numpy()
def load(sym,folder,months):
    parts=[]; quality=[]
    for m in months:
        p=folder/f'{sym.lower()}_{m}.zip'
        if not p.exists():raise ValueError('missing archive '+p.name)
        with zipfile.ZipFile(p) as z:
            d=pd.read_csv(z.open(next(n for n in z.namelist() if n.endswith('.csv'))),header=None,usecols=[0,1,2])
        t=pd.to_datetime(d[0],format='%Y%m%d %H%M%S%f',utc=True).astype('int64').to_numpy()+5*H
        b=d[1].to_numpy();a=d[2].to_numpy()
        invalid=int(np.sum(~np.isfinite(b)|~np.isfinite(a)|(b<=0)|(a<b)));back=int(np.sum(np.diff(t)<0))
        quality.append(dict(month=m,rows=len(t),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),invalid=invalid,backwards=back))
        if invalid or back: raise ValueError(json.dumps(quality))
        parts.append((t,b,a))
    t,b,a=[np.concatenate([p[i] for p in parts]) for i in range(3)]
    if not np.all(np.diff(t)>=0):raise ValueError('cross-file regression')
    return t,b,a,quality
def signal(hr,fast,start,end):
    t=hr['t'];o=hr['open'];h=hr['hi'];l=hr['lo'];c=hr['close'];v=hr['n']
    ma20=sma(c,20);ma50=sma(c,50);e20=ema(c,20);e50=ema(c,50);e8=ema(c,8);e21=ema(c,21)
    macd=ema(c,12)-ema(c,26);ms=ema(macd,9)
    d=np.diff(c,prepend=c[0]);g=sma(np.maximum(d,0),14);loss=sma(np.maximum(-d,0),14)
    rsi=np.divide(100*g,g+loss,out=np.full_like(g,50.),where=(g+loss)>0)
    sd=pd.Series(c).rolling(20).std(ddof=0).to_numpy()
    upper=ma20+2*sd;lower=ma20-2*sd
    ranges=h-l
    range6=pd.Series(h).rolling(6).max().to_numpy()-pd.Series(l).rolling(6).min().to_numpy()
    out={k:[] for k in FAMILIES}
    # Session aggregates indexed by bar opening date; prior day only is used.
    day=(t-H)//DAY*DAY
    daydict={}
    for dt in np.unique(day):
        idx=np.flatnonzero(day==dt)
        if len(idx)>=18:daydict[int(dt)]=(float(np.max(h[idx])),float(np.min(l[idx])),float(c[idx[-1]]))
    maxh=lambda i,n:float(np.max(h[i-n:i]))
    minl=lambda i,n:float(np.min(l[i-n:i]))
    cross=lambda x,y,i:1 if x[i-1]<=y[i-1] and x[i]>y[i] else(-1 if x[i-1]>=y[i-1] and x[i]<y[i] else 0)
    for i in range(336,len(c)):
        when=int(t[i]); ts=pd.Timestamp(when,unit='ns',tz='UTC')
        if not start<=when<end or ts.weekday()>=5 or not 7<=ts.hour<=16:continue
        if when-int(t[i-3])!=3*H:continue
        if np.searchsorted(fast['t'],when,side='right')-np.searchsorted(fast['t'],when-H,side='right')!=12:continue
        risk=float(np.mean(ranges[i-335:i+1]/c[i-335:i+1])*.5*np.sqrt(24))
        if not 0<risk<.1:continue
        def add(k,s):
            if s:out[k].append((when,int(s),risk))
        def br(n):return 1 if c[i]>maxh(i,n) else(-1 if c[i]<minl(i,n) else 0)
        b24=br(24); add('channel24',b24)
        add('rsi14_recovery',1 if rsi[i-1]<30<=rsi[i] else(-1 if rsi[i-1]>70>=rsi[i] else 0))
        add('ema20_pullback',1 if c[i]>e50[i] and c[i-1]<=e20[i-1] and c[i]>e20[i] else(-1 if c[i]<e50[i] and c[i-1]>=e20[i-1] and c[i]<e20[i] else 0))
        add('tick_activity_channel24',b24 if v[i]>=2*np.median(v[i-24:i]) else 0)
        add('channel6',br(6));add('channel48',br(48))
        if h[i-1]<h[i-2] and l[i-1]>l[i-2]:
            add('inside_bar_expansion',1 if c[i]>h[i-2] else(-1 if c[i]<l[i-2] else 0))
        add('two_close_confirmation',1 if c[i-1]>maxh(i-1,24) and c[i]>c[i-1] else(-1 if c[i-1]<minl(i-1,24) and c[i]<c[i-1] else 0))
        if range6[i-1]<=np.quantile(range6[i-121:i-1],.25):add('compressed_range_break',br(6))
        top=maxh(i,12); bot=minl(i,12)
        add('liquidity_sweep12',1 if l[i]<bot<c[i] and c[i]>o[i] else(-1 if h[i]>top>c[i] and c[i]<o[i] else 0))
        oldtop=maxh(i-1,24);oldbot=minl(i-1,24)
        add('failed_channel24',1 if c[i-1]<oldbot<c[i] else(-1 if c[i-1]>oldtop>c[i] else 0))
        add('sma20_50_cross',cross(ma20,ma50,i));add('ema8_21_cross',cross(e8,e21,i));add('macd_cross',cross(macd,ms,i))
        add('bollinger_reentry',1 if c[i-1]<lower[i-1] and c[i]>=lower[i] else(-1 if c[i-1]>upper[i-1] and c[i]<=upper[i] else 0))
        dt=when//DAY*DAY; opening=dt+8*H; x=int(np.searchsorted(t,opening))
        if 9<=ts.hour<=12 and x<i and t[x]==opening:
            add('london_open_range',1 if c[i]>h[x] and c[i-1]<=h[x] else(-1 if c[i]<l[x] and c[i-1]>=l[x] else 0))
        prev=dt-DAY
        if prev in daydict:
            hi,lo,close=daydict[prev]
            add('prior_day_sweep',1 if l[i]<lo<c[i] and c[i]>o[i] else(-1 if h[i]>hi>c[i] and c[i]<o[i] else 0))
            if hi>lo:
                pos=(close-lo)/(hi-lo)
                add('prior_day_followthrough',1 if pos>=.75 and c[i]>hi>=c[i-1] else(-1 if pos<=.25 and c[i]<lo<=c[i-1] else 0))
        if ranges[i]>1.5*np.median(ranges[i-24:i]) and v[i]>1.5*np.median(v[i-24:i]) and ranges[i]>0:
            closepos=(c[i]-l[i])/ranges[i]
            add('range_rejection_activity',1 if c[i-1]<c[i-6] and closepos>=.8 else(-1 if c[i-1]>c[i-6] and closepos<=.2 else 0))
        add('aligned_momentum',1 if c[i]>c[i-4]>c[i-24] and l[i]>l[i-1]>l[i-2] and c[i-1]<=c[i-2] else(-1 if c[i]<c[i-4]<c[i-24] and h[i]<h[i-1]<h[i-2] and c[i-1]>=c[i-2] else 0))
    return out
def main():
    root=Path(__file__).resolve().parent
    period=sys.argv[1]; today=PERIODS[period];folder=root/period
    start=int(pd.Timestamp(today[2],tz='UTC').value);end=int(pd.Timestamp(today[3],tz='UTC').value)
    report={'period':period,'start':today[2],'end_exclusive':today[3],'source':'HistData ASCII tick quotes; fixed EST +5h; no overnight positions; observed bid/ask; zero or fixed 1bp per side based on median warmup midpoint; 3sec latency; same BE ladder; isolated-margin exhaustion stress approximation; fractional unit sizing; no Exness execution/commission guarantee','families':FAMILIES,'symbols':{}}
    for sym in SYMS:
        try:
            t,b,a,qc=load(sym,folder,today[:2])
        except (ValueError,AssertionError) as err:
            report['symbols'][sym]={'qc_failed':str(err),'rows':[]}
            print(sym,'QC_FAIL',str(err)[:250],flush=True)
            (folder/'suite.json').write_text(json.dumps(report,indent=2,allow_nan=False));continue
        hr=base.aggregate(t,(b+a)/2,H);fb=base.aggregate(t,b,base.FIVE);fa=base.aggregate(t,a,base.FIVE)
        assert np.array_equal(fb['t'],fa['t'])
        sig=signal(hr,fb,start,end)
        warm=(t<start); stress=float(np.median((a[warm]+b[warm])/2)*.0001)
        rows=[]
        for slip in [0.0,stress]:
            for fam in FAMILIES:
                trades,missed=base.intended(t,b,a,fb,fa,sig[fam],slip)
                for lev in base.LEVS:
                    z=base.simulate(sym,t,b,a,trades,lev,slip)
                    rec=z.pop('records')
                    assert all(pd.Timestamp(x['exit_time'])>pd.Timestamp(x['time']) and pd.Timestamp(x['exit_time']).date()==pd.Timestamp(x['time']).date() and pd.Timestamp(x['exit_time']).hour<=20 for x in rec)
                    assert all(pd.Timestamp(rec[i+1]['time'])-pd.Timestamp(rec[i]['time'])>pd.Timedelta(hours=23,minutes=59) for i in range(len(rec)-1))
                    z.update(family=fam,leverage=lev,stress_bp_per_side=0 if slip==0 else 1,slip=slip,candidates=len(sig[fam]),missed=missed)
                    rows.append(z)
        report['symbols'][sym]={'qc':qc,'rows':rows}
        print(sym,'tick rows',sum(x['rows'] for x in qc),'candidate count',sum(map(len,sig.values())),'variants',len(rows),flush=True)
        (folder/'suite.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
