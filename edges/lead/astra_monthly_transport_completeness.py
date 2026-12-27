"""Pre-score coverage only; no final membership, prices, or outcome.
Check only the provisional seed transport. A boundary proof can be positive,
explicitly zero, or unresolved (including missing file/first candle).
Multiple physical pairs for a draft identity still need reviewed lineage.
"""
import argparse,json,datetime,collections,hashlib
from pathlib import Path
def summarize(seed,inventory,meta):
    requests=collections.defaultdict(set)
    for r in seed['requests']:requests[r['month']].add(r['symbol'])
    result=[]
    for row in inventory['months']:
        month=row['month']; allc=row['candidate_identities']; selected=requests.get(month,set())
        def state(pair):
            r=meta.get((pair,month))
            if not r:return 'not_acquired'
            if not r.get('archive_integrity_verified') or r.get('first_day_daily_parity')!='exact':return 'unresolved'
            n=r.get('first_trade_count')
            if type(n) is not int or n<0:return 'unresolved'
            return 'positive' if n>0 else 'explicit_zero'
        counts=collections.Counter(state(pair) for pair in selected)
        roots=[c for c in allc if selected.intersection(c['possible_pairs'])]
        # Do not presume one positive proves valid identity if possible aliases overlap.
        per_root=collections.Counter()
        for c in roots:
            st=[state(s) for s in c['possible_pairs']]
            if st.count('positive')>1:per_root['multiple_positive_needs_identity_review']+=1
            elif any(s in ('not_acquired','unresolved') for s in st):per_root['incomplete_boundary_evidence']+=1
            elif st.count('positive')==1:per_root['one_positive_physical_pair']+=1
            else:per_root['all_explicit_zero']+=1
        no_unknown=not any(counts[k] for k in ('not_acquired','unresolved')) and not per_root['incomplete_boundary_evidence']
        # Diagnostic only: need additional candidates if fully transported and fewer
        # than 50 roots have a positive pair, even before resolving overlaps.
        poss=per_root['one_positive_physical_pair']+per_root['multiple_positive_needs_identity_review']
        expand=bool(no_unknown and len(allc)>len(roots) and poss<50)
        result.append({'month':month,'all_candidate_root_count':len(allc),'seed_physical_requests':len(selected),'physical_state_counts':dict(counts),'draft_root_evidence_counts':dict(per_root),'seed_transport_complete':no_unknown,'more_candidate_transport_indicated':expand})
    return result
def fixtures():
    seed={'requests':[{'month':'2018-01','symbol':x} for x in ('A','B','C')]}
    inv={'months':[{'month':'2018-01','candidate_identities':[{'possible_pairs':['A','B']},{'possible_pairs':['C']},{'possible_pairs':['D']}]}]}
    p=lambda n:{'archive_integrity_verified':True,'first_day_daily_parity':'exact','first_trade_count':n}
    m={('A','2018-01'):p(1),('B','2018-01'):p(0)}
    a=summarize(seed,inv,m)[0];assert not a['seed_transport_complete'] and a['draft_root_evidence_counts']['one_positive_physical_pair']==1
    m['C','2018-01']=p(0);a=summarize(seed,inv,m)[0];assert a['seed_transport_complete'] and a['more_candidate_transport_indicated']
    m['B','2018-01']=p(2);a=summarize(seed,inv,m)[0];assert a['draft_root_evidence_counts']['multiple_positive_needs_identity_review']==1
    m['C','2018-01']={'http_status':404};a=summarize(seed,inv,m)[0];assert not a['seed_transport_complete'] and a['physical_state_counts']['unresolved']==1
    m['C','2018-01']=p(0);m['C','2018-01']['first_day_daily_parity']='quarantined_difference';assert not summarize(seed,inv,m)[0]['seed_transport_complete']
    print('5 synthetic coverage checks passed; no price data')
def main():
    p=argparse.ArgumentParser();p.add_argument('--through');p.add_argument('--self-test',action='store_true');a=p.parse_args()
    if a.self_test:return fixtures()
    assert a.through
    sp=Path('identity_monthly_seed_'+a.through+'.json');ip=Path('identity_monthly_candidate_inventory_'+a.through+'.json')
    s=json.loads(sp.read_text());v=json.loads(ip.read_text());m={}
    for f in Path('monthly_5m_private_v4').glob('*.json'):
        x=json.loads(f.read_text());m[x['symbol'],x['month']]=x
    rows=summarize(s,v,m)
    total=collections.Counter()
    for row in rows:total.update(row['physical_state_counts'])
    out={'state':'pre-score transport diagnostics only; no ranked membership or prices','checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'through':a.through,'seed_sha256':hashlib.sha256(sp.read_bytes()).hexdigest(),'inventory_sha256':hashlib.sha256(ip.read_bytes()).hexdigest(),'total_physical_states':dict(total),'seed_transport_complete_months':sum(r['seed_transport_complete'] for r in rows),'months_with_expansion_indicated':sum(r['more_candidate_transport_indicated'] for r in rows),'rows':rows}
    Path('monthly_transport_completeness.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='rows'})
if __name__=='__main__':main()
