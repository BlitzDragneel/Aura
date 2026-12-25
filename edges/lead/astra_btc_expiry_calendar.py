"""Paper-only last-Friday expiry date proxy, preregistered issue #3 8076284945.
Not replication of Weiss et al. 2026: actual ATM options OI and dealer gamma
are unavailable. Binance BTCUSDT spot exact archived 5m; no real orders.
"""
import calendar, concurrent.futures, csv, datetime as dt, hashlib, io, json, math, pathlib, statistics, time, urllib.request, urllib.error, zipfile
P=pathlib.Path(__file__).resolve().parent
UTC=dt.timezone.utc; FIVE=300_000
BASE='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/spot/monthly/klines/BTCUSDT/5m/'
MONTHS=[f'{y}-{m:02}' for y in (2024,2025,2026) for m in range(1,13) if (y,m)<=(2026,11)]
COSTS=(.002,.004)
def ms(t):return int(t.timestamp()*1000)
def ts(x):
    x=int(x);return x//1000 if x>10**14 else x
def days(m):
    y,mo=map(int,m.split('-'));return [dt.date(y,mo,d) for d in range(1,calendar.monthrange(y,mo)[1]+1) if dt.date(y,mo,d).weekday()==4]
def window(d):
    a=ms(dt.datetime(d.year,d.month,d.day,7,tzinfo=UTC));return list(range(a,a+3*3600_000+1,FIVE))
def load_zip(m):
    path=P/'archive'/f'{m}.zip';url=BASE+f'BTCUSDT-5m-{m}.zip'
    if path.exists():return path.read_bytes(),url
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30) as r:
                data=r.read();length=r.headers.get('Content-Length');etag=(r.headers.get('ETag') or '').strip('"')
            if length and len(data)!=int(length):raise ValueError('Content-Length mismatch')
            if len(etag)==32 and hashlib.md5(data).hexdigest()!=etag:raise ValueError('ETag MD5 mismatch')
            path.write_bytes(data);return data,url
        except urllib.error.HTTPError as e:
            if e.code in (400,403,404,418,429,451):raise
            if i==2:raise
        except (urllib.error.URLError,TimeoutError,ValueError):
            if i==2:raise
        time.sleep(1+2*i)
def scan(m):
    expected={t for d in days(m) for t in window(d)}
    try:
        data,url=load_zip(m);r={}
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            names=z.namelist()
            if len(names)!=1:raise ValueError('unexpected archive files')
            if z.testzip() is not None:raise ValueError('archive CRC error')
            for k in csv.reader(io.TextIOWrapper(z.open(names[0]),encoding='utf-8')):
                try:t=ts(k[0])
                except ValueError:
                    if k[0] in ('open_time','open time'):continue
                    raise
                if t not in expected:continue
                if t in r:raise ValueError('duplicate expected bar')
                o,h,l,c=map(float,k[1:5])
                if not all(math.isfinite(x) and x>0 for x in (o,h,l,c)) or not l<=min(o,c)<=max(o,c)<=h or not t<=ts(k[6])<=t+FIVE-1 or int(k[8])<=0:raise ValueError('invalid price/trade count or bar close')
                r[t]=(o,h,l,c)
        out=[]
        for d in days(m):
            w=window(d);key=d.isoformat();last_friday=d==days(m)[-1]
            if any(t not in r for t in w):
                out.append(dict(date=key,last_friday=last_friday,status='missing_window'));continue
            pre=r[w[11]][3]/r[w[0]][0]-1
            trade=pre<0
            gross=(r[w[-1]][0]/r[w[13]][0]-1) if trade else 0.
            out.append(dict(date=key,last_friday=last_friday,status='scored',trigger=trade,pre=pre,gross=gross))
        return dict(month=m,sha256=hashlib.sha256(data).hexdigest(),url=url,status='ok',rows=out)
    except Exception as e:return dict(month=m,status='error',reason=f'{type(e).__name__}: {e}',rows=[dict(date=d.isoformat(),last_friday=d==days(m)[-1],status='missing_archive') for d in days(m)])
def tstat(a):
    return statistics.mean(a)/(statistics.stdev(a)/math.sqrt(len(a))) if len(a)>1 and statistics.stdev(a)>0 else None
def net(r,cost):return r['gross']-cost*bool(r['trigger'])
def group(rows,cost):
    if not rows:return {'n':0}
    a=[net(r,cost) for r in rows];tr=[x for r,x in zip(rows,a) if r['trigger']]
    return dict(n=len(rows),triggers=len(tr),mean_all_days_bp=10000*statistics.mean(a),mean_trade_bp=10000*statistics.mean(tr) if tr else None,win_trade_pct=100*sum(x>0 for x in tr)/len(tr) if tr else None,worst_trade_bp=10000*min(tr) if tr else None,t_all_days=tstat(a))
def summary(monthly):
    allrows=[r for m in monthly for r in m['rows']];good=[r for r in allrows if r['status']=='scored']
    complete=[m for m in monthly if m['status']=='ok' and all(r['status']=='scored' for r in m['rows'])]
    out=dict(months_expected=len(MONTHS),months_complete=len(complete),fridays_expected=len(allrows),fridays_scored=len(good),errors=[{'month':m['month'],'reason':m.get('reason','missing bar')} for m in monthly if m not in complete])
    for cost in COSTS:
        a={}
        for label,mm in [('all',complete),*[(str(y),[m for m in complete if m['month'].startswith(str(y))]) for y in (2024,2025,2026)]]:
            rr=[r for m in mm for r in m['rows']]
            diff=[net(m['rows'][-1],cost)-statistics.mean(net(r,cost) for r in m['rows'][:-1]) for m in mm]
            a[label]=dict(expiry=group([r for r in rr if r['last_friday']],cost),other=group([r for r in rr if not r['last_friday']],cost),paired_months=len(diff),paired_diff_bp=10000*statistics.mean(diff) if diff else None,paired_month_t=tstat(diff))
        out[f'cost_{int(cost*10000)}bp']=a
    return out
def self_test():
    d=dt.date(2024,3,29);assert days('2024-03')[-1]==d
    w=window(d);assert len(w)==37 and dt.datetime.fromtimestamp(w[13]/1000,UTC).strftime('%H:%M')=='08:05'
    assert dt.datetime.fromtimestamp(w[11]/1000,UTC).strftime('%H:%M')=='07:55'
    assert net({'gross':0.,'trigger':False},.002)==0.
    print('four synthetic calendar/time/cost checks passed')
if __name__=='__main__':
    self_test();(P/'archive').mkdir(exist_ok=True);allm=[];t0=time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for i,m in enumerate(ex.map(scan,MONTHS),1):
            allm.append(m)
            if i%5==0 or i==len(MONTHS):print('checked',i,'of',len(MONTHS),'elapsed',round(time.monotonic()-t0,1),flush=True)
    out=summary(allm)
    (P/'expiry_calendar_result.json').write_text(json.dumps(dict(summary=out,months=allm),indent=2,allow_nan=False)+'\n')
    print(json.dumps(out,indent=2))
