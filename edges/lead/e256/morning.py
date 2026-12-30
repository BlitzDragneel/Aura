from judge import st; import pandas as pd,numpy as np,json
def run(f,lo):
    d=pd.read_csv(f); t=pd.to_datetime(d.t,unit='ms'); d['day']=t.dt.normalize(); d['m']=t.dt.hour*60+t.dt.minute; d=d[(t.dt.dayofweek<5)&(d.day>=lo)]
    out={'original':[],'delayed':[],'confirmed':[]}; short=flip=days=0; H=[]
    for k,g in d[(d.m>=780)&(d.m<=1200)].groupby('day'):
        if (k.month,k.day) in((12,25),(1,1)) or k==pd.Timestamp('2025-04-18') or k==pd.Timestamp('2026-04-03'): continue
        a=g.set_index('m'); w=a.loc[780:809]; days+=1
        if len(w)<30: short+=1
        if len(w)<28 or 810 not in a.index: continue
        o,c,h,l=w.o.iloc[0],w.c.iloc[-1],w.h.max(),w.l.min(); r1,r2=(h-l)/o*100,(h/l-1)*100; flip+=(r1>.3)!=(r2>.3)
        if r1<=.3 or c==o: continue
        s=1 if c>o else -1; stop=l if s>0 else h
        def tr(m0):
            e=a.o[m0]
            if s*(e-stop)<=0: return None
            for m,b in a.loc[m0:1199].iterrows():
                if s*(b.o-stop)<=0: return s*(b.o-e)/e*1e4-.9
                if (b.l<=stop if s>0 else b.h>=stop): return s*(stop-e)/e*1e4-.9
            z=a.o[1200] if 1200 in a.index else a.c.iloc[-1]; return s*(z-e)/e*1e4-.9
        out['original'].append(tr(810))
        if 840 in a.index and 839 in a.index:
            x=tr(840); 
            if x is not None:
                out['delayed'].append(x)
                if s*(a.c[839]-(h if s>0 else l))>0: out['confirmed'].append(x)
    return dict(days=days,days_missing_minutes=short,threshold_flips=int(flip),**{k:st([x for x in v if x is not None]) for k,v in out.items()})
M={'PAXG 2024-12-30 on':run('data/PAXGUSDT_1m.csv','2024-12-30'),'PAXG 2026':run('data/PAXGUSDT_1m.csv','2026-01-01'),'XAUUSDT perp Dec 2025 on':run('data/XAUUSDT_1m.csv','2025-12-11')}
print(json.dumps(M,indent=0)); json.dump(M,open('morning_result.json','w'),indent=1)
