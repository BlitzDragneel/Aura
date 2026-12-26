"""Draft edge knowledge-date candidates after spot and ratio semantic review.
No approval or membership, no actual receipt, no score."""
import json
from pathlib import Path
from datetime import datetime
from collections import Counter
def read(p):return json.loads(Path(p).read_text())
def time(s):return datetime.fromisoformat(s.replace('Z','+00:00')) if s else None
def z(t):return t.isoformat().replace('+00:00','Z') if t else None
def later(values):
 ts=[time(v) for v in values if v]
 return z(max(ts)) if ts else None
def run():
 graph=read('candidate_identity_edges_terra_overlay.json');b=read('boundary_semantic_review.json')['rows'];r=read('full_fixed_ratio_review.json')
 rr={x['identity_row']:x for x in r['different_ticker_rows']+r['same_ticker_rows']}
 by={}
 for x in b:by.setdefault(x['identity_row'],[]).append(x)
 terra=read('terra_old_spot_cessation_qc.json')['rows'][0];lunc=next(x for x in read('listing_clock_qc_part5.json')['rows'] if x['symbol']=='LUNCUSDT')
 # Use independently verified old cessation and reset successor listing.
 for src,sym,role,t in [(terra,'LUNAUSDT','cease',terra['notice_utc']),(lunc,'LUNCUSDT','resume',lunc['planned_open_utc'])]:
  by[9].append({'identity_row':9,'symbol':sym,'role':role,'notice_utc':t,'spot_field_dated_revision_bound_candidate':src['publication_utc'],'whole_identity_related_revision_bound_candidate':src['publication_utc'],'source':src.get('source') or src['sources'][0]})
 out=[]
 segments={x['segment_id']:x for x in graph['segments']}
 for e in graph['edges']:
  old=segments[e['from_segment']]['symbol'];new=segments[e['to_segment']]['symbol']
  br=[x for x in by[e['identity_row']] if (x['symbol']==old and x['role']=='cease') or (x['symbol']==new and x['role']=='resume' and e['kind_candidate']!='absorption_no_join')]
  assert sum(x['role']=='cease' for x in br)==1
  assert sum(x['role']=='resume' for x in br)==(0 if e['kind_candidate']=='absorption_no_join' else 1)
  ratio=rr.get(e['identity_row']);rp=None
  if ratio:
   rp=ratio.get('ratio_known_no_earlier_than_candidate') or ratio['public_notice_utc']
   for a in ratio.get('field_amendments',[]):
    if isinstance(a,dict) and a.get('affects_identity_timing_or_history_review'):rp=later([rp,a.get('upper_bound_utc_candidate')])
  spot=later([x['spot_field_dated_revision_bound_candidate'] for x in br])
  ident=later([x['whole_identity_related_revision_bound_candidate'] for x in br]+[rp])
  # Edge-specific candidate bound does not assert current text was known then,
  # or historical receipt, class source knowledge, or executable credit.
  c={**e,'edge_spot_revision_bound_candidate':spot,'ratio_source_bound_candidate':rp,'edge_identity_revision_bound_candidate':ident,'identity_bound_after_activation_candidate':time(ident)>time(e['activation_utc_candidate']) if ident and e['activation_utc_candidate'] else None,'source_role_review_current_body_only':True,'review_state':'draft','known_at':None,'mapping_approved':False,'actual_credit_utc':None,'selected_boundary_roles':[{k:x[k] for k in ('symbol','role','notice_utc','source')} for x in br]}
  out.append(c)
 d={'state':'edge-specific candidate bounds only; no approval or historical vintage/receipt; no ranking','count':len(out),'kind_counts':dict(Counter(e['kind_candidate'] for e in out)),'after_activation_count':sum(e['identity_bound_after_activation_candidate'] is True for e in out),'rows':out}
 Path('edge_source_bound_candidate.json').write_text(json.dumps(d,indent=2)+'\n')
 print({k:v for k,v in d.items() if k!='rows'})
 for e in out:
  if e['identity_bound_after_activation_candidate']:print(e['identity_row'],e['to_segment'],e['activation_utc_candidate'],e['edge_identity_revision_bound_candidate'])
def fixtures():
 assert later([]) is None and later([None,'2023-01-01T00:00:00Z'])=='2023-01-01T00:00:00Z'
 assert later(['2023-01-01T00:00:00Z','2023-01-02T00:00:00+00:00'])=='2023-01-02T00:00:00Z'
 print('PASS 3 date candidate assertions')
if __name__=='__main__':fixtures();run()
