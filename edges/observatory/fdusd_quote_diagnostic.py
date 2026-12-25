"""April 2025 FDUSD quote-unit diagnostic. Frozen in issue 3 #8078471694.
Archived closes, not executable prices. No predicted return/strategy.
"""
import urllib.request, pathlib, zipfile, io, csv, hashlib, datetime as dt, json, statistics as st, concurrent.futures
SYMS=('BTCFDUSD','ETHFDUSD','FDUSDUSDT','BTCUSDT','ETHUSDT')
BASE='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/spot/monthly/klines/'
T0=int(dt.datetime(2025,4,1,tzinfo=dt.timezone.utc).timestamp()); T1=T0+30*86400
def fetch(s):
    p=pathlib.Path('fdusd_apr2025')/(s+'.zip');p.parent.mkdir(exist_ok=True)
    if not p.exists():
        u=BASE+f'{s}/5m/{s}-5m-2025-04.zip'
        with urllib.request.urlopen(u,timeout=35) as r:
            raw=r.read(20_000_001)
        if len(raw)>20_000_000:raise ValueError('oversize')
        p.write_bytes(raw)
    raw=p.read_bytes(); rows={}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        files=z.namelist();assert len(files)==1
        for a in csv.reader(io.TextIOWrapper(z.open(files[0]))):
            assert len(a)==12
            t=int(a[0]); close=int(a[6]); scale=1_000_000 if t>10**14 else 1000
            assert t % (300*scale)==0 and close==t+300*scale-1
            t//=scale;assert T0<=t<T1 and t not in rows
            c=float(a[4]);assert c>0
            rows[t]=(c,int(a[8]))
    return s,rows,hashlib.sha256(raw).hexdigest()
def calc(data,asset):
    a=data[asset+'FDUSD']; q=data['FDUSDUSDT']; b=data[asset+'USDT']
    eligible=[];missing=0
    for t in range(T0+300,T1,300):
        if any(k not in d or d[k][1]<=0 for d in (a,q,b) for k in (t-300,t)):
            missing+=1;continue
        r=a[t][0]/a[t-300][0]-1
        qr=q[t][0]/q[t-300][0]-1
        corrected=(1+r)*(1+qr)-1
        direct=b[t][0]/b[t-300][0]-1
        eligible.append((t,r,qr,corrected,direct))
    def group(z):
        flags=[x for x in z if abs(x[1])>=.01]
        if not z:return dict(intervals=0,raw_flags=0)
        peak=max(z,key=lambda x:abs(x[1]-x[3]))
        return dict(intervals=len(z),raw_flags=len(flags),
           corrected_ge_1pct=sum(abs(x[3])>=.01 for x in flags),
           direct_ge_1pct=sum(abs(x[4])>=.01 for x in flags),
           neither_ge_1pct=sum(abs(x[3])<.01 and abs(x[4])<.01 for x in flags),
           max_abs_raw_return=max(abs(x[1]) for x in z),
           max_abs_corrected_return=max(abs(x[3]) for x in z),
           max_abs_direct_return=max(abs(x[4]) for x in z),
           mean_abs_naive_discrepancy=st.mean(abs(x[1]-x[4]) for x in z),
           mean_abs_normalized_discrepancy=st.mean(abs(x[3]-x[4]) for x in z),
           biggest_quote_correction={'bar_start_utc':dt.datetime.fromtimestamp(peak[0],dt.timezone.utc).isoformat(),'raw_return':peak[1],'quote_return':peak[2],'corrected':peak[3],'direct':peak[4]})
    return dict(missing=missing,all=group(eligible),quote_stress=group([x for x in eligible if abs(x[2])>=.005]),nonstress=group([x for x in eligible if abs(x[2])<.005]))
def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:r=list(e.map(fetch,SYMS))
    data={s:x for s,x,h in r};out={'archive_meta':{s:{'rows':len(x),'sha256':h} for s,x,h in r},'BTC':calc(data,'BTC'),'ETH':calc(data,'ETH')}
    print(json.dumps(out,indent=2));pathlib.Path('fdusd_quote_diagnostic_result.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
