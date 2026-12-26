"""Record manual review of the 120 selected current official notice clauses.
Only the displayed spot clock and scope are determined, not original article
version, historical receipt, individual credit or membership approval.
"""
import json,datetime as dt
from pathlib import Path
from collections import Counter
def read(p):return json.loads(Path(p).read_text())
def stamp(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
def z(t):return t.isoformat().replace('+00:00','Z')
def review_bound(row):
 p=stamp(row['source_metadata']['publication_utc']);spot=p;identity=p;spot_edits=[];id_edits=[]
 for e in row['candidate']['amendments']:
  if not e['affects_identity_timing_or_history_review']:continue
  b=e.get('upper_bound_utc_candidate')
  if not b:raise ValueError('amendment bound absent')
  v=stamp(b);identity=max(identity,v);id_edits.append(e['field'])
  if e['field']=='unknown_scope' or (e['field']=='mapping_open' and row['role']=='resume'):
   spot=max(spot,v);spot_edits.append(e['field'])
 return z(spot),z(identity),spot_edits,id_edits
def test():
 r={'source_metadata':{'publication_utc':'2022-01-01T05:00:00Z'},'candidate':{'amendments':[]},'role':'resume'}
 assert review_bound(r)[:2]==('2022-01-01T05:00:00Z',)*2
 for field,spot,ident in [('mapping_open',True,True),('chart_history',False,True),('unknown_scope',True,True),('margin_only',False,False)]:
  e={'field':field,'upper_bound_utc_candidate':'2022-01-03T00:00:00Z','affects_identity_timing_or_history_review':ident}
  q={**r,'candidate':{'amendments':[e]}}
  v=review_bound(q);assert (v[0]!='2022-01-01T05:00:00Z')==spot and (v[1]!='2022-01-01T05:00:00Z')==ident
  if field=='mapping_open':assert review_bound({**q,'role':'cease'})[0]=='2022-01-01T05:00:00Z'
 print('PASS 6 synthetic amendment scope assertions')
def run():
 rows=read('boundary_semantic_review_draft.json')
 assert len(rows)==120 and all(r['body_and_publication_match_prior'] and r['matching_context_count'] for r in rows)
 # All rows were manually inspected against the exact source context. For
 # older notices that say "all trading pairs", not just spot, preserve that
 # literal scope (distinct from explicit margin/derivative clauses).
 all_pair_older={0,3,4,5,25,26}
 explicit_revision={(27,'cease'),(27,'resume'),(28,'resume'),(38,'resume')}
 inventory={e['identity_row']:e for e in read('identity_clock_inventory.json')['events']}
 out=[]
 for r in rows:
  i=r['identity_row'];sym=r['symbol'];role=r['role'];b=next(x for x in inventory[i]['checked_boundaries'] if x['symbol']==sym and x['kind']==role and x['notice_utc']==r['notice_utc'])
  s,ib,se,ie=review_bound(r)
  scope='all_existing_asset_trading_pairs_in_older_notice' if i in all_pair_older and role=='cease' else 'explicit_USDT_spot_pair_or_all_spot_pairs'
  if (i,role) in explicit_revision:scope='explicit_revised_spot_schedule'
  note=None
  if i==6 and role=='cease':note='Five positive bars after scheduled NPXS halt, quarantine contradiction.'
  if i==11 and role=='resume':note='Official XNO open 04:00, exact first positive 08:00, no revised notice located. Preserve both clocks.'
  if i==0 and role=='cease':note='Later VEN activity anomaly remains quarantined; day of halt itself agrees.'
  if i==9:note='New Terra 2.0 LUNA distinct from old Terra; chart reused data, reset.'
  row={'identity_row':i,'symbol':sym,'role':role,'notice_utc':r['notice_utc'],'source':'https://www.binance.com/en/support/announcement/detail/'+r['selected_source'],'source_metadata':r['source_metadata'],'scope':scope,'current_source_role_semantics':'manually_reviewed_matches_current_notice','spot_field_dated_revision_bound_candidate':s,'whole_identity_related_revision_bound_candidate':ib,'spot_field_amendment_scope':se,'identity_related_amendment_scope':ie,'actual_original_version_verified':False,'historical_receipt_verified':False,'actual_credit_utc':None,'known_at':None,'mapping_approved':False,'first_positive':b['first_positive'],'last_positive':b['last_positive'],'archive_checksums':b['checksums'],'contradicting_bars':b['contradicting_bars'],'note':note}
  out.append(row)
 d={'state':'all selected current body spot role statements manually reviewed; bounds are candidate conventions only, no final known_at, rank, mapping approval or score','count':len(out),'scope_counts':dict(Counter(r['scope'] for r in out)),'spot_revision_bound_shift_count':sum(r['spot_field_dated_revision_bound_candidate']!=r['source_metadata']['publication_utc'] for r in out),'identity_revision_bound_shift_count':sum(r['whole_identity_related_revision_bound_candidate']!=r['source_metadata']['publication_utc'] for r in out),'rows':out}
 Path('boundary_semantic_review.json').write_text(json.dumps(d,indent=2)+'\n')
 for i in range(4):
  q={k:v for k,v in d.items() if k!='rows'};q.update(part=i+1,rows=out[30*i:30*(i+1)])
  Path(f'boundary_semantic_review_part{i+1}.json').write_text(json.dumps(q,separators=(',',':'))+'\n')
 print({k:v for k,v in d.items() if k!='rows'})
 for r in out:
  if stamp(r['spot_field_dated_revision_bound_candidate'])>stamp(r['notice_utc']) or stamp(r['whole_identity_related_revision_bound_candidate'])>stamp(r['notice_utc']):print(r['symbol'],r['role'],r['notice_utc'],r['spot_field_dated_revision_bound_candidate'],r['whole_identity_related_revision_bound_candidate'])
if __name__=='__main__':test();run()
