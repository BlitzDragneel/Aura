"""Exact first completed five-minute candle evidence. Not a ranker or scorer.
Input is a reviewed request manifest, NOT a list of eligible assets. No price fields
used or stored. HTTP 404 is unknown, not inactive. No trading endpoint.
"""
import argparse, concurrent.futures as cf, csv, datetime as dt, hashlib, io, json
import re, urllib.request, urllib.error, urllib.parse, zipfile
from pathlib import Path
UTC=dt.timezone.utc
BASE='https://data.binance.vision/data/spot/daily/klines/'
def digest(blob):return hashlib.sha256(blob).hexdigest()
def expected_us(d):return int(dt.datetime.combine(d,dt.time(),tzinfo=UTC).timestamp())*1000000
def stamp_us(raw):
    # Spot archive changed from ms to us in 2025; evidence is actual magnitude.
    i=int(raw)
    if 10**12<=i<10**14:return i*1000
    if 10**15<=i<10**17:return i
    raise ValueError('unrecognized epoch units')
def validate_request(x):
    if not isinstance(x,dict) or set(x)!={'symbol','month'}:raise ValueError('invalid request fields')
    s,m=x['symbol'],x['month']
    if not isinstance(s,str) or not (s.endswith('USDT') and 1<=len(s[:-4])<=40 and all(c.isalnum() and (not c.isascii() or c.isupper() or c.isdigit()) for c in s[:-4])):raise ValueError('invalid symbol')
    if not isinstance(m,str) or not re.fullmatch(r'\d{4}-\d{2}',m) or not '2018-01'<=m<='2026-11':raise ValueError('invalid scoped month')
    d=dt.date.fromisoformat(m+'-01')
    return s,m,d
def parse(blob, symbol, day):
    start=expected_us(day);end=start+86400000000
    observed={}; unit=None
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        if len(z.namelist())!=1:raise ValueError('expected exactly one member')
        expected=f'{symbol}-5m-{day.isoformat()}.csv'
        if z.namelist()[0]!=expected:raise ValueError('unexpected ZIP member')
        for r in csv.reader(io.TextIOWrapper(z.open(expected))):
            if not r:continue
            if r[0] in ('open_time','opentime'):continue
            if len(r)!=12:raise ValueError('bad schema')
            t=stamp_us(r[0]);u='us' if int(r[0])>=10**15 else 'ms'
            if unit is not None and u!=unit:raise ValueError('mixed timestamp units')
            unit=u
            if not start<=t<end or (t-start)%300000000:raise ValueError('date or grid mismatch')
            if t in observed:raise ValueError('duplicate candle')
            n=int(r[8]);v=__import__('decimal').Decimal(r[7])
            if n<0 or not v.is_finite() or v<0 or (n>0)!=(v>0):raise ValueError('trade-count/turnover mismatch')
            close=stamp_us(r[6]);expected_close=t+300000000-(1 if u=='us' else 1000)
            if close!=expected_close:raise ValueError('candle close boundary mismatch')
            observed[t]=n
    # A missing first candle is unknown even when later candles exist. A
    # confirmed zero-trade first candle is known inactive. Do not invent zeros.
    n=observed.get(start)
    return {'state':'unknown_missing_first_candle' if n is None else 'active' if n>0 else 'inactive_zero_trade','first_trade_count':n,'day_candles':len(observed),'timestamp_units':unit,'known_after_utc':day.isoformat()+'T00:05:00Z','first_permitted_look_utc':day.isoformat()+'T00:15:00Z'}
def fetch(x):
    s,m,d=validate_request(x)
    url=BASE+urllib.parse.quote(f'{s}/5m/{s}-5m-{d.isoformat()}.zip',safe='/')
    record={'symbol':s,'month':m,'archive_url':url,'receipt_utc':None}
    try:
        with urllib.request.urlopen(url,timeout=20) as f:blob=f.read(8_000_001)
        if len(blob)>8_000_000:raise ValueError('bounded file size exceeded')
        with urllib.request.urlopen(url+'.CHECKSUM',timeout=20) as f:expected=f.read(1024).decode().split()[0]
        if not re.fullmatch(r'[0-9a-fA-F]{64}',expected) or digest(blob)!=expected.lower():raise ValueError('checksum mismatch')
        record.update(parse(blob,s,d),archive_sha256=digest(blob))
    except urllib.error.HTTPError as e:record.update(state='unknown_http',http_status=e.code)
    except Exception as e:record.update(state='unknown_error',error=str(e)[:200])
    record['receipt_utc']=dt.datetime.now(UTC).isoformat()
    return record
def load_requests(path):
    blob=path.read_bytes();obj=json.loads(blob)
    if obj.get('state')!='reviewed_metadata_request_only':raise ValueError('manifest state not reviewed')
    req=obj['requests']; keys=[validate_request(x)[:2] for x in req]
    if len(keys)!=len(set(keys)):raise ValueError('duplicate requests')
    if keys!=sorted(keys,key=lambda x:(x[1],x[0])):raise ValueError('manifest must be sorted month/symbol')
    return digest(blob),req
def run(manifest,cache,max_files):
    if not 1<=max_files<=500:raise ValueError('bounded 1..500')
    sha,req=load_requests(manifest)
    cache.mkdir(exist_ok=True)
    def cached(x):return cache/(x['symbol']+'-'+x['month']+'.json')
    pending=[x for x in req if not cached(x).exists()][:max_files]
    # Preserve unknowns, so repeated wakes never hammer 404s. An explicit
    # separate review/retry manifest is required for unknowns.
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for rec in pool.map(fetch,pending):
            rec['request_manifest_sha256']=sha
            dest=cached(rec);tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(rec,sort_keys=True)+'\n');tmp.replace(dest)
    print(json.dumps({'manifest_sha256':sha,'requests':len(req),'new':len(pending),'cached':sum(cached(x).exists() for x in req),'note':'metadata only; not eligibility, no score'}))
def fixtures():
    day=dt.date(2025,1,1);t=expected_us(day);s='ABCUSDT'
    def raw(rows,name=None):
        f=io.BytesIO()
        with zipfile.ZipFile(f,'w') as z:z.writestr(name or f'{s}-5m-{day}.csv','\n'.join(','.join(map(str,r)) for r in rows))
        return f.getvalue()
    def row(t,n=1,unit='us',v=None):
        u=1 if unit=='us' else 1000
        return [t//u,'0','0','0','0','0',(t+300000000-u)//u,str(n if v is None else v),n,'0','0','0']
    checks=0
    def ck(v):
        nonlocal checks
        assert v;checks+=1
    ck(parse(raw([row(t)]),s,day)['state']=='active')
    ck(parse(raw([row(t,0)]),s,day)['state']=='inactive_zero_trade')
    ck(parse(raw([row(t+300000000)]),s,day)['state']=='unknown_missing_first_candle')
    ck(parse(raw([]),s,day)['state']=='unknown_missing_first_candle')
    ck(parse(raw([row(t,1,'ms')]),s,day)['timestamp_units']=='ms')
    ck(parse(raw([row(t)]),s,day)['first_permitted_look_utc']=='2025-01-01T00:15:00Z')
    ck(validate_request({'symbol':'币安人生USDT','month':'2025-10'})[0]=='币安人生USDT')
    for rows in [[row(t),row(t)],[row(t-300000000)],[row(t+1)],[row(t,1,v=0)],[row(t,0,v=1)],[row(t),row(t+300000000,1,'ms')],[row(t)[:6]+[t+300000000]+row(t)[7:]]]:
        try:parse(raw(rows),s,day)
        except ValueError:checks+=1
        else:raise AssertionError(rows)
    try:parse(raw([row(t)],'wrong.csv'),s,day)
    except ValueError:checks+=1
    else:raise AssertionError('incorrect member accepted')
    for x in [{'symbol':'../BADUSDT','month':'2025-01'},{'symbol':'ABCUSDT','month':'2026-12'},{'symbol':'ABCUSDT','month':'2025-00'}]:
        try:validate_request(x)
        except ValueError:checks+=1
        else:raise AssertionError(x)
    print('PASS',checks,'synthetic assertions; no network or price read')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');p.add_argument('--manifest',type=Path);p.add_argument('--cache',type=Path,default=Path('monthly_boundary_cache'));p.add_argument('--max-files',type=int,default=500);a=p.parse_args()
    if a.self_test:fixtures()
    elif a.manifest:run(a.manifest,a.cache,a.max_files)
    else:p.error('explicit reviewed request manifest required')
