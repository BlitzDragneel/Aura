import pandas as pd,numpy as np,json,sys; from own import *
rng=np.random.default_rng(256)
def net(T,rt=None):
    c=np.where(T.why=='stop',1.45,.90) if rt is None else rt
    T=T.copy(); T['g']=T.s*(T.out-T.entry)/T.entry*1e4; T['bp']=T.g-c; T['R']=T.bp*T.entry/1e4/(T.entry-T.stop).abs(); T['y']=T.day.dt.year; return T
def st(x):
    x=np.asarray(x,float); n=len(x)
    if n<3: return dict(n=n)
    e=np.cumsum(x); run=m=0
    for v in x: run=run+1 if v<=0 else 0; m=max(m,run)
    w=x[x>0].sum(); l=-x[x<=0].sum(); return dict(n=n,bp=round(x.mean(),2),t=round(x.mean()/x.std(ddof=1)*n**.5,2),win=round((x>0).mean(),3),pf=round(w/l,2),losing_run=m,worst_fall_bp=round((np.maximum.accumulate(np.r_[0,e])-np.r_[0,e]).max()))
O={}
def show(k,v): O[k]=v; print(k,json.dumps(v,default=str))
W={}
for name,f in(('A_PAXG','PAXGUSDT'),('B_perp','XAUUSDT'),('C_GC','GC')):
    d=load(f'data/{f}.csv'); T=trades(d); W[name]=d
    ts=pd.read_csv(f'data/ts_{f}.csv'); ts['day']=pd.to_datetime(ts.k,unit='D'); 
    J=T.merge(ts,on='day',how='outer',suffixes=('','_ts'),indicator=True); b=J[J._merge=='both']
    show(name+' code check',dict(python=len(T),watcher=len(ts),same_day=len(b),diff_side=int((b.s!=b.s_ts).sum()),diff_flat=int((b.flat!=b.flat_ts).sum()),diff_out=int(((b.out-b.out_ts).abs()>.011).sum()),diff_why=int((b.why!=b.why_ts).sum())))
    if name=='A_PAXG': T=T[T.day>='2020-09-01']
    if name=='C_GC': T=T[T.day>='2024-12-30']
    T=net(T); F=T[T.flat==1]; X=T[T.flat==0]
    show(name+' span',[str(F.day.min())[:10],str(F.day.max())[:10]])
    show(name+' flat days',st(F.bp)); show(name+' flat R',st(F.R)); show(name+' stress 4bp',st(net(F,4).bp)); show(name+' not flat',st(X.bp)); show(name+' all breaks',st(T.bp))
    show(name+' by year',{int(y):[len(q),round(q.bp.mean(),1),round(q.R.sum(),1)] for y,q in F.groupby('y')})
    show(name+' halves',{h:st(q.bp) for h,q in F.groupby(np.where(F.y<=2023,'2020-23','2024-26'))}); show(name+' sides',{int(s):st(q.bp) for s,q in F.groupby('s')})
    cnt=F.groupby('y').size(); dr=np.array([np.concatenate([rng.choice(T.bp[T.y==y].values,n,replace=False) for y,n in cnt.items()]).mean() for _ in range(2000)]); show(name+' beats random days',round(float((F.bp.mean()>dr).mean()),4))
    k=int(np.ceil(len(F)*.05)); show(name+' without best 5%',st(F.sort_values('bp').iloc[:-k].sort_index().bp))
    L=net(trades(d,late=1)); L=L[(L.flat==1)&(L.day>=F.day.min())]; show(name+' one bar late',st(L.bp))
d=W['A_PAXG']; G={}
for sx in(.35,.5,.75,1.):
    T=trades(d,sx); T=net(T[T.day>='2020-09-01'])
    for fl in(.15,.2,.25,.3,.35): q=T[T.moved<=fl*T.N]; G[f'{fl}/{sx}']=[len(q),round(q.bp.mean(),1),st(q.bp)['t']]
show('A grid flat/stop [n,bp,t]',G)
json.dump(O,open('E256_result.json','w'),indent=1,default=str)
