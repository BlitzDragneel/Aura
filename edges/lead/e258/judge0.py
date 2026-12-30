import numpy as np
def st(x):
    x=np.asarray(x,float); n=len(x)
    if n<3: return dict(n=n)
    e=np.cumsum(x); run=m=0
    for v in x: run=run+1 if v<=0 else 0; m=max(m,run)
    w=x[x>0].sum(); l=-x[x<=0].sum(); return dict(n=n,bp=round(x.mean(),2),t=round(x.mean()/x.std(ddof=1)*n**.5,2),win=round((x>0).mean(),3),pf=round(w/l,2),losing_run=m,worst_fall_bp=round((np.maximum.accumulate(np.r_[0,e])-np.r_[0,e]).max()))
