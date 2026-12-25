"""Fixed paper diagnostic #8078550312. Volume is not actual depth or a spread.
Archived BTCUSDT spot 5m bars; no real order or executable quote claim.
"""
import collections, csv, datetime as dt, hashlib, io, json, math, pathlib, statistics as st, zipfile
UTC=dt.timezone.utc
def load(folder):
    x={};meta={}
    for month in [f'{y}-{m:02}' for y in (2024,2025,2026) for m in range(1,13) if (y,m)<=(2026,11)]:
        p=folder/(month+'.zip');raw=p.read_bytes();k=0
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert len(z.namelist())==1
            for a in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
                assert len(a)==12
                t=int(a[0]);scale=1_000_000 if t>10**14 else 1000
                assert t%(300*scale)==0 and int(a[6])==t+300*scale-1
                t//=scale;assert t not in x
                op,cl,vol=float(a[1]),float(a[4]),float(a[7]); n=int(a[8])
                assert op>0 and cl>0 and vol>=0 and n>=0
                x[t]=(op,cl,vol,n);k+=1
        meta[month]={'rows':k,'sha256':hashlib.sha256(raw).hexdigest()}
    return x,meta
def choices(x):
    history=collections.defaultdict(list);rows=[];stats=collections.Counter();last_exit=-1
    for t in range(min(x)//3600*3600,max(x)//3600*3600+3600,3600):
        hour=[x.get(t+300*i) for i in range(12)]
        if any(v is None or v[3]<=0 for v in hour):stats['missing_hour']+=1;continue
        d=dt.datetime.fromtimestamp(t,UTC);key=(d.weekday(),d.hour)
        prev=history[key][-8:];volume=sum(v[2] for v in hour);ret=hour[-1][1]/hour[0][0]-1
        history[key].append(volume)
        if len(prev)<8:stats['warmup']+=1;continue
        if ret>-.01:continue
        start=t+3600+300;end=start+4*3600
        if start<last_exit:stats['nonoverlap_skipped']+=1;continue
        # reserve the same horizon even with missing execution prices
        last_exit=end
        if start not in x or end not in x or x[start][3]<=0 or x[end][3]<=0:
            stats['unscorable']+=1;continue
        select=sum(v<=volume for v in prev)<=2
        rows.append((d,select,ret,x[end][0]/x[start][0]-1))
    return rows,dict(stats)
def week(d):
    return str(d.date()-dt.timedelta(days=d.weekday()))
def cluster_t(v):
    if not v:return None
    m=st.mean(x for _,x in v);bins=collections.defaultdict(float)
    for d,x in v:bins[week(d)]+=x-m
    den=math.sqrt(sum(x*x for x in bins.values()))
    return m*len(v)/den if den and len(bins)>1 else None
def report(rows):
    a=[(d,r) for d,s,q,r in rows if s];b=[(d,r) for d,s,q,r in rows if not s]
    if not a:return dict(eligible=len(rows),selected=0)
    ma=st.mean(r for _,r in a); mb=st.mean(r for _,r in b) if b else None
    bins=collections.defaultdict(float)
    if b:
        for d,r in a:bins[week(d)]+=(r-ma)/len(a)
        for d,r in b:bins[week(d)]-=(r-mb)/len(b)
    den=math.sqrt(sum(r*r for r in bins.values()))
    return dict(eligible=len(rows),selected=len(a),gross_all=st.mean(r for _,_,_,r in rows),selected_gross=ma,unselected_gross=mb,selected_net20bp=ma-.002,selected_net40bp=ma-.004,win20bp=sum(r>.002 for _,r in a),worst20bp=min(r-.002 for _,r in a),net_per_eligible=st.mean(r-.002 if s else 0 for _,s,_,r in rows),t_net20bp=cluster_t([(d,r-.002) for d,r in a]),t_increment= (ma-mb)/den if den and len(bins)>1 else None)
def test():
    d=dt.datetime(2024,1,1,tzinfo=UTC)
    a=report([(d,True,-.01,.01),(d+dt.timedelta(days=7),True,-.01,.02),(d+dt.timedelta(days=14),False,-.01,-.01)])
    assert a['selected']==2 and abs(a['selected_net20bp']-.013)<1e-12
    assert abs(a['net_per_eligible']-.026/3)<1e-12
    assert a['win20bp']==2
    assert report([])=={'eligible':0,'selected':0}
    assert cluster_t([(d,.1)]) is None
    print('5 fixture checks passed')
def main():
    import sys
    if '--self-test' in sys.argv:return test()
    folder=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('archive')
    x,meta=load(folder);rows,stats=choices(x)
    out={'archives':len(meta),'bars':len(x),'archive_manifest':meta,'qc':stats,'total':report(rows),
       'annual':{str(y):report([r for r in rows if r[0].year==y]) for y in (2024,2025,2026)},
       'halves':{'2024':report([r for r in rows if r[0].year==2024]),'2025-26':report([r for r in rows if r[0].year>=2025])},
       'magnitude':{name:report([r for r in rows if lo<r[2]<=hi]) for name,lo,hi in [('1-1.5%',-.015,-.01),('1.5-2.5%',-.025,-.015),('>=2.5%',-100,-.025)]}}
    pathlib.Path('low_turnover_reversal_result.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='archive_manifest'},indent=2))
if __name__=='__main__':main()
