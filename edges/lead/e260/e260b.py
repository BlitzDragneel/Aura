import numpy as np,contextlib,io
s=open('e260.py').read(); s=s[:s.index("O['2020-22']")]
s=s.replace("s=open('morning.py').read()","s=open('morning.py').read().replace(\"return dict(days=days\",\"globals()['RAW']=out; return dict(days=days\")")
with contextlib.redirect_stdout(io.StringIO()): exec(s); old={k:[x for x in v if x is not None] for k,v in RAW.items()}
with contextlib.redirect_stdout(io.StringIO()): run('data/PAXG_new_1m.csv','2024-12-30')
new={k:[x for x in v if x is not None] for k,v in RAW.items()}
print('old',st(old['confirmed'])); print('new',st(new['confirmed'])); allc=old['confirmed']+new['confirmed']; print('pooled',st(allc)); print('pooled 4bp',st([x-3.1 for x in allc]))
x=sorted(allc); print('without best 5%',st(x[:-10]))
rng=np.random.default_rng(260)
for n,q in(('old',old),('pooled',{k:old[k]+new[k] for k in old})):
    d=np.array(q['delayed']); m=np.mean(q['confirmed']); r=np.array([rng.choice(d,len(q['confirmed']),replace=False).mean() for _ in range(20000)]); print(n,'beats random picks of the same delayed trades',round((m>r).mean(),4))
sd=np.std(allc); print('sd',sd.round(1),'trades for t2 at mean',round((2*sd/np.mean(allc))**2))
