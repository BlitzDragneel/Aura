"""Bounded pre-score metadata request queue. Never a final universe.
Raw top80 (including pending classes), plus graph-linked names around current
month boundary. No price indicators, no returns and no 5m inspection.
"""
import collections,datetime as dt,hashlib,json,decimal,re,argparse
from pathlib import Path
D=decimal.Decimal
P=Path('.')
def load(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def expand(raw, edges, t):
    selected=set(raw); reasons=collections.defaultdict(set)
    # Only graph transitions within 90 completed days or the first day;
    # this is a bounded acquisition heuristic, not a continuity ruling.
    nearby=[(a,b) for a,b,d in edges if t-dt.timedelta(days=90)<=d<t+dt.timedelta(days=1)]
    while True:
        old=len(selected)
        for a,b in nearby:
            if a in selected or b in selected:
                selected.update((a,b));reasons[a].add(b);reasons[b].add(a)
        if len(selected)==old:return selected,reasons
def main():
    catpath=P/'catalog_manifest.json';regpath=P/'asset_dispositions.json';graphpath=P/'candidate_identity_edges_terra_overlay.json';cat=load(catpath);reg=load(regpath);graph=load(graphpath)
    seg={r['segment_id']:r['symbol'] for r in graph['segments']}
    edges=[(seg[x['from_segment']],seg[x['to_segment']],dt.date.fromisoformat(x['activation_utc_candidate'][:10])) for x in graph['edges'] if x['activation_utc_candidate']]
    excl={s+'USDT' for s,x in reg['dispositions'].items() if x['status']=='exclude'}
    bymonth=collections.defaultdict(list)
    for s,records in cat.items():
        for i in records:
            m=re.search(r'(\d{4}-\d{2})\.zip$',i['key']).group(1)
            if '2017-10'<=m<='2026-11':bymonth[m].append((s,i))
    complete=[]
    for m,items in sorted(bymonth.items()):
        if not all((P/'daily'/f'{s}-{m}.json').exists() for s,_ in items):break
        complete.append(m)
    data=collections.defaultdict(dict)
    for m in complete:
        for s,i in bymonth[m]:
            x=load(P/'daily'/f'{s}-{m}.json');assert x['key']==i['key']
            for d,v,n in x['rows']:
                d=dt.date.fromisoformat(d);assert d not in data[s];data[s][d]=(D(v),n)
    req=[]; audit=[];nominal=0; extras=0; absent=0
    for m in complete:
        if m<'2018-01':continue
        t=dt.date.fromisoformat(m+'-01');days=[t-dt.timedelta(days=i) for i in range(1,91)]
        raw=[]
        for s,rows in data.items():
            if s in excl:continue
            obs=[rows[d] for d in days if d in rows and rows[d][1]>0]
            if len(obs)>=30:raw.append((s,sum((v for v,n in obs),D(0))))
        raw.sort(key=lambda x:(-x[1],x[0])); ranks={s:i for i,(s,v) in enumerate(raw[:80],1)}
        selected,reasons=expand(ranks,edges,t)
        available={s for s,_ in bymonth[m]}
        for s in sorted(selected):
            nominal+=s in ranks;extras+=s not in ranks;absent+=s not in available
            req.append({'symbol':s,'month':m})
            audit.append({'symbol':s,'month':m,'raw_rank':ranks.get(s),'linked':sorted(reasons[s]),'has_catalog_month':s in available})
    assert len(req)==len({(r['month'],r['symbol']) for r in req})
    out={'state':'reviewed_metadata_request_only','scope':'nominal prior-90 top80 + nearby draft identity graph links; not exhaustive or frozen rank. Missing archive/first bar is unknown; no return/price scoring. Expand after final mapping review.','catalog_sha256':sha(catpath),'class_sha256':sha(regpath),'graph_sha256':sha(graphpath),'through':complete[-1],'requests':req}
    q=Path('monthly_boundary_work_requests_'+complete[-1]+'.json');q.write_text(json.dumps(out,indent=2)+'\n')
    Path('monthly_boundary_work_audit_'+complete[-1]+'.json').write_text(json.dumps({'manifest_sha256':sha(q),'nominal':nominal,'graph_additions':extras,'no_month_in_catalog':absent,'audit':audit},indent=2)+'\n')
    print(q,'requests',len(req),'nominal',nominal,'graph additions',extras,'absent catalogue month',absent,'sha',sha(q))
def tests():
    t=dt.date(2026,1,1);d=t-dt.timedelta(days=30)
    sel,links=expand(['A'],[('B','C',d),('A','B',d),('C','D',t-dt.timedelta(days=91)),('C','E',t+dt.timedelta(days=1))],t)
    assert sel=={'A','B','C'} and links['B']=={'A','C'}
    assert expand([], [('A','B',d)],t)[0]==set()
    assert expand(['A'], [('A','B',t)],t)[0]=={'A','B'}
    assert expand(['A'], [('A','B',t-dt.timedelta(days=90))],t)[0]=={'A','B'}
    print('PASS 4 synthetic queue tests')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');a=p.parse_args();tests() if a.self_test else main()
