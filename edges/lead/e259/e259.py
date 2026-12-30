import pandas as pd,numpy as np,json
g=pd.read_csv('data/gm.csv'); g.index=pd.PeriodIndex(g.Date,freq='M'); p=g.Price['1968':]; r=p.pct_change()
def S(x): 
    e=(1+x).cumprod(); return dict(a_year=round((e.iloc[-1]**(12/len(x))-1)*100,1),ratio=round(x.mean()/x.std()*12**.5,2),worst_fall=round(((e/e.cummax().clip(lower=1))-1).min()*100,1))
def rule(k):
    s=(p>p.shift(k)).astype(int).where(p.shift(k).notna()); w=s.shift(2); return w,w*r-.002*w.diff().abs().fillna(0)
O={}
for k in(24,12,18,30,36):
    w,x=rule(k)
    for a,b in(('2016-01','2026-11'),('1990-01','2015-12'),('1976-01','1989-12')):
        q=x[a:b]; ww=w[a:b]; d=dict(rule=S(q),hold=S(r[a:b]),switches=int(ww.diff().abs().sum()),share_in=round(ww.mean(),2))
        if k==24:
            rr=r[a:b].to_numpy(); v=ww.to_numpy(); f=lambda v:(lambda z:z.mean()/z.std())(v*rr-.002*np.abs(np.diff(v,prepend=v[0]))); base=f(v); d['above_shifts']=round(float(np.mean([base>f(np.roll(v,i)) for i in range(1,len(v))])),3)
        O[f'{k}m {a[:4]}-{b[:4]}']=d; print(k,a,b,json.dumps(d))
w,x=rule(24); print(pd.DataFrame(dict(w=w,x=x))['2016':].groupby(lambda i:i.year).agg(w=('w','sum'),x=('x',lambda z:round(((1+z).prod()-1)*100,1))).T.to_string()); O['now']=dict(nov=float(p.iloc[-1]),two_years_ago=float(p.iloc[-25]),state='in' if p.iloc[-1]>p.iloc[-25] else 'out'); print(O['now'])
json.dump(O,open('E259_result.json','w'),indent=1)
