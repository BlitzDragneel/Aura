"""Forward verdict on the hourly scouts, 28 Dec 2026. Usage: python edges/lead/scout_verdict.py <predictions.csv from bot-state>. Flags are charged a flat 20 bp a round trip."""
import pandas as pd,numpy as np,sys
from sklearn.metrics import roc_auc_score as auc
x=pd.read_csv(sys.argv[1]);x['time']=pd.to_datetime(x.time,utc=True);print(len(x),x.time.min(),x.time.max());x=x[x.fwd.notna()];x['wk']=x.time.dt.strftime('%G-%V');x['d']=x.time.dt.date
print('scored',len(x),'coins',x.sym.nunique(),'hours',x.time.nunique(),'days',x.d.nunique())
for k,s in(('up',1),('down',-1)):
    p,y,f=x[f'p_{k}_move'],x[f'y_{k}_move'],x[x[f'flag_{k}_move']==1];n=s*f.fwd-.002
    dm=n.groupby(f.d).mean();w=n.groupby(f.wk).agg(['mean','size']);r=np.random.default_rng(0);D=list(x.d.unique());g={d:q for d,q in x.groupby('d')}
    b=[]
    for _ in range(500):
        q=pd.concat([g[D[i]] for i in r.integers(0,len(D),len(D))]);b.append(auc(q[f'y_{k}_move'],q[f'p_{k}_move']))
    print(k,'auc',round(auc(y,p),3),'day-bootstrap 95%',np.percentile(b,[2.5,97.5]).round(3),'base',round(y.mean(),4),'flags',len(f),'flag days',f.d.nunique(),'hit',round(f[f'y_{k}_move'].mean(),4),'net bp per flag',round(n.mean()*1e4,1),'per flag-day',round(dm.mean()*1e4,1),'t day',round(dm.mean()/dm.std()*len(dm)**.5,2));print(w.assign(mean=lambda q:(q['mean']*1e4).round()).T.to_string())
    print('  mean p',round(p.mean(),4),'brier skill',round(1-((p-y)**2).mean()/((y.mean()-y)**2).mean(),4))
