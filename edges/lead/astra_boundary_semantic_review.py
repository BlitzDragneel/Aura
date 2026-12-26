"""Draft role-specific current-source evidence. Do not infer historical vintage.
Output only factual extracted metadata; transient body text is not persisted.
"""
import json, re, urllib.request, datetime as dt, concurrent.futures as cf, hashlib
from pathlib import Path
from identity_publication_qc import parse
from identity_semantic_extract import body_text
def read(p):return json.loads(Path(p).read_text())
def stamp(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
g=read('candidate_identity_edges.json')
rq=read('full_fixed_ratio_review.json');ratios={x['identity_row']:x for x in rq['different_ticker_rows']+rq['same_ticker_rows']}
pub=read('identity_publication_cache.json');schedule=read('identity_schedule_revision_qc.json')['publications']
for e in schedule.values():pub[e['article_code']]=e
w=read('identity_mapping_work_queue.json')['sources'];pub.update(w)
# Where several candidate notices exist prefer original exact ratio notice
# except the fork cessation where the source is a specific separate notice.
selections=[]
for e in g['events']:
 for b in e['boundary_source_time_candidates']:
  rr=ratios.get(e['identity_row'],{});preferred=rr.get('source','').split('/')[-1]
  candidates={c['article_code']:c for c in b['source_candidates']}
  chosen=preferred if preferred in candidates else min(candidates,key=lambda k:candidates[k]['publication_utc'])
  selections.append({'identity_row':e['identity_row'],'symbol':b['symbol'],'role':b['kind'],'notice_utc':b['notice_utc'],'selected_source':chosen,'other_candidates':sorted(set(candidates)-{chosen}),'candidate':candidates[chosen]})
def get(code):
 url='https://www.binance.com/bapi/composite/v1/public/cms/article/detail/query?articleCode='+code
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'}),timeout=18) as r:b=r.read()
  a=parse(b,code);t=body_text(json.loads(b)['data']['body']);expected=pub.get(code,{});match=(a['body_sha256']==expected.get('body_sha256') and a['publication_utc']==expected.get('publication_utc'))
  return a,t,match
 except Exception as e:return {'state':'unknown','error':str(e)[:120]},'',False
DATE=re.compile(r'\b(20\d\d)[\-/](\d{1,2})[\-/](\d{1,2})[ T]+(\d{1,2}):(\d\d)(?::(\d\d))?\s*(AM|PM)?',re.I)
def parsed(m):
 y,mo,d,h,mi,ss,ap=m.groups();h=int(h);h=(h%12+(12 if ap.upper()=='PM' else 0)) if ap else h
 return f'{y}-{int(mo):02}-{int(d):02}T{h:02}:{mi}:{ss or "00"}'
def lines(t,target):
 t=re.sub(r'\s+',' ',t);out=[]
 for m in DATE.finditer(t):
  if parsed(m)!=target:continue
  # one enclosing clause from punctuation and bounded context; no prose saved.
  lo=max(0,m.start()-420);hi=min(len(t),m.end()+420)
  out.append(t[lo:hi])
 return out
if __name__=='__main__':
 codes=sorted(set(s['selected_source'] for s in selections))
 with cf.ThreadPoolExecutor(max_workers=4) as p:a=dict(zip(codes,p.map(get,codes)))
 out=[]
 for s in selections:
  c=s['selected_source'];m,t,match=a[c];z=lines(t,stamp(s['notice_utc']).strftime('%Y-%m-%dT%H:%M:%S'))
  # metadata only; explicitly do not assert semantics from a literal
  out.append({**s,'source_metadata':{k:m.get(k) for k in ('publication_utc','body_sha256','title')},'body_and_publication_match_prior':match,'matching_context_count':len(z),'semantic_review':'pending_manual','known_at':None,'mapping_approved':False})
  print(f'{s["identity_row"]} {s["symbol"]} {s["role"]} {c} match={match} contexts={len(z)}')
  for v in z:print('  '+v[:840])
 Path('boundary_semantic_review_draft.json').write_text(json.dumps(out,indent=2)+'\n')
