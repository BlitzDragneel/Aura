"""Apply only source-backed old LUNA cessation as a DRAFT graph overlay.
UST cessation is independent pending-class evidence, not a new eligible edge.
"""
import json,copy
from pathlib import Path
from datetime import datetime
def read(p):return json.loads(Path(p).read_text())
def apply(graph,proof,notes):
 q=copy.deepcopy(graph);rows={r['symbol']:r for r in proof['rows']};r=rows['LUNAUSDT'];u=rows['USTUSDT']
 assert r['status']=='verified' and r['contradicting_notice_bars']==0
 assert proof['prior_monthly_boundary_checksum_recheck']['LUNAUSDT_2022-05']==notes['entries'][9]['boundary_verified']['old_sha256']
 assert r['sha256']!=notes['entries'][9]['boundary_verified']['old_sha256'] # independent daily ZIP, not monthly ZIP
 assert r['last_positive_start'].replace('+00:00','Z')==notes['entries'][9]['boundary_verified']['old_last_positive_5m_utc']
 assert datetime.fromisoformat(r['publication_utc'].replace('Z','+00:00'))<datetime.fromisoformat(r['notice_utc'].replace('Z','+00:00'))
 old=[s for s in q['segments'] if s['segment_id']=='LUNAUSDT@preexisting_unknown_start'];assert len(old)==1
 s=old[0];assert s['until_utc'] is None and s['end_unknown'] and s['review_state']=='draft' and s['known_at'] is None
 s.update(until_utc=r['notice_utc'],end_unknown=False,end_candidate_source=r['sources'][0],end_candidate_archive_sha256=r['sha256'],end_publication_utc_candidate=r['publication_utc'],end_review_state='draft_current_source_and_archive_match')
 ev=next(e for e in q['events'] if e['identity_row']==9)
 ev['boundary_source_time_candidates'].append({'symbol':'LUNAUSDT','kind':'cease','notice_utc':r['notice_utc'],'source_candidates':[{'article_code':proof['source_metadata']['article_code'],'publication_utc':r['publication_utc'],'match':'current official notice explicitly names old LUNA/USDT spot cessation, archive verified no later positive bars','amendments':[]} ]})
 ev['coverage_flags'].append('old_luna_cessation_current_source_match_draft')
 ev['supplemental_pending_class_ust_cessation']=u
 q['state']='draft overlay of unchanged graph; old LUNA exact source cessation candidate added; no membership approval or return score'
 return q
if __name__=='__main__':
 g=read('candidate_identity_edges.json');p=read('terra_old_spot_cessation_qc.json');n=read('identity_notes.json');q=apply(g,p,n)
 assert len(q['segments'])==len(g['segments']) and q['edges']==g['edges']
 old=[s for s in q['segments'] if s['segment_id']=='LUNAUSDT@preexisting_unknown_start'][0]
 assert old['until_utc']=='2022-05-13T00:40:00Z' and old['known_at'] is None
 assert g['segments']!=q['segments']
 Path('candidate_identity_edges_terra_overlay.json').write_text(json.dumps(q,separators=(',',':'))+'\n')
 print('old LUNA closure candidate',old['until_utc'],'graph segments',len(q['segments']),'edges',len(q['edges']),'no ranks')
