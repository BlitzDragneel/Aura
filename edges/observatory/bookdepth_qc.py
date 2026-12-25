"""Binance UM percentage-bucket depth availability/QC, never an executable L2 book."""
import csv, io, zipfile, urllib.request, hashlib, json, collections, datetime, decimal, itertools
BASE='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/futures/um/daily/bookDepth/'
D=decimal.Decimal
BANDS=tuple(map(D,('-5','-4','-3','-2','-1','-.2','.2','1','2','3','4','5')))
def inspect(raw,day):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist()
        if len(names)!=1:raise ValueError('unexpected archive members')
        rows=list(csv.DictReader(io.TextIOWrapper(z.open(names[0]))))
    times=collections.defaultdict(dict);duplicates=0
    for r in rows:
        t=datetime.datetime.fromisoformat(r['timestamp'])
        if t.date().isoformat()!=day:raise ValueError('out-of-day timestamp')
        p=D(r['percentage']);x=(D(r['depth']),D(r['notional']))
        if p not in BANDS or any(not v.is_finite() or v<0 for v in x):raise ValueError('bad band or quantity')
        if p in times[t]:duplicates+=1
        times[t][p]=x
    ts=sorted(times)
    out={'sha256':hashlib.sha256(raw).hexdigest(),'rows':len(rows),'snapshots':len(ts),'duplicates':duplicates,'incomplete_snapshots':sum(set(times[t])!=set(BANDS) for t in ts),'interval_seconds_counts':dict(collections.Counter(str((b-a).total_seconds()) for a,b in zip(ts,ts[1:]))),'bands':{}}
    for p in BANDS:
        vals=[times[t].get(p) for t in ts]
        unique=set(v for v in vals if v is not None)
        runs=[len(list(g)) for k,g in itertools.groupby(vals) if k is not None]
        longest=max(runs,default=0)
        out['bands'][str(p)]={'unique_depth':len({v[0] for v in unique}),'unique_notional':len({v[1] for v in unique}),'unique_pairs':len(unique),'max_consecutive_identical_snapshots':longest,'flag_repeated_20min':longest>=41}
    return out
def fixture():
    s='timestamp,percentage,depth,notional\n'
    t=datetime.datetime(2026,9,6)
    for i in range(41):
        stamp=t+datetime.timedelta(seconds=30*i)
        for p in BANDS:
            v=1 if p==D('.2') else i+1
            s+=f'{stamp},{p},{v},{v*2}\n'
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w') as z:z.writestr('x.csv',s)
    r=inspect(b.getvalue(),'2026-09-06')
    assert r['snapshots']==41 and r['incomplete_snapshots']==0 and r['duplicates']==0
    assert r['bands']['0.2']['flag_repeated_20min'] and r['bands']['0.2']['unique_pairs']==1
    assert not r['bands']['-0.2']['flag_repeated_20min'] and r['bands']['-0.2']['unique_pairs']==41
if __name__=='__main__':
    fixture()
    out={'source':BASE,'paper_only':True,'scope':'fixed pre/post reported issue dates and recent completed day; diagnostic only','files':{}}
    for sym in ('BTCUSDT','ETHUSDT'):
        for day in ('2026-09-02','2026-09-06','2026-12-23'):
            u=f'{BASE}{sym}/{sym}-bookDepth-{day}.zip'
            try:
                with urllib.request.urlopen(u,timeout=30) as r:raw=r.read()
                out['files'][sym+'/'+day]=inspect(raw,day)
            except Exception as e:out['files'][sym+'/'+day]={'error':str(e)}
    print(json.dumps(out,indent=2))
