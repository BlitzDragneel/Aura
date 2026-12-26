"""Refresh listing work queue after each completed archive batch.
Keep independent listing audits, never infer historical identity from a ticker.
Source metadata only; no quote totals exported, rank or strategy outcome.
"""
import json,re
from pathlib import Path
def read(p):return json.loads(Path(p).read_text())
def run():
 x=read('classification_priority.json');c=read('catalog_manifest.json');dis=read('asset_dispositions.json')['dispositions'];graph=read('candidate_identity_edges.json');seg={}
 for t in graph['segments']:seg.setdefault(t['symbol'],[]).append(t)
 a={}
 for z in sorted(Path('.').glob('listing_clock_qc*.json')):
  for r in read(z)['rows']:
   k=(r['symbol'],r['first_catalogue_month']);prev=a.get(k)
   if prev and (r.get('checksum')!=prev.get('checksum') or r.get('source')!=prev.get('source')):raise ValueError('conflicting listing evidence; explicit review needed')
   a[k]=r
 out=[]
 for r in x['queue']:
  s=r['symbol'];first=c[s][0];m=re.search(r'\d{4}-\d\d',first['key']).group();f=Path(f'daily/{s}-{m}.json');activity=None;digest=None
  if f.exists():
   z=read(f);assert z['key']==first['key'];digest=z['sha256'];activity=next((q[0] for q in z['rows'] if int(q[2])>0),None)
  refs=sorted(set(u for z in dis[s[:-4]]['source_reasons'] for u in z.get('sources',[])))
  row={'symbol':s,'class_status':r['classification'],'catalogue_first_month':m,'first_positive_day_in_exact_first_month':activity,'first_month_archive_sha256':digest,'listing_clock_state':'unknown','official_spot_listing_source':None,'class_evidence_links':refs,'event_segment_ids':[t['segment_id'] for t in seg.get(s,[])],'first_month_outside_scope':m<'2017-10','note':'No inferred actual listing from month/day or current class evidence. Priority queue only; no final rank.'}
  if (s,m) in a:
   z=a[s,m];ok=z['status']=='verified' and z['publication_utc'] and z['first_positive_archive_day']==activity and z['exact_daily_sha256']==digest
   row.update(listing_clock_state='current_source_and_first_positive_activity_reviewed' if ok else 'source_or_archive_issue',official_spot_listing_source=z['source'],public_notice_utc=z['publication_utc'],first_positive_start=z.get('first_positive_start'),first_positive_5m_checksum=z.get('checksum'),planned_open_difference_seconds=z.get('first_positive_vs_announced_seconds'),source_note=z.get('note'))
  out.append(row)
 z={'state':'listing source work queue, no eligible ranks or score','priority_months':x['months_considered'],'listing_clock_reviewed':sum(r['listing_clock_state']=='current_source_and_first_positive_activity_reviewed' for r in out),'rows':out}
 Path('priority_listing_queue.json').write_text(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n')
 print('priority',len(out),'first positive day',sum(r['first_positive_day_in_exact_first_month'] is not None for r in out),'outside scope',sum(r['first_month_outside_scope'] for r in out),'listing clocks reviewed',z['listing_clock_reviewed'],'with event segment',sum(bool(r['event_segment_ids']) for r in out))
if __name__=='__main__':run()
