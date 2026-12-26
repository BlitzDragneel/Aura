"""Pre-score identity ratio lineage checks. Not a membership builder.
No price fields are read. Conversion factor is new quantity / old quantity;
prior quote turnover is unchanged, historical unit prices would divide by
the factor only within same identity and never across a trading gap.
"""
from fractions import Fraction
from collections import defaultdict
import json
from pathlib import Path
def chains(edges,ratio):
    nextedge={};prev={}
    for e in edges:
        if e['kind_candidate']!='fixed_conversion':continue
        a,b=e['from_segment'],e['to_segment'];i=e['identity_row']
        if a==b or a in nextedge or b in prev or i not in ratio:raise ValueError('ambiguous or missing continuity')
        f=Fraction(ratio[i]['new_per_old'])
        if f<=0:raise ValueError('nonpositive conversion')
        nextedge[a]=(b,i,f);prev[b]=a
    roots=sorted(set(nextedge)-set(prev));out=[];seen=set()
    for r in roots:
        seq=[r];k=r;f=Fraction(1);legs=[]
        while k in nextedge:
            if k in seen:raise ValueError('loop or reused segment')
            seen.add(k);b,i,m=nextedge[k];f*=m;legs.append({'identity_row':i,'old_segment':k,'new_segment':b,'new_per_old':str(m),'cumulative_new_per_origin':str(f),'mapping_approved':False});seq.append(b);k=b
        out.append({'origin_segment':r,'latest_segment':k,'legs':legs,'new_per_origin':str(f),'old_price_to_latest_unit_multiplier':str(1/f),'quote_turnover_multiplier':'1','mapping_approved':False})
    if len(seen)!=len(nextedge):raise ValueError('unreachable cycle')
    return out
def fixtures():
    def e(a,b,i,kind='fixed_conversion'):return dict(from_segment=a,to_segment=b,identity_row=i,kind_candidate=kind)
    def f(x):return {'new_per_old':x}
    a=chains([e('a','b',1),e('b','c',2)],{1:f('1/1000'),2:f('10')})
    assert a[0]['new_per_origin']=='1/100' and a[0]['old_price_to_latest_unit_multiplier']=='100'
    assert a[0]['quote_turnover_multiplier']=='1'
    assert chains([e('a','b',1,'reset')],{})==[]
    for es,rs in [([e('a','b',1),e('a','c',2)],{1:f('1'),2:f('1')}),([e('a','b',1),e('c','b',2)],{1:f('1'),2:f('1')}),([e('a','b',1),e('b','a',2)],{1:f('1'),2:f('1')}),([e('a','b',1)],{}),([e('a','b',1)],{1:f('0')})]:
        try:chains(es,rs)
        except ValueError:pass
        else:raise AssertionError(es)
    print('PASS 8 synthetic lineage checks')
if __name__=='__main__':
    fixtures()
    graph=json.load(open('candidate_identity_edges.json'));review=json.load(open('full_fixed_ratio_review.json'))
    by={r['identity_row']:r for r in review['different_ticker_rows']+review['same_ticker_rows']}
    out=chains(graph['edges'],by)
    assert sum(len(r['legs']) for r in out)==50
    result={'state':'fixed-ratio draft lineage only; unit factors from current explicit source checks; no price, turnover or membership transformed; unresolved eligibility/timing/credit retain quarantine','fixed_unit_edges':50,'chains':out,'multi_stage_chains':sum(len(r['legs'])>1 for r in out)}
    Path('fixed_ratio_lineage_qc.json').write_text(json.dumps(result,indent=2)+'\n')
    print('chains',len(out),'multi-stage',result['multi_stage_chains'])
    for r in out:
        if len(r['legs'])>1:print(r['origin_segment'],r['latest_segment'],r['new_per_origin'])
