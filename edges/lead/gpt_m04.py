"""python -m edges.lead.gpt_m04 PATH_TO_NQ_DIRECTORY"""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from .gpt_m03 import metrics


def read(root, minutes):
    p = root / f'NQ_{minutes}min_20260120_20260415.csv'
    raw = p.read_bytes()
    sha = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    expected = {15:'bba80e9af16ef361e605602537f89a24825cb1c0',
                30:'81a385f4c8914b1253428b1c5fb2412eff8a7838'}
    if sha != expected[minutes]:
        raise ValueError('source revision mismatch')
    f = pd.read_csv(p)
    f.index = pd.to_datetime(f.pop('datetime'),utc=True).dt.tz_convert('America/New_York')
    return f.loc[~f.index.duplicated(keep=False),['open','high','low','close','volume']]


def valid(f):
    return (np.isfinite(f.values).all() and (f.values>0).all() and
            (f.low<=f[['open','close']].min(axis=1)).all() and
            (f.high>=f[['open','close']].max(axis=1)).all())


def replay(root):
    q,h = read(root,15),read(root,30)
    missing,ledger = {},{}
    for d in pd.bdate_range('2026-01-20','2026-04-15'):
        day = d.date().isoformat()
        if day in ('2026-02-16','2026-04-03'):
            continue
        idx = pd.date_range(day+' 09:30',periods=10,freq='15min',tz='America/New_York')
        a,b = q.reindex(idx),h.reindex(idx[::2])
        if not valid(a) or not valid(b):
            missing[day]='absent, duplicate or invalid'
            continue
        pair = a.groupby(np.arange(10)//2).agg(dict(open='first',high='max',low='min',close='last'))
        if not np.array_equal(pair.values,b.iloc[:,:4].values):
            missing[day]='OHLC conflict'
            continue
        lo,hi = a.low.iloc[:2].min(),a.high.iloc[:2].max()
        c = a.close.iloc[2:4]
        side = -1 if c.min()>hi else 1 if c.max()<lo else 0
        r = ledger[day] = dict(side=side)
        if side:
            r.update(entry=a.open.iloc[4],delayed=a.open.iloc[6],exit=a.open.iloc[8])
            for field,entry in [('open_bp','entry'),('post_lock_bp','delayed')]:
                r[field]=side*(r['exit']/r[entry]-1)*10000
    report={}
    for label in ('before','after','all'):
        rows=[(k,r) for k,r in ledger.items() if r['side'] and
              (label=='all' or (k<'2026-03-09')==(label=='before'))]
        report[label]={f:metrics(rows,f) for f in ('open_bp','post_lock_bp')}
    coverage=len(ledger)/(len(ledger)+len(missing))
    passed=coverage>=.95 and all(x['n']>=25 and x['weeks']>=12 and (x['t'] or 0)>=2
                                 for x in report['all'].values()) and all(
        x.get('net5',0)>0 for part in ('before','after') for x in report[part].values())
    return dict(eligible=len(ledger),excluded=missing,coverage=coverage,encouraging=passed,
                summary=report,ledger=ledger)


if __name__=='__main__':
    print(json.dumps(replay(Path(sys.argv[1])),indent=2,allow_nan=False))
