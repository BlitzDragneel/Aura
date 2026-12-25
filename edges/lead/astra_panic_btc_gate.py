"""Fixed retrospective BTC context diagnostic, paper only.
Plan: issue #3 comment 8076212117. No threshold search. Source-unverified
Panic H1 historical markouts from earlier fixed replay; not fresh validation.
Requires frozen paper_snapshot.json / paired_score.json from ladder replay.
"""
import argparse, collections, json, math, pathlib
import numpy as np
import pandas as pd
from astra_panic_tp_ladder_replay import query, parse_bars, HOUR, ms

P=pathlib.Path(__file__).parent
MID='2026-12-01T09:00:00+00:00'
def btc_ret(b, fill):
    times=[fill-n*HOUR for n in range(25,0,-1)]
    if any(t not in b for t in times):return None
    return b[times[-1]][3]/b[times[0]][3]-1
def t_week(rows, values):
    if len(values)<2:return None
    m=float(np.mean(values));g=collections.defaultdict(float)
    for row,x in zip(rows,values):
        d=pd.Timestamp(row['opened']).isocalendar()
        g[(d.year,d.week)]+=float(x-m)
    den=math.sqrt(sum(v*v for v in g.values()))
    return m*len(values)/den if len(g)>1 and den>0 else None
def metrics(rows, rule):
    if not rows:return {'n':0}
    raw=np.array([r['result'][rule]['net'] for r in rows])
    keep=np.array([r['btc_return']>=0 for r in rows])
    kept=raw[keep]; skipped=raw[~keep];gate=np.where(keep,raw,0.)
    return dict(n=len(raw),kept=int(keep.sum()),skipped=int((~keep).sum()),
        original_all_signal_mean_pct=100*float(raw.mean()),gate_all_signal_mean_pct=100*float(gate.mean()),
        kept_avg_pct=100*float(kept.mean()) if len(kept) else None,
        skipped_avg_pct=100*float(skipped.mean()) if len(skipped) else None,
        kept_win_pct=100*float((kept>0).mean()) if len(kept) else None,
        net_increment_pct=100*float((gate-raw).mean()),increment_t=t_week(rows,gate-raw),
        kept_mean_t=t_week([r for r,k in zip(rows,keep) if k],kept))
def main():
    meta=json.loads((P/'paper_snapshot.json').read_text())['trades'];prior=json.loads((P/'paired_score.json').read_text())['rows']
    by={t['id']:t for t in meta}
    assert len(meta)==92 and len(prior)==92 and len(by)==92
    cache=P/'btc_gate_hours.json'
    if not cache.exists():
        start=min(ms(t['entry_bar']) for t in meta)-25*HOUR;end=max(ms(t['entry_bar']) for t in meta)-1
        rows=[]
        for a in range(start,end+1,1000*HOUR):
            rows.extend(query('/fapi/v1/klines',symbol='BTCUSDT',interval='1h',startTime=a,endTime=min(end,a+1000*HOUR-1),limit=1000))
        cache.write_text(json.dumps(rows,separators=(',',':'))+'\n')
    b=parse_bars(json.loads(cache.read_text()),HOUR)
    # all source-unverified prior outcome rows retained; labels require 25 consecutive closes.
    scored=[];missing=[]
    for r in prior:
        if not r.get('result'):missing.append((r['id'],'previous replay unscorable'));continue
        ret=btc_ret(b,ms(by[r['id']]['entry_bar']))
        if ret is None:missing.append((r['id'],'BTC hourly context incomplete'));continue
        scored.append(dict(r,btc_return=ret))
    summary={'frozen_cohort':92,'scorable':len(scored),'missing':dict(collections.Counter(s for _,s in missing)), 'btc_hours':len(b),'source':'Binance UM BTCUSDT 1h'}
    for label,ss in [('all',scored),('first',[r for r in scored if r['opened']<MID]),('second',[r for r in scored if r['opened']>=MID])]:
        summary[label]={rule:metrics(ss,rule) for rule in ('original','ladder')}
    print(json.dumps(summary,indent=2))
    (P/'btc_gate_result.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
def self_test():
    f=100*HOUR;b={f-i*HOUR:(1,1,1,float(26-i)) for i in range(25,0,-1)};b[f]=(1,1,1,9999.)
    assert btc_ret(b,f)==24.0 # last completed close 25, first 1; future fill bar excluded
    del b[f-HOUR];assert btc_ret(b,f) is None
    print('2 synthetic causal coverage checks passed')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--self-test',action='store_true');p=a.parse_args()
    if p.self_test:self_test()
    else:main()
