"""Crosscheck first-5m metadata against pinned daily count only (no price reading).
No ranking, inactive inference from 404, or real-time historical receipt proof.
Inputs: explicit metadata-only manifest and exact daily archive cache.
"""
import argparse,collections,datetime as dt,hashlib,json,re,urllib.parse
from pathlib import Path
SHA=re.compile(r'[0-9a-f]{64}')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def key(s,m):return f'data/spot/monthly/klines/{s}/1d/{s}-1d-{m}.zip'
def url(s,m):return 'https://data.binance.vision/data/spot/daily/klines/'+urllib.parse.quote(f'{s}/5m/{s}-5m-{m}-01.zip',safe='/')
def stamp(t):
    x=dt.datetime.fromisoformat(t.replace('Z','+00:00'))
    if x.tzinfo is None:raise ValueError('timezone required')
    return x
def check(req,r,daily,allowed_hashes,catalogue_has_month):
    s,m=req['symbol'],req['month'];day=m+'-01';start=stamp(day+'T00:00:00Z')
    if (r.get('symbol'),r.get('month'))!=(s,m):raise ValueError('cache key mismatch')
    if r.get('request_manifest_sha256') not in allowed_hashes:raise ValueError('unknown manifest hash')
    if r.get('archive_url')!=url(s,m):raise ValueError('wrong archive URL')
    if stamp(r['receipt_utc'])<start+dt.timedelta(days=1):raise ValueError('archive receipt precedes full archive day')
    daily_count=None;daily_sha=None
    if daily is not None:
        if not catalogue_has_month or daily['key']!=key(s,m) or not SHA.fullmatch(daily['sha256']):raise ValueError('bad canonical daily archive')
        seen=set()
        for d,_,n in daily['rows']:
            if d in seen or type(n) is not int or n<0:raise ValueError('bad daily date/count')
            seen.add(d)
            if d==day:daily_count=n
        daily_sha=daily['sha256']
    out={'symbol':s,'month':m,'boundary_state':r['state'],'daily_first_count':daily_count,'daily_sha256':daily_sha,
         'catalogue_has_month':catalogue_has_month,'boundary_sha256':r.get('archive_sha256'),'first_trade_count':r.get('first_trade_count'),'receipt_utc':r['receipt_utc']}
    state=r['state']
    if state in ('active','inactive_zero_trade','unknown_missing_first_candle'):
        n=r.get('first_trade_count');nc=r.get('day_candles')
        if (not SHA.fullmatch(r.get('archive_sha256','')) or type(nc) is not int or not 0<=nc<=288 or
            r.get('timestamp_units') not in ('ms','us',None) or (nc>0 and r.get('timestamp_units') is None) or
            r.get('known_after_utc')!=day+'T00:05:00Z' or r.get('first_permitted_look_utc')!=day+'T00:15:00Z'):
            raise ValueError('bad five-minute proof metadata')
        if state=='active' and (type(n) is not int or n<=0 or nc<1):raise ValueError('active must have positive count')
        if state=='inactive_zero_trade' and (type(n) is not int or n!=0 or nc<1):raise ValueError('inactive must have explicit zero')
        if state=='unknown_missing_first_candle' and (n is not None or nc>=288):raise ValueError('missing first candle impossible')
        if state=='active':
            out['qc']='corroborated_positive_first_bar' if daily_count is not None and daily_count>=n else ('contradictory_daily_count' if daily_count is not None else 'unknown_daily_first_day')
        elif state=='inactive_zero_trade':
            out['qc']='explicit_zero_first_bar_daily_count_present' if daily_count is not None else 'explicit_zero_first_bar_daily_count_unknown'
        else:out['qc']='unknown_first_bar_daily_positive' if daily_count and daily_count>0 else 'unknown_first_bar_no_positive_daily_proof'
    elif state in ('unknown_http','unknown_error'):
        if state=='unknown_http' and (type(r.get('http_status')) is not int or not 400<=r['http_status']<600):raise ValueError('HTTP status missing or invalid')
        out['http_status']=r.get('http_status')
        out['qc']='unknown_fetch_daily_positive' if daily_count is not None and daily_count>0 else 'unknown_fetch_no_positive_daily_proof'
    else:raise ValueError('unknown metadata state')
    return out
def load(p):return json.loads(p.read_text())
def run(manifest,cache,output):
    current=load(manifest);assert current['state']=='reviewed_metadata_request_only'
    # Only trust manifests saved for this queue or reviewed prior pending-class/smoke manifests.
    paths=[*Path('.').glob('monthly_boundary_work_requests_*.json'),Path('pending_class_boundary_requests.json'),Path('monthly_boundary_smoke.json')]
    allowed={}; provenance={}
    for p in paths:
        if p.exists():
            obj=load(p)
            if obj.get('state')=='reviewed_metadata_request_only':
                allowed[digest(p)]={(x['symbol'],x['month']) for x in obj['requests']};provenance[digest(p)]=p.name
    cat=load(Path('catalog_manifest.json'))
    if current.get('catalog_sha256')!=digest(Path('catalog_manifest.json')):raise ValueError('pinned catalogue mismatch')
    records=[];pending=0;seen=set()
    for req in current['requests']:
        s,m=req['symbol'],req['month'];k=(s,m)
        if k in seen:raise ValueError('duplicate request')
        seen.add(k);p=cache/f'{s}-{m}.json'
        if not p.exists():pending+=1;continue
        r=load(p);h=r.get('request_manifest_sha256')
        if k not in allowed.get(h,set()):raise ValueError('request absent from cache provenance manifest')
        exists=any(x['key']==key(s,m) for x in cat.get(s,[]))
        dpath=Path('daily')/f'{s}-{m}.json';d=load(dpath) if dpath.exists() else None
        records.append(check(req,r,d,allowed,exists))
    result={'manifest_sha256':digest(manifest),'known_manifests':provenance,'requests':len(seen),'cached':len(records),'not_acquired':pending,
            'qc_counts':dict(collections.Counter(x['qc'] for x in records)),'state_counts':dict(collections.Counter(x['boundary_state'] for x in records)),
            'issues':[x for x in records if x['qc']!='corroborated_positive_first_bar'],
            'note':'Trade counts only. Archive receipt is current research receipt; 00:05 theoretical information boundary, not proof of historical receipt. Unknown remains unknown. No membership or score.'}
    output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('issues','known_manifests')},indent=2));return result
def fixtures():
    s,m='ABCUSDT','2024-02';req={'symbol':s,'month':m};a='a'*64;b='b'*64;h='c'*64
    r={'symbol':s,'month':m,'state':'active','archive_sha256':a,'archive_url':url(s,m),'first_trade_count':7,'day_candles':288,'timestamp_units':'ms','known_after_utc':m+'-01T00:05:00Z','first_permitted_look_utc':m+'-01T00:15:00Z','receipt_utc':'2026-12-26T00:00:00Z','request_manifest_sha256':h}
    d={'key':key(s,m),'sha256':b,'rows':[[m+'-01','100',10]]}
    f=lambda rec=r,day=d,exists=True:check(req,rec,day,{h},exists)['qc']
    assert f()=='corroborated_positive_first_bar'
    assert f(day={**d,'rows':[[m+'-01','100',6]]})=='contradictory_daily_count'
    assert f(day=None,exists=False)=='unknown_daily_first_day'
    assert f(rec={**r,'state':'inactive_zero_trade','first_trade_count':0})=='explicit_zero_first_bar_daily_count_present'
    assert f(rec={**r,'state':'unknown_http','http_status':404})=='unknown_fetch_daily_positive'
    assert f(rec={**r,'state':'unknown_http','http_status':404},day=None,exists=False)=='unknown_fetch_no_positive_daily_proof'
    assert f(rec={**r,'state':'unknown_missing_first_candle','first_trade_count':None,'day_candles':287})=='unknown_first_bar_daily_positive'
    bad=[{**r,'month':'2024-03'},{**r,'request_manifest_sha256':'x'},{**r,'archive_url':'other'},
         {**r,'first_trade_count':0},{**r,'first_trade_count':True},{**r,'day_candles':289},{**r,'known_after_utc':m+'-01T00:00:00Z'},
         {**r,'receipt_utc':m+'-01T00:05:00Z'},{**r,'state':'unknown_missing_first_candle','first_trade_count':None},{**r,'archive_sha256':'x'}]
    for x in bad:
        try:f(rec=x)
        except ValueError:pass
        else:raise AssertionError(x)
    print('PASS',7+len(bad),'synthetic boundary provenance checks')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');p.add_argument('--manifest',type=Path);p.add_argument('--cache',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
    if a.self_test:fixtures()
    else:run(a.manifest,a.cache,a.output)
