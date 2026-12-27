"""Freeze only the bounded source-covered notice metadata, not an eligible-trade universe.
No prices, funding, scores, or contemporaneous delivery claims.
"""
import csv, json, hashlib, collections, pathlib, datetime as dt
from decimal import Decimal
D=pathlib.Path('.')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())['records']
def unique(rows,key):
 out={}
 for row in rows:
  k=row[key]
  if k in out: raise ValueError(f'duplicate {k}')
  out[k]=row
 return out
idx=D/'binance_delist_index_20261227.csv'
index=unique(list(csv.DictReader(idx.open())), 'article_id')
discoveries=[D/n for n in ('binance_delist_older_discovery_20261227_07.json','binance_delist_completeness_discovery_20261227_14.json','binance_delist_completeness_discovery_20261227_16.json')]
all_sources={aid:'current_english_index' for aid in index}
for p in discoveries:
 for r in read(p):
  aid=r['article_id']
  if aid in all_sources: raise ValueError(f'duplicate discovery {aid}')
  all_sources[aid]=p.name
bfiles=sorted(D.glob('binance_delist_body_audit*.json'))
cfiles=sorted(D.glob('binance_delist_cms_clocks*.json'))
b={};c={};sources={}
for ps,target in ((bfiles,b),(cfiles,c)):
 for p in ps:
  for r in read(p):
   aid=r['article_id']
   assert aid not in target,aid
   target[aid]=r
   sources[(aid,'body' if target is b else 'clock')]=p.name
assert set(b)==set(c)=={aid for aid,r in index.items() if r['provisional_title_category'] in ('C','R')} | (set(all_sources)-set(index))
assert len(all_sources)==513 and len(b)==105
rows=[]; counts=collections.Counter(); refs=collections.Counter()
for aid in sorted(all_sources):
 row=dict(article_id=aid,discovery=all_sources[aid],index_category=index.get(aid,{}).get('provisional_title_category',''),disposition='title_screen_not_body_audited',body_status='',assets='',current_publish_ms='',current_publish_utc='',current_update_utc='',candidate_boundary_utc='',parent_notice_id='',spot_end_or_prior_halt='',body_file='',clock_file='',body_sha256='',score_ready='false')
 if aid in b:
  v=b[aid];w=c[aid];status=v['body_status_current_vintage'];pub=w['publish_ms_raw'];t=dt.datetime.fromtimestamp(pub/1000,dt.timezone.utc)
  assert w['state']=='current_cms_metadata' and t.strftime('%Y-%m-%d %H:%M')==v['article_displayed_publication_minute'], aid
  assert w['original_revision_verified'] is False and w['historical_receipt_verified'] is False and v['score_ready'] is False
  group={'full_token_spot':'ordinary_provisional','full_token_spot_migration_review':'migration_scope_review','amendment_to_prior_full_token_spot':'linked_amendment','completion_to_prior_full_token_spot':'linked_completion'}.get(status,'excluded_body_audited')
  parent=v.get('parent_notice_id') or v.get('original_event_article_id') or ''
  if group.startswith('linked_'):
   assert parent in b and b[parent]['body_status_current_vintage'].startswith('full_token_spot'), (aid,parent)
   assert c[parent]['publish_ms_raw']<pub,(aid,parent)
  anchor=''
  if group in ('ordinary_provisional','migration_scope_review'):
   assert len(v['assets']), aid
   if not v['announced_spot_end_utc_current_vintage']:
    assert aid=='0a17fc70baad496aa2bbc47661aa6727' and v.get('prior_all_spot_halt_utc'),aid
   # Integer ceiling of inclusive notice time +15 min. This is not a historical fill.
   if v['announced_spot_end_utc_current_vintage']:
    anchor=dt.datetime.fromtimestamp(((pub+900000+299999)//300000)*300,dt.timezone.utc).isoformat()
   refs[group]+=len(v['assets'])
  row.update(disposition=group,body_status=status,assets='|'.join(v['assets']),current_publish_ms=pub,current_publish_utc=w['current_cms_publish_utc'],current_update_utc=w.get('current_cms_last_update_utc') or '',candidate_boundary_utc=anchor,parent_notice_id=parent,spot_end_or_prior_halt=json.dumps(v.get('announced_spot_end_utc_current_vintage') or v.get('prior_all_spot_halt_utc') or '',sort_keys=True),body_file=sources[aid,'body'],clock_file=sources[aid,'clock'],body_sha256=w['body_sha256'])
 counts[row['disposition']]+=1
 rows.append(row)
assert sum(counts.values())==513 and counts['title_screen_not_body_audited']==408
assert counts['ordinary_provisional']==58 and counts['migration_scope_review']==33 and sum(refs.values())==243
assert counts['linked_amendment']==2 and counts['linked_completion']==2 and counts['excluded_body_audited']==10
out=D/'binance_delist_bounded_metadata_inventory_20261227_17.csv'
with out.open('w',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)
summary={'scope':'bounded reproducible public source-covered metadata snapshot, provisional; not full historical universe or eligible USDT perpetual entries','source_coverage':{'current_english_index':458,'current_index_C_R_body_audits':50,'current_index_other_title_only':408,'older_bounded_discovery':26,'additional_discovery':10,'last_bounded_discovery':19,'unique_source_ids':513,'body_and_current_clock_audited':105,'exact_current_display_minute_matches':105},'counts':dict(counts),'candidate_asset_references_not_unique_or_eligible':dict(refs),'manifest_csv':out.name,'manifest_sha256':sha(out),'inputs':{p.name:sha(p) for p in [idx,*discoveries,*bfiles,*cfiles]},'limitations':['Search result lists are bounded and incomplete; other site categories and non-English/older sources not exhaustively enumerated. Title-only screening is not body proof.','Original prior 38-notice/144-reference artifact not recovered; reconcile before declaring completeness.','Current publication epoch-millisecond metadata is not immutable contemporaneous notice or receipt. Body revisions may be missing from CMS lastUpdateTime.','Migration/rebrand/merge and already-halted COVER scope await peer ruling; separate from ordinary candidates.','Actual historical USDT perpetual eligibility, tradability, quotes, prices, funding, costs and returns not evaluated; rights gate remains.'], 'score_ready':False}
j=D/'binance_delist_bounded_metadata_manifest_20261227_17.json';j.write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
print(json.dumps(summary['counts']),json.dumps(refs),sha(out),sha(j))
