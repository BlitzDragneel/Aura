"""Delisting notice public timestamp checks, not historic receipt or fills."""
from identity_publication_qc import fetch,article_code,sha
import json, datetime as dt, concurrent.futures as cf
from pathlib import Path
def ts(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
p=Path('spot_delisting_register.json');rows=json.loads(p.read_text())['rows']
refs={i:r.get('source') for i,r in enumerate(rows)}
codes=sorted({article_code(u) for u in refs.values() if isinstance(u,str) and article_code(u)})
cache=Path('delist_publication_cache.json')
existing=json.load(open('identity_publication_cache.json'))
rec=json.loads(cache.read_text()) if cache.exists() else {}
for c in codes:
 if c in existing and c not in rec:rec[c]=existing[c]
pending=[c for c in codes if c not in rec][:120]
with cf.ThreadPoolExecutor(max_workers=4) as pool:
 for c,r in zip(pending,pool.map(fetch,pending)):
  rec[c]=r; cache.write_text(json.dumps(rec,indent=2)+'\n')
out=[]
for i,r in enumerate(rows):
 u=refs[i];c=article_code(u) if isinstance(u,str) else None;a=rec.get(c,{})
 cease=r['sourced_spot_cease_utc']; pub=a.get('publication_utc')
 gap=(ts(cease)-ts(pub)).total_seconds() if pub else None
 out.append({'symbol':r['symbol'],'cease_utc':cease,'source':u,'article_code':c,'publication_utc':pub,'lead_seconds':gap,'state':'unknown' if gap is None else 'published_after_cessation' if gap<0 else 'public_notice_precedes_or_equals_cessation','notice_date_mismatch':bool(pub and r.get('notice_date_only') and pub[:10]!=r['notice_date_only']),'not_verified_historical_receipt':True})
x={'state':'publication metadata only, not original/revision content proof or actual fills','register_sha256':sha(p.read_bytes()),'rows':out,'unique_codes':len(codes),'verified_codes':sum(rec.get(c,{}).get('state')=='publication_metadata_verified' for c in codes),'sources':{c:rec[c] for c in codes if c in rec}}
Path('delist_publication_qc.json').write_text(json.dumps(x,separators=(',',':'))+'\n')
print('rows',len(rows),'codes',len(codes),'verified',x['verified_codes'],'known',sum(r['publication_utc'] is not None for r in out),'after',[(r['symbol'],r['publication_utc'],r['cease_utc']) for r in out if r['state']=='published_after_cessation'],'date_mismatch',[(r['symbol'],r['publication_utc']) for r in out if r['notice_date_mismatch']])
