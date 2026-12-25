"""Read-only official world-event metadata intake; never emits trading orders.
First capture is a metadata baseline, NOT a historical real-time receipt record.
RSS headline/link/provider publication vs actual receipt are separate;
USGS occurrence and last revision are separate from publication/receipt.
Only explicit allowlisted URLs fetched. No credentials, no raw data uploaded.
"""
from __future__ import annotations
import argparse, datetime as dt, email.utils, hashlib, json, os, pathlib, tempfile, urllib.request, urllib.parse, xml.etree.ElementTree as ET
UTC=dt.timezone.utc
VERSION='omega-observatory-intake-v1'
SOURCES={
 'fed_press':{'url':'https://www.federalreserve.gov/feeds/press_all.xml','type':'rss','category':'policy_financial_stability','publisher':'Federal Reserve Board'},
 'eia_analysis':{'url':'https://www.eia.gov/rss/todayinenergy.xml','type':'rss','category':'energy_analysis','publisher':'US EIA'},
 'usgs_significant':{'url':'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_week.geojson','type':'geojson','category':'natural_disaster','publisher':'USGS'},
}
LIMIT=4_000_000
def now():return dt.datetime.now(UTC).isoformat()
def to_dt(x):
    if not isinstance(x,str):return None
    try:
        z=dt.datetime.fromisoformat(x.replace('Z','+00:00'))
        return z.astimezone(UTC) if z.tzinfo else None
    except ValueError:return None
def rss_date(x):
    if not x:return None
    try:
        q=email.utils.parsedate_to_datetime(x)
        return q.astimezone(UTC).isoformat() if q.tzinfo else None
    except (ValueError,TypeError,OverflowError):return None
def unix_ms(x):
    if type(x) not in (int,float):return None
    try:return dt.datetime.fromtimestamp(x/1000,UTC).isoformat()
    except (ValueError,OverflowError,OSError):return None
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def bounded_text(x,n=300):
    return ' '.join((x or '').split())[:n]
def url_checked(x):
    d=urllib.parse.urlsplit(x or '')
    return x if d.scheme=='https' and d.netloc and not d.username and not d.password else None
def parse(source,raw):
    s=SOURCES[source]
    if s['type']=='rss':
        if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():raise ValueError('unexpected XML DTD/entity')
        root=ET.fromstring(raw)
        if root.tag!='rss' or root.find('channel') is None:raise ValueError('not a recognized RSS channel')
        out=[]
        for item in root.findall('./channel/item'):
            link=url_checked(item.findtext('link'));guid=bounded_text(item.findtext('guid'),800)
            if not link or not (guid or link):raise ValueError('item missing stable URL/ID')
            title=bounded_text(item.findtext('title'))
            if not title:raise ValueError('empty headline')
            rawdate=bounded_text(item.findtext('pubDate'),80)
            out.append({'native_id':guid or link,'subject':title,'url':link,'occurred_at':None,
                        'source_published_at':rss_date(rawdate),'source_updated_at':None,
                        'source_timestamp_raw':rawdate or None,'category':s['category'],
                        'source_category':bounded_text(item.findtext('category'),100) or None,
                        'kind':'publication','fields':{}})
        return out
    if s['type']=='geojson':
        z=json.loads(raw)
        if z.get('type')!='FeatureCollection' or not isinstance(z.get('features'),list):raise ValueError('not GeoJSON FeatureCollection')
        out=[]
        for x in z['features']:
            d=x['properties'];native=bounded_text(x['id'],150);url=url_checked(d.get('url'))
            if not native or not url:raise ValueError('missing earthquake ID/source page')
            mag=d.get('mag')
            if mag is not None and not isinstance(mag,(int,float)):raise ValueError('invalid magnitude')
            out.append({'native_id':native,'subject':bounded_text(d.get('title') or d.get('place') or 'Significant earthquake'),
                        'url':url,'occurred_at':unix_ms(d.get('time')),
                        'source_published_at':None,'source_updated_at':unix_ms(d.get('updated')),
                        'source_timestamp_raw':None,'category':s['category'],'source_category':'earthquake',
                        'kind':'reported_occurrence','fields':{'magnitude':mag,'location':bounded_text(d.get('place'),150),'status':bounded_text(d.get('status'),60)}})
        return out
    raise ValueError('unsupported source')

def blank():return {'version':VERSION,'paper_only':True,'records':{},'sources':{}}
def ingest(ledger,source,items,received_at,source_hash):
    if ledger.get('version')!=VERSION or ledger.get('paper_only') is not True:raise ValueError('incorrect ledger version')
    recv=to_dt(received_at)
    if recv is None:raise ValueError('missing receipt timestamp')
    # reject duplicate IDs with different details in a single snapshot. Error doesn't remove past data.
    dedup={}; conflicts={}
    for row in items:
        key=digest([source,row['native_id']])
        if key in conflicts:
            conflicts[key].add(digest(row));continue
        if key in dedup and dedup[key]!=row:
            conflicts[key]={digest(dedup.pop(key)),digest(row)};continue
        dedup[key]=row
    for key,hashes in conflicts.items():
        q=ledger.setdefault('quarantine',{}).setdefault(key,{'source':source,'first_seen_at':received_at,'observations':[]})
        vals=sorted(hashes)
        if not q['observations'] or q['observations'][-1]['content_hashes']!=vals:
            q['observations'].append({'received_at':received_at,'content_hashes':vals})
        q['last_seen_at']=received_at
        q['reason']='conflicting records with same native ID in one source snapshot'
    nnew=nrevised=0
    source_state=ledger['sources'].setdefault(source,{})
    baseline=source_state.get('last_success_at') is None
    for key,row in dedup.items():
        versions=ledger['records'].get(key)
        h=digest(row)
        if versions is None:
            versions={'id':key,'source':source,'native_id':row['native_id'],'first_seen_at':received_at,
                      'initial_baseline':baseline,'versions':[]}
            ledger['records'][key]=versions;nnew+=1
        elif to_dt(versions['first_seen_at'])>recv:raise ValueError('receipt clock moved backwards')
        last=versions['versions'][-1] if versions['versions'] else None
        if last is None or last['content_hash']!=h:
            pub=to_dt(row['source_published_at'])
            # A later official update or claimed publication cannot be treated as earlier information.
            blocked=any(t and t>recv for t in (pub,to_dt(row['source_updated_at']),to_dt(row['occurred_at'])))
            note='future timestamp discrepancy; inspect' if blocked else ('historical baseline only' if versions['initial_baseline'] else 'unscored metadata observation')
            v={**row,'content_hash':h,'received_at':received_at,
               'earliest_usable_observation_at':None if blocked else received_at,
               'evidence_status':note,'trade_signal':False}
            versions['versions'].append(v)
            if last:nrevised+=1
        versions['last_seen_at']=received_at
    source_state.update(last_success_at=received_at,last_check_at=received_at,last_count=len(dedup),
                        last_response_sha256=source_hash,last_new=nnew,last_revised=nrevised,last_conflicts=len(conflicts),status='partial_conflict' if conflicts else 'ok')
    source_state.pop('error',None)
    return nnew,nrevised
def failure(ledger,source,received_at,error):
    st=ledger['sources'].setdefault(source,{})
    st.update(last_check_at=received_at,status='error',error=bounded_text(error,250))
def get(source):
    url=SOURCES[source]['url']
    req=urllib.request.Request(url,headers={'User-Agent':'OMEGA-Research-Observatory/1.0 (read-only public metadata)'})
    with urllib.request.urlopen(req,timeout=18) as f:
        if urllib.parse.urlsplit(f.geturl()).hostname!=urllib.parse.urlsplit(url).hostname:raise ValueError('unexpected redirect host')
        raw=f.read(LIMIT+1)
        if len(raw)>LIMIT:raise ValueError('response exceeds bounded size')
        receipt=now()
    return raw,receipt
def save(path,ledger):
    path=pathlib.Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=tempfile.NamedTemporaryFile(dir=path.parent,delete=False,mode='w',encoding='utf-8')
    try:
        with tmp:json.dump(ledger,tmp,allow_nan=False,sort_keys=True,indent=2);tmp.write('\n')
        os.replace(tmp.name,path)
    finally:
        if os.path.exists(tmp.name):os.unlink(tmp.name)
def run(path):
    path=pathlib.Path(path);ledger=json.loads(path.read_text()) if path.exists() else blank()
    for s in SOURCES:
        try:
            raw,recv=get(s)
            rows=parse(s,raw)
            # atomic per-source logic even if an adversarial/invalid row throws mid-ingest
            candidate=json.loads(json.dumps(ledger))
            ingest(candidate,s,rows,recv,hashlib.sha256(raw).hexdigest())
            ledger=candidate
        except Exception as e:failure(ledger,s,now(),f'{type(e).__name__}: {e}')
    ledger['last_run_at']=now()
    save(path,ledger)
    return {'paper_only':True,'total_unique':len(ledger['records']),'versions':sum(len(x['versions']) for x in ledger['records'].values()),
            'sources':ledger['sources'],'quarantine_count':len(ledger.get('quarantine',{})),'trade_signals':0}
def self_test():
    r=b'<rss><channel><item><title>Example policy notice</title><guid>fixture-1</guid><link>https://www.federalreserve.gov/example.htm</link><pubDate>Thu, 24 Dec 2026 12:00:00 GMT</pubDate></item></channel></rss>'
    recv='2026-12-25T21:00:00+00:00'
    rows=parse('fed_press',r);l=blank()
    assert ingest(l,'fed_press',rows,recv,'abc')==(1,0)
    rec=next(iter(l['records'].values()));v=rec['versions'][0]
    assert v['source_published_at']=='2026-12-24T12:00:00+00:00' and v['earliest_usable_observation_at']==recv and rec['initial_baseline'] and not v['trade_signal']
    assert ingest(l,'fed_press',rows,'2026-12-25T22:00:00+00:00','abc')==(0,0) and len(rec['versions'])==1
    new=parse('fed_press',r.replace(b'Example policy notice',b'Revised policy notice'))
    assert ingest(l,'fed_press',new,'2026-12-25T23:00:00+00:00','def')==(0,1) and len(rec['versions'])==2
    failure(l,'fed_press','2026-12-25T23:30:00+00:00','timeout')
    assert len(rec['versions'])==2 and l['sources']['fed_press']['status']=='error' and 'last_success_at' in l['sources']['fed_press']
    future=[dict(rows[0],native_id='future',source_published_at='2026-12-27T00:00:00+00:00')]
    ingest(l,'fed_press',future,'2026-12-26T00:00:00+00:00','ghi')
    assert any(x['versions'][0]['earliest_usable_observation_at'] is None for x in l['records'].values())
    usgs=json.dumps({'type':'FeatureCollection','features':[{'id':'test','properties':{'title':'Synthetic quake','url':'https://earthquake.usgs.gov/example','time':1798142400000,'updated':1798142700000,'mag':6,'place':'example'}}]}).encode()
    q=parse('usgs_significant',usgs)[0]
    assert q['occurred_at']!=q['source_updated_at'] and q['source_published_at'] is None
    # same source key different content in one feed is quarantined; other rows remain.
    before=len(l['records'])
    ingest(l,'fed_press',[rows[0],dict(rows[0],subject='conflict'),dict(rows[0],native_id='independent')],'2026-12-26T01:00:00+00:00','x')
    assert len(l['records'])==before+1 and len(l['quarantine'])==1 and l['sources']['fed_press']['status']=='partial_conflict'
    try:parse('fed_press',b'<!DOCTYPE x><rss/>');raise AssertionError('DTD accepted')
    except ValueError:pass
    print('9 synthetic intake/causality/revision safeguards passed')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');p.add_argument('--ledger');a=p.parse_args()
    if a.self_test:self_test()
    if a.ledger:print(json.dumps(run(a.ledger),indent=2))
