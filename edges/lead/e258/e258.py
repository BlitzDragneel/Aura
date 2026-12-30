import pandas as pd,numpy as np,json
from own import load
from judge0 import st
rng=np.random.default_rng(258)
def rsi(c,n=14):
    d=np.diff(c,prepend=c[0]); u=pd.Series(np.maximum(d,0)).ewm(alpha=1/n,adjust=False).mean(); v=pd.Series(np.maximum(-d,0)).ewm(alpha=1/n,adjust=False).mean(); return (100-100/(1+u/v.replace(0,1e-12))).to_numpy()
def daily(d):
    g=d.groupby('day'); D=pd.DataFrame(dict(h=g.h.max(),l=g.l.min(),c=g.c.last())); pc=D.c.shift()
    D['N']=(np.maximum(D.h,pc)-np.minimum(D.l,pc)).rolling(20).mean(); a,b=D.c.rolling(50).mean(),D.c.rolling(200).mean()
    D['tr']=np.where(b.isna(),0,np.where((D.c>a)&(D.c>b),1,np.where((D.c<a)&(D.c<b),-1,0))); return D[['N','tr']].shift()
def exits(o,h,l,c,di,i,s,e,stop,tgt):
    end=di[i]+5
    for j in range(i,len(o)):
        if di[j]>=end: return o[j],'time',j
        if j>i and s*(o[j]-stop)<=0: return o[j],'stop',j
        if (l[j]<=stop if s>0 else h[j]>=stop): return stop,'stop',j
        if (h[j]>=tgt if s>0 else l[j]<=tgt): return tgt,'target',j
    return c[-1],'end',len(o)-1
def run(d,D,use_rsi=True,levels=(.5,.618)):
    d=d.reset_index(drop=True); o,h,l,c=[d[x].to_numpy() for x in 'ohlc']; days=d.day.drop_duplicates().tolist(); pos={k:i for i,k in enumerate(days)}; di=d.day.map(pos).to_numpy()
    R=rsi(c); N=d.day.map(D.N).to_numpy(); TR=d.day.map(D.tr).fillna(0).to_numpy()
    hid=(d.t//3600000).to_numpy(); st_=np.flatnonzero(np.r_[True,hid[1:]!=hid[:-1]]); en=np.r_[st_[1:],len(d)]
    H1=np.maximum.reduceat(h,st_); L1=np.minimum.reduceat(l,st_); C1=c[en-1]; m50=pd.Series(C1).rolling(50).mean().to_numpy(); m200=pd.Series(C1).rolling(200).mean().to_numpy()
    out=[]
    for s in(1,-1):
        X,Y=(H1,L1) if s>0 else (-L1,-H1)      # in mirrored space the push always goes up
        xo,xh,xl=(o,h,l) if s>0 else(-o,-l,-h); xC=s*C1; a50,a200=s*m50,s*m200
        L=None; ext=-1e18; exb=-1; done=set(); dead=True; pushes=0
        for b in range(220,len(st_)-1):
            p=b-10                           # low at p is known once bar b has closed
            if Y[p]<Y[p-10:p].min() and Y[p]<Y[p+1:b+1].min():
                L=Y[p]; w=X[p:b+1]; k=int(np.argmax(w)); ext=w[k]; exb=p+k; done=set(); dead=False; pid=(s,p)
            elif L is not None and X[b]>ext: ext=X[b]; exb=b; 
            if L is None or dead: continue
            # next hour's 5-minute bars, with H fixed on closed hours (at least one hour old)
            for i in range(st_[b+1],en[b+1]):
                if TR[i]!=s or not N[i]>0 or ext-L<N[i] or not(xC[exb]>a50[exb] and xC[exb]>a200[exb]): break
                rng_=ext-L; stop=ext-.786*rng_
                if xh[i]>ext: break
                hit=False
                for lv in levels:
                    if lv in done: continue
                    if xl[i]<=ext-lv*rng_ and ((R[i]<30 if s>0 else R[i]>70) or not use_rsi) and i+1<len(d):
                        e=xo[i+1]
                        if stop<e<ext and xl[i]>stop:
                            done.add(lv); ex,why,j=exits(o,h,l,c,di,i+1,s,o[i+1],s*stop,s*ext); out.append((d.day[i+1],pid,s,lv,i+1,j,o[i+1],s*stop,s*ext,ex,why))
                if xl[i]<=stop: dead=True; break
    T=pd.DataFrame(out,columns='day push s lv i j e stop tgt x why'.split()); return T,(o,h,l,c,di,TR,d)
def score(T,rt=None):
    T=T.copy(); k=np.where(T.why=='stop',1.45,.9) if rt is None else rt
    T['bp']=T.s*(T.x-T.e)/T.e*1e4-k; T['R']=T.bp*T.e/1e4/(T.e-T.stop).abs(); return T
def by_push(T): return T.groupby('push').agg(day=('day','first'),R=('R','mean'),bp=('bp','mean')).sort_values('day')
def rand(T,A,n):
    o,h,l,c,di,TR,d=A; ym=(d.day.dt.year*12+d.day.dt.month).to_numpy(); pool={}; S=[]
    for q in T.itertuples():
        key=(ym[q.i],q.s)
        if key not in pool: pool[key]=np.flatnonzero((ym==key[0])&(TR==q.s))
        ii=rng.choice(pool[key],n); a=(q.e-q.stop)/q.e; b=(q.tgt-q.e)/q.e; r=[]
        for i in ii:
            e=o[i]; ex,why,_=exits(o,h,l,c,di,i,q.s,e,e*(1-a),e*(1+b)); r.append((q.s*(ex-e)/e*1e4-(1.45 if why=='stop' else .9))/1e4/abs(a))
        S.append(r)
    S=pd.DataFrame(S); S['push']=T.push.values; return S.groupby('push').mean().mean().to_numpy()
if __name__=='__main__':
    O={}; 
    def show(k,v): O[k]=v; print(k,json.dumps(v,default=str))
    P=load('data/PAXGUSDT.csv'); DP=daily(P)
    for name,d in(('PAXG',P),('PERP',load('data/XAUUSDT.csv'))):
        T0,A=run(d,DP); T=score(T0); B=by_push(T)
        show(name+' span',[str(T.day.min())[:10],str(T.day.max())[:10],'entries',len(T),'exits',T.why.value_counts().to_dict()])
        show(name+' R per push',st(B.R)); show(name+' bp per push',st(B.bp)); show(name+' stress R',st(by_push(score(T0,4)).R))
        show(name+' halves R',{k:st(q.R) for k,q in B.groupby(np.where(B.day.dt.year<=2023,'2021-23','2024-26'))}); show(name+' years R',{int(y):[len(q),round(q.R.sum(),1)] for y,q in B.groupby(B.day.dt.year)})
        r=rand(T,A,1000); show(name+' random entries',dict(mean=round(r.mean(),3),p95=round(np.quantile(r,.95),3),beaten=round(float((B.R.mean()>r).mean()),3)))
        show(name+' sides R',{int(s):st(by_push(q).R) for s,q in T.groupby('s')}); show(name+' level R',{str(s):st(q.R) for s,q in T.groupby('lv')})
        show(name+' no RSI R',st(by_push(score(run(d,DP,False)[0])).R))
    json.dump(O,open('E258_result.json','w'),indent=1,default=str)
