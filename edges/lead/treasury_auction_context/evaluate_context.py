"""TA-DEALER-01 frozen historical yield context, no trading or external access."""
import bisect, collections, datetime as dt, hashlib, json, math, random, statistics as st, sys
from decimal import Decimal
from pathlib import Path

def qlinear(x,p):
    xs=sorted(x); i=Decimal(len(xs)-1)*Decimal(p);lo=int(i);a=i-lo
    return xs[lo]*(1-a)+xs[min(lo+1,len(xs)-1)]*a

def classify(row,all_rows):
    if row['status']!='verified':return 'source_missing'
    date=row['comp_auction_close_date']
    past=sorted([r for r in all_rows if r['reopening']==row['reopening'] and r['comp_auction_close_date']<date],key=lambda x:(x['comp_auction_close_date'],x['cusip']))
    if len(past)<12:return 'warmup'
    if len(past)>12 and past[-13]['comp_auction_close_date']==past[-12]['comp_auction_close_date']:return 'boundary_tie'
    prev=past[-12:]
    if any(x['status']!='verified' for x in prev):return 'history_missing'
    vals=[Decimal(x['share']) for x in prev]; cur=Decimal(row['share'])
    if cur>qlinear(vals,'.75'):return 'high'
    if cur<qlinear(vals,'.25'):return 'low'
    return 'neutral'

def context_rows(rows,yields):
    dates=sorted(yields)
    assert len(dates)==len(set(dates)) and all(dt.date.fromisoformat(d).isoformat()==d for d in dates)
    assert all(isinstance(v,str) and Decimal(v).is_finite() for v in yields.values())
    assert len({(r['comp_auction_close_date'],r['cusip']) for r in rows})==len(rows)
    out=[]
    for r in rows:
        day=r['comp_auction_close_date']
        if not '2008-01-01'<=day<='2026-12-24':continue
        kind=classify(r,rows);o={'date':day,'class':r['reopening'],'source_status':r['status'],'kind':kind}
        i=bisect.bisect_right(dates,day)
        if kind in ('high','low','neutral'):
            if i+4>=len(dates):o['kind']='outcome_missing'
            else:
                d0,d4=dates[i],dates[i+4]
                o.update(yield_baseline_date=d0,yield_end_date=d4,delta_bp=float(100*(Decimal(yields[d4])-Decimal(yields[d0]))))
                assert day<d0<d4
        out.append(o)
    return out

def summarize(rows):
    group={k:[r['delta_bp'] for r in rows if r['kind']==k and 'delta_bp' in r] for k in ('high','low','neutral')}
    high,low=group['high'],group['low'];h,l=st.mean(high) if high else None,st.mean(low) if low else None
    diff=h-l if h is not None and l is not None else None
    den=math.sqrt(st.variance(high)/len(high)+st.variance(low)/len(low)) if min(len(high),len(low))>=2 else None
    allobs=sum(group.values(),[])
    return {'n_total':len(rows),'counts':dict(collections.Counter(r['kind'] for r in rows)),
            'source_coverage':sum(r['source_status']=='verified' for r in rows)/len(rows) if rows else None,
            'n_scored':len(allobs),'means_bp':{k:st.mean(v) if v else None for k,v in group.items()},
            'all_scored_mean_bp':st.mean(allobs) if allobs else None,'high_minus_low_bp':diff,'welch_t':diff/den if den else None}

def date_means(rows):
    dd=collections.defaultdict(list)
    for r in rows:
        if 'delta_bp' in r:dd[r['date'],r['kind']].append(r['delta_bp'])
    return [{'date':key[0],'kind':key[1],'delta_bp':st.mean(vals),'source_status':'verified'} for key,vals in dd.items()]
def year_boot(rows,seed=81228,n=10000):
    by=collections.defaultdict(list)
    for r in rows:by[r['date'][:4]].append(r)
    years=sorted(by);rng=random.Random(seed);samples=[]
    for i in range(n):
        a=[r for y in rng.choices(years,k=len(years)) for r in by[y]]
        h=[r['delta_bp'] for r in a if r['kind']=='high'];l=[r['delta_bp'] for r in a if r['kind']=='low']
        if h and l:samples.append(st.mean(h)-st.mean(l))
    s=sorted(samples)
    return {'seed':seed,'n':n,'valid':len(s),'ci95_bp':[float(s[int(.025*(len(s)-1))]),float(s[int(.975*(len(s)-1))])] if s else None}
def summary(rows):
    early=[r for r in rows if r['date']<'2019'];hold=[r for r in rows if r['date']>='2019']
    a,b=summarize(early),summarize(hold);boot=year_boot(hold)
    years=sorted(set(r['date'][:4] for r in hold));loo={y:summarize([r for r in hold if r['date'][:4]!=y])['high_minus_low_bp'] for y in years}
    gate={
      'both_positive':all(x['high_minus_low_bp'] is not None and x['high_minus_low_bp']>0 for x in (a,b)),
      'min_count_each':all(x['counts'].get(k,0)>=20 for x in (a,b) for k in ('high','low')),
      'hold_t_ge2':b['welch_t'] is not None and b['welch_t']>=2,
      'hold_year_boot_lower_gt_zero':boot['valid']>=9500 and boot['ci95_bp'][0]>0,
      'source_coverage_ge80_both':all(x['source_coverage']>=.8 for x in (a,b)),
      'hold_leave_year_out_positive':all(x is not None and x>0 for x in loo.values()),
      'hold_high_above_neutral_low_below':all(b['means_bp'][k] is not None for k in ('high','low','neutral')) and b['means_bp']['high']>b['means_bp']['neutral']>b['means_bp']['low']}
    return {'paper_only':True,'context_not_trade':True,'early':a,'held_out':b,'held_year_bootstrap':boot,'held_leave_year_out':loo,'gates':gate,'all_gates_pass':all(gate.values()),
            'annual':{y:summarize([r for r in rows if r['date'][:4]==y]) for y in sorted(set(r['date'][:4] for r in rows))},
            'new_reopen_descriptive':{cl:{name:summarize([r for r in subset if r['class']==cl]) for name,subset in [('early',early),('hold',hold)]} for cl in ('Yes','No')},
            'same_date_class_means_sensitivity':{'early':summarize(date_means(early)),'hold':summarize(date_means(hold))}}
def tests():
    def fixture(date,i,share='0.2',cl='No',status='verified'):return {'comp_auction_close_date':date,'cusip':str(i),'reopening':cl,'status':status,'share':share}
    r=[fixture(f'2007-{i:02d}-01',i,str(Decimal(i)/100)) for i in range(1,13)]
    x=fixture('2008-01-01',99,'0.5');test=r+[x]
    assert classify(x,test)=='high'
    assert classify(fixture('2008-01-01',99,'0.01'),test)=='low'
    assert classify(fixture('2008-01-01',99,'0.0925'),test)=='neutral'
    assert classify(fixture('2008-01-01',99,'0.0375'),test)=='neutral'
    assert classify(x,test+[fixture('2008-01-01',100,'0.9')])=='high'
    assert classify(x,test+[fixture('2009-01-01',101,'0.9')])=='high'
    assert classify(x,test[:-2]+[x])=='warmup'
    damaged=[dict(v, status='missing') if v['cusip']=='1' else v for v in test]
    assert classify(x,damaged)=='history_missing'
    assert classify(x,test+[fixture('2007-01-01',100)])=='boundary_tie'
    assert classify(dict(x,status='missing'),test)=='source_missing'
    ys={f'2008-01-0{i}':str(i) for i in range(1,7)}
    assert context_rows(test,ys)[0]['delta_bp']==400.
    assert context_rows(test,dict(list(ys.items())[:5]))[0]['kind']=='outcome_missing'
    print('12 synthetic assertions pass')
if __name__=='__main__':
    if len(sys.argv)==2 and sys.argv[1]=='test':tests()
    else:
        rows=json.loads(Path(sys.argv[1]).read_text())['rows'];ys=json.loads(Path(sys.argv[2]).read_text())['yields'];out=context_rows(rows,ys)
        res=summary(out);res['inputs_sha256']={x:hashlib.sha256(Path(x).read_bytes()).hexdigest() for x in sys.argv[1:3]}
        Path(sys.argv[3]).write_text(json.dumps(res,indent=2)+'\n')
        Path('local_scored_rows.json').write_text(json.dumps(out,indent=2))
        print(json.dumps({k:res[k] for k in ('early','held_out','held_year_bootstrap','gates','all_gates_pass')},indent=2))
