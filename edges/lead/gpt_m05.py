"""Run python -m edges.lead.gpt_m05 PATH_TO_FOUR_CSVS. No order or signal outputs."""
from pathlib import Path
import sys, hashlib, json
import numpy as np
import pandas as pd
from .gpt_m03 import metrics

SHAS = {"GC":"ff533fece10ae251765bbca0a9fd234ce443cd4a","NQ":"bc84dfc0f54714e94f55ad10f82c86021f338a49","SI":"9408e5cba951f92e1cae7c108ed55ebc6527699b","YM":"15c89a0f5e9a5f03cf740d7c63ba97b164f6de14"}


def load(root, symbol):
    path = root / (symbol + '_1h_20250321_20260415.csv')
    raw = path.read_bytes()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=SHAS[symbol]:
        raise ValueError('wrong source snapshot')
    f = pd.read_csv(path)
    f.index = pd.to_datetime(f.pop('datetime'),utc=True).dt.tz_convert('America/New_York')
    f = f.loc[~f.index.duplicated(keep=False)]
    ok = (np.isfinite(f).all(axis=1) & (f>0).all(axis=1) &
          (f.high>=f[['open','close']].max(axis=1)) & (f.low<=f[['open','close']].min(axis=1)))
    return f.loc[ok]


def stats(rows):
    if not rows:
        return dict(n=0,ok=False)
    m = metrics(rows,'gross')
    m['reverse2'] = m.pop('trend2')
    m['fixed2'] = metrics(rows,'fixed')['net2']
    # metrics subtracts two bp, offset it for a paired return difference.
    delta = metrics(rows,'paired_plus_two')
    m.update(uplift=delta['net2'],uplift_t=delta['t'])
    m['ok'] = bool(m['n']>=50 and m['weeks']>=10 and m['net5']>0 and
                   m['net2']>max(m['fixed2'],m['reverse2'],m['random2']))
    return m


def replay(root, pair):
    data = [load(root,s) for s in pair]
    rows, missed = {}, {}
    for d in pd.bdate_range('2025-03-24','2026-04-14'):
        day = d.date().isoformat()
        times = pd.date_range(day+' 10:00', periods=6, freq='h', tz='America/New_York')
        legs = [f.reindex(times) for f in data]
        gaps = [int(f.open.isna().sum()) for f in legs]
        if any(gaps):
            missed[day] = gaps
            continue
        morning = [float(f.close.iloc[1]/f.open.iloc[0]-1) for f in legs]
        if morning[0]==morning[1]:
            missed[day]='tie'
            continue
        side = 1 if morning[0]>morning[1] else -1
        afternoon = [float(f.open.iloc[5]/f.open.iloc[3]-1) for f in legs]
        fixed = 5000*(afternoon[0]-afternoon[1])
        gross = side*fixed
        rows[day]=dict(side=side, gross=gross, fixed=fixed, paired_plus_two=gross-fixed+2)
    periods = dict(discovery=('2025-03','2025-09'),validation=('2025-09','2026-01'),
                   final=('2026-01','2026-05'))
    scores = {k:stats([(d,r) for d,r in rows.items() if lo<=d<hi])
              for k,(lo,hi) in periods.items()}
    final = scores['final']
    passed = all(m['ok'] for m in scores.values()) and (final['t'] or 0)>=2.5 and (final['uplift_t'] or 0)>=2.5
    return dict(passed=passed,scores=scores,all_sessions=stats(list(rows.items())),
                excluded=missed,ledger=rows)


if __name__=='__main__':
    print(json.dumps({'NQ_YM':replay(Path(sys.argv[1]),('NQ','YM')),
                      'GC_SI':replay(Path(sys.argv[1]),('GC','SI'))},allow_nan=False,indent=2))
