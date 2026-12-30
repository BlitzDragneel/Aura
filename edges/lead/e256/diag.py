from judge import *
print('\n=== DIAGNOSTIC, after the result')
R={}
for n,f in(('PAXG','PAXGUSDT'),('PERP','XAUUSDT'),('GC','GC')): R[n]=net(trades(load(f'data/{f}.csv'))).set_index('day')
for a,b,lo in(('PAXG','GC','2024-12-30'),('PAXG','PERP','2026-01-14'),('PERP','GC','2026-01-14')):
    hi=min(R[a].index.max(),R[b].index.max()); A,B=[R[x].loc[lo:hi] for x in(a,b)]; fa,fb=A[A.flat==1],B[B.flat==1]; c=fa.index.intersection(fb.index)
    print(a,b,lo,str(hi)[:10],'|',a,st(fa.bp),'|',b,st(fb.bp),'| same flat days',len(c),'same side',round((fa.s[c]==fb.s[c]).mean(),2),'mean',round(fa.bp[c].mean(),1),round(fb.bp[c].mean(),1))
