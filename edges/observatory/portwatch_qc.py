"""Read-only IMF PortWatch transit-count observer. No trade signals.
A source date is not a publication timestamp; first_seen is local UTC.
Historical rows are current-vintage data, never historical as-of proof.
"""
import argparse, collections, datetime as dt, hashlib, json, pathlib, urllib.parse, urllib.request
BASE='https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0'
FIELDS='date,portid,portname,n_total,n_tanker,n_container,n_dry_bulk,capacity_tanker'
IDS={f'chokepoint{i}' for i in range(1,29)}
def get(url,params):
    with urllib.request.urlopen(url+'?'+urllib.parse.urlencode(params),timeout=35) as r:
        raw=r.read(4_000_001)
    if len(raw)>4_000_000: raise ValueError('response too large')
    obj=json.loads(raw)
    if obj.get('error') or obj.get('exceededTransferLimit'): raise ValueError('source error/truncation')
    return obj,hashlib.sha256(raw).hexdigest()
def query(where):
    j,sha=get(BASE+'/query',dict(f='json',where=where,outFields=FIELDS,returnGeometry='false',orderByFields='date ASC,portid ASC',resultRecordCount=3000))
    return [f['attributes'] for f in j['features']],sha
def validate(rows,today):
    keys=set();days=collections.defaultdict(set)
    for x in rows:
        if set(x)!=set(FIELDS.split(',')): raise ValueError('schema mismatch')
        d=dt.date.fromisoformat(x['date']); p=x['portid']; k=(d,p)
        if d>=today or p not in IDS or k in keys or not x['portname']: raise ValueError('invalid date/id/duplicate')
        if any(type(x[v]) is not int or x[v]<0 for v in FIELDS.split(',')[3:]): raise ValueError('invalid value')
        if any(x[v]>x['n_total'] for v in ('n_tanker','n_container','n_dry_bulk')): raise ValueError('component greater than total')
        keys.add(k); days[d].add(p)
    if not days: raise ValueError('empty')
    dates=sorted(days)
    gaps=[d.isoformat() for d in (dates[0]+dt.timedelta(days=i) for i in range((dates[-1]-dates[0]).days+1)) if days.get(d)!=IDS]
    if gaps: raise ValueError('incomplete dates '+str(gaps))
    return dates
def ingest(ledger, rows, observed, sha):
    dates=validate(rows,observed.date())
    records=ledger.setdefault('records',{})
    added=0; revisions=0
    for x in rows:
        k=x['date']+'|'+x['portid']; versions=records.setdefault(k,[])
        if not versions or versions[-1]['values']!=x:
            revisions+=bool(versions);added+=not versions
            versions.append({'values':x,'first_seen_utc':observed.isoformat(),'source_published_at':None,'response_sha256':sha})
    return {'rows':len(rows),'days':len(dates),'latest_source_day':str(dates[-1]),'latest_day_age_calendar_days':(observed.date()-dates[-1]).days,'new_keys':added,'revisions':revisions}
def fixtures():
    today=dt.date(2026,12,25); now=dt.datetime(2026,12,25,tzinfo=dt.timezone.utc)
    rows=[dict(date='2026-12-20',portid=p,portname=p,n_total=2,n_tanker=1,n_container=0,n_dry_bulk=0,capacity_tanker=10) for p in sorted(IDS)]
    l={}
    assert ingest(l,rows,now,'a')['new_keys']==28
    assert ingest(l,rows,now,'b')['new_keys']==0
    changed=[dict(x) for x in rows]; changed[0]['n_total']=3
    assert ingest(l,changed,now,'c')['revisions']==1
    assert len(l['records']['2026-12-20|chokepoint1'])==2
    for bad in [rows[:-1], rows+rows[:1], [dict(rows[0],n_tanker=-1)]+rows[1:], [dict(rows[0],date='2026-12-25')]+rows[1:], []]:
        try: validate(bad,today)
        except ValueError: pass
        else: raise AssertionError('bad row accepted')
    print('9 fixture checks passed')
def main():
    p=argparse.ArgumentParser();p.add_argument('--ledger',default='portwatch_observations.json');p.add_argument('--self-test',action='store_true'); a=p.parse_args()
    if a.self_test: return fixtures()
    path=pathlib.Path(a.ledger); ledger=json.loads(path.read_text()) if path.exists() else {'schema':'portwatch-context-v1','records':{}}
    now=dt.datetime.now(dt.timezone.utc); since=now.date()-dt.timedelta(days=35)
    rows,sha=query(f"date >= DATE '{since.isoformat()}'")
    seen=dt.datetime.now(dt.timezone.utc); result=ingest(ledger,rows,seen,sha)
    ledger['last_check']={'observed_utc':seen.isoformat(),'source':BASE,'response_sha256':sha,**result}
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(ledger,indent=2)+'\n');tmp.replace(path)
    print(json.dumps(ledger['last_check']))
if __name__=='__main__':main()
