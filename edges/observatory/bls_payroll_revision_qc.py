"""BLS historical first vs third payroll change diagnostic; no price or trading outcome."""
import argparse, calendar, collections, datetime, hashlib, io, json, math, statistics, urllib.request
import pandas as pd
SOURCE='https://www.bls.gov/web/empsit/cesnaicsrev.htm'
MONTH={x.lower():i for i,x in enumerate(calendar.month_abbr) if i}
MONTH.update({x.lower():i for i,x in enumerate(calendar.month_name) if i})
def month(x):return MONTH.get(str(x).strip().rstrip('.').lower())
def number(x):
    if pd.isna(x):return None
    try:
        v=float(str(x).replace(',','').replace('−','-'))
        return int(v) if math.isfinite(v) and int(v)==v else None
    except ValueError:return None
def parse(raw):
    out={};mismatch=[]
    for t in pd.read_html(io.BytesIO(raw)):
        # Yearly and nested copies have the same headers; deduplicate exact rows.
        if t.shape[1]!=14 or len(t)<10:continue
        if not isinstance(t.columns[2],tuple) or tuple(t.columns[2][:3])!=('Seasonally adjusted','Over-the-month change','1st'):continue
        for r in t.itertuples(index=False,name=None):
            m=month(r[0]);y=number(r[1])
            if m is None or y is None or not 1979<=y<=2026:continue
            k=(y,m);vals=tuple(number(v) for v in r[2:8])
            if k in out:
                if out[k]!=vals:raise ValueError('conflicting duplicate month '+str(k))
                continue
            a,b,c,d,e,f=vals
            for x,z,delta in [(a,b,d),(b,c,e),(a,c,f)]:
                if x is not None and z is not None and delta is not None and z-x!=delta:mismatch.append({'month':f'{k[0]}-{k[1]:02}','displayed_difference_k':z-x,'published_revision_k':delta})
            out[k]=vals
    if not out:raise ValueError('no verified yearly tables')
    return out,mismatch
def summary(rows):
    a=[(k,v[0],v[2]) for k,v in rows if v[0] is not None and v[2] is not None]
    if not a:return {'n':0}
    rev=[c-b for _,b,c in a]
    flips=[(k,b,c) for k,b,c in a if b*c<0]
    return {'n':len(a),'mean_revision_k':statistics.mean(rev),'mean_abs_revision_k':statistics.mean(map(abs,rev)),'strict_sign_flip':len(flips),'zero_boundary_change':sum((b==0)!=(c==0) for _,b,c in a),'abs_revision_ge_100k':sum(abs(r)>=100 for r in rev),'cross_100k_classification':sum((b>=100)!=(c>=100) for _,b,c in a),'largest_abs_revision_k':max(map(abs,rev)),'flip_examples':[(f'{k[0]}-{k[1]:02}',b,c) for k,b,c in flips]}
def report(data):
    full=sorted(data.items());last=max(k for k,v in full if v[2] is not None and v[0] is not None)
    expected={(y,m) for y in range(1979,last[0]+1) for m in range(1,13) if (y,m)<=last}
    present={k for k,v in full if v[0] is not None and v[2] is not None}
    out={'last_complete_month':f'{last[0]}-{last[1]:02}','expected_months':len(expected),'missing_or_incomplete_through_last':[f'{y}-{m:02}' for y,m in sorted(expected-present)],'all':summary(full)}
    for lo,hi in [(1979,2002),(2003,2019),(2020,2021),(2022,2026)]:
        out[f'{lo}-{hi}']=summary([(k,v) for k,v in full if lo<=k[0]<=hi])
    return out
def fixture():
    r=summary([((2020,1),(1,0,-2,None,None,None)),((2020,2),(0,5,3,None,None,None)),((2020,3),(99,101,100,None,None,None)),((2020,4),(200,200,99,None,None,None)),((2020,5),(None,None,3,None,None,None))])
    assert r['n']==4 and r['strict_sign_flip']==1 and r['zero_boundary_change']==1 and r['cross_100k_classification']==2 and r['abs_revision_ge_100k']==1
if __name__=='__main__':
    fixture();p=argparse.ArgumentParser();p.add_argument('--html');a=p.parse_args()
    if a.html:raw=open(a.html,'rb').read()
    else:
        with urllib.request.urlopen(SOURCE,timeout=30) as r:raw=r.read()
    data,mismatch=parse(raw)
    print(json.dumps({'reported_revision_identity_mismatches':mismatch,'source':SOURCE,'sha256':hashlib.sha256(raw).hexdigest(),'unit':'thousands of jobs','paper_only':True,'caution':'third sample-based estimate is neither initial information nor later benchmark final; no release times/market expectations or returns here',**report(data)},indent=2))
