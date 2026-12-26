"""Combine exact archived pair activity with draft lifecycle evidence.
No source-vintage proof, no approval, no ranking or strategy outcome.
Preserves mismatched notice/first-print clocks as separate values.
"""
from pathlib import Path
from datetime import datetime
from collections import Counter
import json
def read(p):return json.loads(Path(p).read_text())
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00')) if s else None
def matches(symbol,moment,role,inventory,events):
 if not moment:return []
 matches=[]
 for event in inventory:
  for b in event['checked_boundaries']:
   if b['symbol']!=symbol or b['kind']!=role:continue
   # XNO and any other observed first bar different from scheduled opening.
   if stamp(b['notice_utc'])!=stamp(moment) and not(role=='resume' and stamp(b.get('first_positive'))==stamp(moment)):continue
   ge=events[event['identity_row']]
   source_rows=[x for x in ge['boundary_source_time_candidates'] if x['symbol']==symbol and x['kind']==role and stamp(x['notice_utc'])==stamp(b['notice_utc'])]
   candidates={c['article_code']:c for x in source_rows for c in x['source_candidates']}
   matches.append({'identity_row':event['identity_row'],'notice_utc':b['notice_utc'],'archive_state':b['state'],'checksums':b['checksums'],'first_positive':b.get('first_positive'),'last_positive':b.get('last_positive'),'contradicting_bars':b.get('contradicting_bars'),'current_body_literal_candidates':list(candidates.values()),'event_flags':event['coverage_flags']})
 return matches
def classify(ms,role,moment):
 if not ms:return 'missing_boundary_evidence'
 if len(ms)!=1:return 'multiple_boundary_matches_review'
 b=ms[0]
 if b['archive_state']!='verified' or not b['checksums']:return 'archive_unverified'
 if not b['current_body_literal_candidates']:return 'source_clock_missing'
 if b['contradicting_bars']:return 'contradicting_activity'
 if stamp(b['notice_utc'])!=stamp(moment):return 'notice_observation_differ'
 if role=='resume' and stamp(b.get('first_positive'))!=stamp(moment):return 'notice_observation_differ'
 return 'archive_and_literal_source_candidate'
def run():
 graph=read('candidate_identity_edges.json');inv=read('identity_clock_inventory.json')['events'];events={e['identity_row']:e for e in graph['events']};s=read('segment_listing_readiness.json')['rows'];out=[]
 for r in s:
  a=matches(r['symbol'],r['from_utc'],'resume',inv,events);z=matches(r['symbol'],r.get('until_utc'),'cease',inv,events)
  if r['listing_evidence_state']=='current_source_plus_activity_candidate':st='first_pair_source_and_activity_candidate'
  elif r['from_utc'] is None:st='missing_first_pair_source'
  else:st=classify(a,'resume',r['from_utc'])
  en=classify(z,'cease',r['until_utc']) if r.get('until_utc') else 'no_end_in_draft'
  out.append({'segment_id':r['segment_id'],'symbol':r['symbol'],'draft_from_utc':r['from_utc'],'draft_until_utc':r.get('until_utc'),'start_state':st,'start_listing_evidence':r['listing_evidence'],'start_lifecycle_evidence':a,'end_state':en,'end_lifecycle_evidence':z,'review_state':'draft','known_at':None,'mapping_approved':False})
 d={'state':'evidence coverage only; literal source matches need semantic review, no membership, ranking, execution or return score','start_counts':dict(Counter(r['start_state'] for r in out)),'end_counts':dict(Counter(r['end_state'] for r in out)),'rows':out}
 Path('segment_boundary_readiness.json').write_text(json.dumps(d,indent=2)+'\n')
 print(d['start_counts'],d['end_counts'])
 for r in out:
  if r['start_state'] not in ('first_pair_source_and_activity_candidate','archive_and_literal_source_candidate') or r['end_state'] not in ('no_end_in_draft','archive_and_literal_source_candidate'):
   print(r['segment_id'],r['start_state'],r['end_state'])
def test():
 b={'archive_state':'verified','checksums':['x'],'current_body_literal_candidates':[{}],'contradicting_bars':0,'notice_utc':'2021-01-01T04:00:00Z','first_positive':'2021-01-01T04:00:00Z'}
 t=b['notice_utc']
 assert classify([b],'resume',t)=='archive_and_literal_source_candidate'
 assert classify([b,b],'resume',t)=='multiple_boundary_matches_review'
 assert classify([],'resume',t)=='missing_boundary_evidence'
 assert classify([{**b,'checksums':[]}],'resume',t)=='archive_unverified'
 assert classify([{**b,'current_body_literal_candidates':[]}],'resume',t)=='source_clock_missing'
 assert classify([{**b,'contradicting_bars':1}],'cease',t)=='contradicting_activity'
 assert classify([{**b,'first_positive':'2021-01-01T08:00:00Z'}],'resume',t)=='notice_observation_differ'
 assert classify([b],'resume','2021-01-01T08:00:00Z')=='notice_observation_differ'
 print('PASS 8 synthetic checks')
if __name__=='__main__':test();run()
