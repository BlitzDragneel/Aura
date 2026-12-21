"""Run with python gpt_m02.py PATH_TO_MEMORY. See GPT_M02_index_confirmation.md."""
import sys, json, hashlib
from pathlib import Path
import pandas as pd
import numpy as np

def score(x):
    y = np.asarray(x, float)-2
    n = len(y)
    if not n:
        return dict(n=0)
    return dict(n=n, net2=float(y.mean()), net5=float(y.mean()-3),
                win2=float((y>0).mean()), t=float(y.mean()*np.sqrt(n)/y.std(ddof=1))
                if n>1 and y.std(ddof=1)>0 else None)

def signal(d):
    hi, lo = d.h.iloc[:2].max(), d.l.iloc[:2].min()
    side = 1 if d.c.iloc[2]>hi else -1 if d.c.iloc[2]<lo else 0
    if not side:
        return None
    ok = bool(d.c.iloc[3]>hi if side==1 else d.c.iloc[3]<lo)
    a,b,e = [float(d.o.iloc[i]) for i in (3,4,8)]
    return dict(side=side, confirmed=ok, early=a, late=b, exit_price=e,
                early_bp=side*(e/a-1)*10000, late_bp=side*(e/b-1)*10000)

def run(path):
    data=pd.read_csv(path)
    data.index=pd.to_datetime(data.t,utc=True).dt.tz_convert('America/New_York')
    if not data.index.is_unique:
        raise ValueError('duplicate timestamps')
    rows=[]
    missing=[]
    valid=0
    for day in pd.bdate_range('2026-09-09','2026-12-18'):
        date=day.date().isoformat()
        if date=='2026-11-26':
            continue
        idx=pd.date_range(date+' 09:30',periods=9,freq='15min',tz='America/New_York')
        d=data.reindex(idx)[['o','h','l','c']]
        if (not np.isfinite(d.values).all() or (d.values<=0).any()
            or (d.h<d[['o','l','c']].max(axis=1)).any()
            or (d.l>d[['o','h','c']].min(axis=1)).any()):
            missing.append(date)
            continue
        valid+=1
        s=signal(d)
        if s:
            rows.append(dict(date=date,**s))
    report=dict(blob=hashlib.sha1(b'blob '+str(path.stat().st_size).encode()+b'\0'+path.read_bytes()).hexdigest(),
                valid=valid, missing=missing)
    passed=True
    for label,sub in [('first',[r for r in rows if r['date']<'2026-11-01']),
                      ('second',[r for r in rows if r['date']>='2026-11-01']),('all',rows)]:
        yes=[r for r in sub if r['confirmed']]
        no=[r for r in sub if not r['confirmed']]
        a=score([r['early_bp'] for r in sub])
        b=score([r['early_bp'] for r in yes])
        c=score([r['late_bp'] for r in yes])
        report[label]=dict(all_early=a,confirmed_early=b,confirmed_late=c,
                           rejected_late=score([r['late_bp'] for r in no]))
        if label=='all':
            passed &= (c.get('t') or 0)>=2
        else:
            passed &= c['n']>=20 and c['net5']>0 and c['net2']>max(a['net2'],b['net2'])
    report['passed']=passed
    report['ledger']=rows
    return report

if __name__=='__main__':
    print(json.dumps({s:run(Path(sys.argv[1])/(s+'_bars.csv')) for s in ('NAS100','US30')},
                     indent=2,allow_nan=False))
