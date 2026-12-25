"""Public Binance UM symbol ADL risk snapshot (research-only; no private API).
Docs describe LOW/MEDIUM/HIGH; preserve raw enums (including undocumented
MIDDLE or EXTREMELY_HIGH) and do not silently map them into a trading signal.
One unauthenticated GET per scheduled wake, append distinct snapshots only.
"""
import argparse, collections, datetime as dt, hashlib, json, os, pathlib, tempfile, urllib.request
from market_observatory import now, to_dt, unix_ms, digest, save
URL='https://fapi.binance.com/fapi/v1/symbolAdlRisk'
DOC='https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data'
VERSION='adl-risk-observation-v1'
FIXED={'BTCUSDT','ETHUSDT','SOLUSDT','XAUUSDT','XAGUSDT'}
DOC_ENUM={'LOW','MEDIUM','HIGH'}
FRESH_MAX_SECONDS=35*60 # 30m documented refresh + 5m tolerance; a QC convention, not strategy threshold
def normalize(raw,receipt):
    received=to_dt(receipt)
    if received is None:raise ValueError('receipt timestamp unavailable')
    if isinstance(raw,dict):raw=[raw]
    if not isinstance(raw,list) or not raw:raise ValueError('missing ADL data')
    by={}
    for x in raw:
        sym=x.get('symbol');risk=x.get('adlRisk');at=unix_ms(x.get('updateTime'))
        if not isinstance(sym,str) or not sym or not isinstance(risk,str) or not risk or at is None:raise ValueError('unexpected ADL response row')
        age=(received-to_dt(at)).total_seconds()
        row=dict(symbol=sym,risk_raw=risk,update_at=at,receipt_at=receipt,age_seconds=age,
                 documented_enum=risk.upper() in DOC_ENUM,source_state='future_timestamp' if age<0 else 'stale' if age>FRESH_MAX_SECONDS else 'fresh',
                 paper_only=True,trade_signal=False)
        if sym in by:raise ValueError('duplicate symbol; response not trusted')
        by[sym]=row
    return by
def merge(ledger,rows,receipt,response_hash):
    if ledger['version']!=VERSION:raise ValueError('invalid ledger')
    stable=[(sym,x['risk_raw'],x['update_at']) for sym,x in sorted(rows.items())]
    key=digest(stable)
    if key not in ledger['snapshots']:
        ledger['snapshots'][key]={'first_received_at':receipt,'response_sha256':response_hash,'symbols':rows}
        nnew=1
    else:nnew=0
    ledger['latest']={'checked_at':receipt,'snapshot_id':key,'new_snapshot':bool(nnew),'status':'ok'}
    # The per-check age differs even when source update hasn't changed.
    counts=collections.Counter(x['risk_raw'] for x in rows.values())
    quality=collections.Counter(x['source_state'] for x in rows.values())
    return {'count':len(rows),'enums_raw':dict(counts),'quality':dict(quality),'undocumented_count':sum(not x['documented_enum'] for x in rows.values()),
            'fixed_symbols':{s:rows.get(s,None) for s in sorted(FIXED)},'unique_snapshots':len(ledger['snapshots']),'new_snapshot':bool(nnew),'trade_signals':0}
def run(path):
    p=pathlib.Path(path);ledger=json.loads(p.read_text()) if p.exists() else {'version':VERSION,'snapshots':{}}
    try:
        req=urllib.request.Request(URL,headers={'User-Agent':'OMEGA Research Observatory'})
        with urllib.request.urlopen(req,timeout=18) as f:
            if f.geturl()!=URL:raise ValueError('unexpected redirect')
            raw=f.read(1_000_001)
            if len(raw)>1_000_000:raise ValueError('response too large')
            receipt=now()
        rows=normalize(json.loads(raw),receipt)
        result=merge(ledger,rows,receipt,hashlib.sha256(raw).hexdigest())
    except Exception as e:
        ledger['latest']={'checked_at':now(),'status':'error','error':str(e)[:180]}
        result={'status':'error','trade_signals':0,'saved_snapshots':len(ledger['snapshots']),'message':str(e)[:180]}
    save(p,ledger);return result
def self_test():
    stamp='2026-01-01T00:00:00+00:00';at=int(to_dt(stamp).timestamp()*1000)
    raw=[{'symbol':'BTCUSDT','adlRisk':'LOW','updateTime':at},{'symbol':'ETHUSDT','adlRisk':'MIDDLE','updateTime':at},{'symbol':'SOLUSDT','adlRisk':'EXTREMELY_HIGH','updateTime':at}]
    t='2026-01-01T00:20:00+00:00';r=normalize(raw,t)
    assert r['BTCUSDT']['documented_enum'] and not r['ETHUSDT']['documented_enum'] and not r['SOLUSDT']['documented_enum']
    assert r['BTCUSDT']['source_state']=='fresh'
    assert normalize(raw,'2026-01-01T00:40:00+00:00')['BTCUSDT']['source_state']=='stale'
    assert normalize(raw,'2025-12-31T23:59:00+00:00')['BTCUSDT']['source_state']=='future_timestamp'
    l={'version':VERSION,'snapshots':{}};x=merge(l,r,t,'synthetic')
    assert x['trade_signals']==0 and x['unique_snapshots']==1
    r2=normalize(raw,'2026-01-01T00:25:00+00:00')
    assert merge(l,r2,'2026-01-01T00:25:00+00:00','synthetic')['unique_snapshots']==1
    try:normalize(raw+[raw[0]],t);raise AssertionError('duplicate accepted')
    except ValueError:pass
    print('7 synthetic timestamp/enum/dedup/unknown checks passed')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');p.add_argument('--ledger');a=p.parse_args()
    if a.self_test:self_test()
    if a.ledger:print(json.dumps(run(a.ledger),indent=2))
