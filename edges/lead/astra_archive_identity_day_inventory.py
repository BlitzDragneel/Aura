"""Pre-score, archive-only provisional identity day inventory.
Apply peer class decisions and fixed/relist continuity candidates; retain unresolved
outside-boundary positives as blockers. No return or final membership.
"""
from pathlib import Path
from datetime import date,timedelta
from decimal import Decimal
import json,hashlib,collections,re
def load(p):return json.loads(Path(p).read_text())
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def index(g):
 seg={s['segment_id']:s for s in g['segments']};by=collections.defaultdict(list)
 for k,s in seg.items():by[s['symbol']].append(s)
 parents={}
 for e in g['edges']:
  if e['kind_candidate'] in ('fixed_conversion','same_token_pair_relist'):
   a,b=e['from_segment'],e['to_segment']
   if b in parents:raise ValueError('multiple carry parents')
   parents[b]=a
 def root(k):
  seen=set()
  while k in parents:
   if k in seen:raise ValueError('cycle')
   seen.add(k);k=parents[k]
  return k
 return by,{k:root(k) for k in seg}
def mapday(sym,day,by,roots):
 if sym not in by:return 'single:'+sym
 ds=day.isoformat()
 hits=[s for s in by[sym] if (not s['from_utc'] or s['from_utc'][:10]<=ds) and (not s['until_utc'] or s['until_utc'][:10]>=ds)]
 if len(hits)!=1:return None
 return roots[hits[0]['segment_id']]
def inventory():
 cat=load('catalog_manifest.json');g=load('candidate_identity_edges_terra_overlay.json');cls=load('asset_dispositions_peer_20261226.json')['dispositions']
 # Peer approved explicit historical exception; all other unexplained records fail closed.
 by,roots=index(g);checkpoint=load('acquisition_checkpoint.json');through=checkpoint['contiguous_complete_through']
 monthly=collections.defaultdict(list);raw=collections.defaultdict(list);missing=[];block=[];zero=0;ven=0
 for s,files in cat.items():
  for file in files:
   m=re.search(r'(\d{4}-\d{2})\.zip$',file['key']).group(1)
   if not '2017-10'<=m<=through:continue
   p=Path('daily')/f'{s}-{m}.json'
   if not p.exists():missing.append(file['key']);continue
   j=load(p);assert j['key']==file['key']
   if cls[s[:-4]]['status']=='exclude':continue
   for d,v,n in j['rows']:
    dt=date.fromisoformat(d);q=Decimal(v)
    if n==0:assert q==0;zero+=1;continue
    assert n>0 and q>0
    if s=='VENUSDT' and d=='2018-10-19':ven+=1;continue
    ident=mapday(s,dt,by,roots)
    if ident is None:block.append({'symbol':s,'day':d,'archive_sha256':j['sha256'],'reason':'positive outside draft identity interval or multiple matching intervals'});continue
    raw[(ident,dt)].append((s,q,n,j['sha256']))
 # Require explicit proof for any overlapping aliases on same day; known BCH Nov28 only.
 identity_days={};alias=0
 for (ident,dt),rows in raw.items():
  if len(rows)>1:
   symbols={r[0] for r in rows}
   if not (symbols=={'BCHABCUSDT','BCHUSDT'} and dt.isoformat()=='2019-11-28' and len(rows)==2):
    block.append({'identity':ident,'day':dt.isoformat(),'symbols':sorted(symbols),'reason':'multiple alias day lacks explicit nonoverlap proof'});continue
   alias+=1
  identity_days[(ident,dt)]=(sum((r[1] for r in rows),Decimal(0)),sum(r[2] for r in rows))
 for (i,d),(v,n) in identity_days.items():monthly[i].append((d,v,n))
 # Produce no ranks or actual member list. Count draft candidate identities and unknown-day blockers by window.
 diagnostics=[]
 for m in sorted({re.search(r'(\d{4}-\d{2})\.zip$',x['key']).group(1) for files in cat.values() for x in files if '2018-01'<=re.search(r'(\d{4}-\d{2})\.zip$',x['key']).group(1)<=through}):
  d=date.fromisoformat(m+'-01');lo=d-timedelta(days=90)
  counts={i:sum(lo<=x[0]<d for x in rows) for i,rows in monthly.items()}
  diagnostics.append({'month':m,'draft_identity_count_min_30_prior_days':sum(n>=30 for n in counts.values()),'unmapped_prior_positive_rows':sum(lo<=date.fromisoformat(x['day'])<d for x in block)})
 out={'state':'draft archive identity mapping coverage only, not ranking or score','catalog_sha':digest('catalog_manifest.json'),'class_overlay_sha':digest('asset_dispositions_peer_20261226.json'),'draft_graph_sha':digest('candidate_identity_edges_terra_overlay.json'),'through':through,'missing_expected_daily_archives':len(missing),'positive_day_mappings':len(identity_days),'distinct_draft_identities':len(monthly),'ignored_peer_ven_exception_rows':ven,'positive_alias_days_with_prior_explicit_nonoverlap_proof':alias,'zero_trade_rows_skipped':zero,'blockers':block,'month_coverage':diagnostics,'notes':'Only fixed and relist candidates join; forks and absorptions do not. Label is draft root, not final month symbol. Use archive-specific positive activity, not listing notice as first-pair gate. Graph source/activation and prior credit policy still require review. No ranking or return scoring.'}
 Path('archive_identity_day_inventory.json').write_text(json.dumps(out,indent=2)+'\n')
 print({k:v for k,v in out.items() if k not in ('month_coverage','blockers')});print('blockers',len(block),block[:12])
if __name__=='__main__':inventory()
