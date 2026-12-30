import re,json,pandas as pd
s=open('morning.py').read(); s=s[:s.index('M={')]
s=s.replace("k==pd.Timestamp('2025-04-18')","k in GF").replace("out['original'].append(tr(810))","out['original'].append(tr(810)); D.append(k)")
from dateutil.easter import easter
GF={pd.Timestamp(easter(y))-pd.Timedelta(days=2) for y in range(2020,2027)}; D=[]
exec(s); d=pd.read_csv('data/PAXGUSDT_old_1m.csv'); d=d[d.t<pd.Timestamp('2024-12-30').value//10**6]
d.to_csv('/tmp/a.csv',index=False); O={'all':run('/tmp/a.csv','2020-09-01')}
c=pd.Timestamp('2023-01-01').value//10**6; d[d.t<c].to_csv('/tmp/b.csv',index=False); d[d.t>=c].to_csv('/tmp/c.csv',index=False)
O['2020-22']=run('/tmp/b.csv','2020-09-01'); O['2023-24']=run('/tmp/c.csv','2023-01-01')
for y in range(2020,2025): O[str(y)]=run('/tmp/b.csv' if y<2023 else '/tmp/c.csv',f'{y}-01-01') if y in(2022,2024) else None
for k,v in O.items():
    if v: print(k,json.dumps(v))
json.dump({k:v for k,v in O.items() if v},open('E260_result.json','w'),indent=1)
