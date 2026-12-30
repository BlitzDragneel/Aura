import io,zipfile,subprocess,datetime as dt,pandas as pd,sys
from concurrent.futures import ThreadPoolExecutor
def get(u):
    r=subprocess.run(['curl','-sf','-m','90','--retry','3',u],capture_output=True); return r.stdout if r.returncode==0 else None
def load(base,s,start):
    us=[];y,m=start
    while (y,m)<=(2026,11): us.append(f'{base}/monthly/klines/{s}/5m/{s}-5m-{y}-{m:02d}.zip'); y,m=(y+(m==12),m%12+1)
    us+=[f'{base}/daily/klines/{s}/5m/{s}-5m-2026-12-{d:02d}.zip' for d in range(1,31)]
    out=[];miss=[]
    with ThreadPoolExecutor(6) as ex:
        for u,b in zip(us,ex.map(lambda u:get('https://data.binance.vision/data/'+u),us)):
            if not b: miss.append(u.split('/')[-1]); continue
            z=zipfile.ZipFile(io.BytesIO(b)); d=pd.read_csv(z.open(z.namelist()[0]),header=None,dtype=str); d=d[d[0].str.isdigit()].iloc[:,:6].astype(float); out.append(d)
    d=pd.concat(out); d.columns=list('tohlcv'); d['t']=d.t.where(d.t<1e14,d.t//1000).astype('int64'); d=d.drop_duplicates('t').sort_values('t'); d.to_csv(f'data/{s}.csv',index=False)
    g=(d.t.diff()>300000).sum(); print(s,len(d),pd.to_datetime(d.t.iloc[0],unit='ms'),pd.to_datetime(d.t.iloc[-1],unit='ms'),'gaps',g,'zero-volume share by year',(d.v==0).groupby(pd.to_datetime(d.t,unit='ms').dt.year).mean().round(3).to_dict(),'missing',miss)
load('spot','PAXGUSDT',(2020,8)); load('futures/um','XAUUSDT',(2025,12))
