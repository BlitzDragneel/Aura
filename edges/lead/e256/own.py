"""E256, written separately from the watcher's code: same rule, pandas and zoneinfo."""
import pandas as pd,numpy as np,datetime as dt
from dateutil.easter import easter
def load(f):
    d=pd.read_csv(f); ny=pd.to_datetime(d.t,unit='ms',utc=True).dt.tz_convert('America/New_York').dt.tz_localize(None)+pd.Timedelta(hours=7)
    d['day']=ny.dt.normalize(); d['m']=ny.dt.hour*60+ny.dt.minute
    y=d.day.dt; shut=((y.month==12)&(y.day==25))|((y.month==1)&(y.day==1))
    gf={pd.Timestamp(easter(q))-pd.Timedelta(days=2) for q in range(2019,2028)}
    return d[(y.dayofweek<5)&~shut&~d.day.isin(gf)].reset_index(drop=True)
def trades(d,stopx=.5,late=0):
    g=d.groupby('day'); D=pd.DataFrame(dict(h=g.h.max(),l=g.l.min(),c=g.c.last())); pc=D.c.shift()
    D['N']=(np.maximum(D.h,pc)-np.minimum(D.l,pc)).rolling(20).mean().shift(); D['yh'],D['yl']=D.h.shift(),D.l.shift(); D['mv']=(D.c-pc).abs().shift()
    R=[]
    idx={k:(v[0],v[-1]+1) for k,v in g.indices.items()}; A=d[['t','o','h','l','c','m']].to_numpy()
    for k,x in D[D.N.notna()].iterrows():
        a=A[slice(*idx[k])]; w=np.where((a[:,5]>=60)&(a[:,5]<1430)&((a[:,2]>=x.yh)|(a[:,3]<=x.yl)))[0]
        if not len(w): continue
        i=w[0]; u=a[i,2]>=x.yh; n=a[i,3]<=x.yl
        if u and n: continue
        s=1 if u else -1; e=max(x.yh,a[i,1]) if u else min(x.yl,a[i,1]); r=stopx*x.N
        if late:
            if i+late>=len(a) or a[i+late,5]>=1430: continue
            i+=late; e=a[i,1]
        st=e-s*r; out=None
        for j in range(i,len(a)):
            t,o,h,l,c,m=a[j]
            if j>i and m>=1435: out,why=o,'close'; break
            if j>i and s*(o-st)<=0: out,why=o,'stop'; break
            if (l<=st if s>0 else h>=st): out,why=st,'stop'; break
        if out is None: out,why=a[-1,4],'close'
        R.append((k,s,int(a[i,0]),e,st,out,why,x.N,x.mv,int(x.mv<=.25*x.N)))
    return pd.DataFrame(R,columns='day s t entry stop out why N moved flat'.split())
