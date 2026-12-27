"""Results dates (8-K item 2.02) from SEC filings, free, slow on purpose. Usage: python edges/lead/e233_sec_dates.py <out dir/>"""
import urllib.request,json,time,sys
D=sys.argv[1]
C=dict(AAPL=[320193],MSFT=[789019],GOOGL=[1652044,1288776],AMZN=[1018724],JPM=[19617],GS=[886982],BAC=[70858],C=[831001])
def get(u): time.sleep(.6); return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=60).read())
out={}
for k,cs in C.items():
    R=[]
    for c in cs:
        j=get(f'https://data.sec.gov/submissions/CIK{c:010d}.json')
        parts=[j['filings']['recent']]
        files=[f for f in j['filings']['files'] if f['filingTo']>='2004-08-01']
        for f in files: parts.append(get('https://data.sec.gov/submissions/'+f['name']))
        print(k,c,j['name'],'older files',len(files))
        for p in parts: R+=[(e or f,f,a) for form,i,e,f,a in zip(p['form'],p['items'],p['reportDate'],p['filingDate'],p['acceptanceDateTime']) if form=='8-K' and '2.02' in i]
    out[k]=sorted(set(map(tuple,R))); print(k,len(out[k]),out[k][0] if R else None,out[k][-1] if R else None)
json.dump(out,open(D+'dates.json','w'))
