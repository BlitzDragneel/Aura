"""Pre-score identity-aware monthly 5m request seed under peer class rulings.
Not a final member/rank list: complete candidate inventory kept locally for expansion.
"""
from archive_identity_day_inventory import *
import calendar
def run():
 cat=load('catalog_manifest.json');g=load('candidate_identity_edges_terra_overlay.json');cls=load('asset_dispositions_peer_20261226.json')['dispositions'];by,roots=index(g)
 through=load('acquisition_checkpoint.json')['contiguous_complete_through']
 raw=collections.defaultdict(list);available=collections.defaultdict(set);block=[]
 for s,files in cat.items():
  for file in files:
   m=re.search(r'(\d{4}-\d{2})\.zip$',file['key']).group(1)
   if not '2017-10'<=m<=through:continue
   if cls[s[:-4]]['status']=='exclude':continue
   available[m].add(s)
   p=Path('daily')/f'{s}-{m}.json'
   if not p.exists():raise ValueError('complete month missing archive')
   j=load(p);assert j['key']==file['key']
   for d,v,n in j['rows']:
    q=Decimal(v)
    if n==0:assert q==0;continue
    assert n>0 and q>0
    if s=='VENUSDT' and d=='2018-10-19':continue
    day=date.fromisoformat(d);ident=mapday(s,day,by,roots)
    if ident is None:block.append((s,d));continue
    raw[(ident,day)].append((s,q))
 monthly=collections.defaultdict(list)
 for (i,d),rs in raw.items():
  if len(rs)>1 and not ({s for s,_ in rs}=={'BCHABCUSDT','BCHUSDT'} and d.isoformat()=='2019-11-28' and len(rs)==2):block.append((i,d.isoformat()));continue
  monthly[i].append((d,sum(v for _,v in rs)))
 if block:raise ValueError('unresolved daily mapping '+repr(block[:5]))
 req=[];inv=[];summary=[]
 for m,syms in sorted(available.items()):
  if m<'2018-01':continue
  d=date.fromisoformat(m+'-01');last=d.replace(day=calendar.monthrange(d.year,d.month)[1]);lo=d-timedelta(days=90)
  possible=collections.defaultdict(set)
  for s in syms:
   if s not in by:possible['single:'+s].add(s);continue
   for x in by[s]:
    if (not x['from_utc'] or x['from_utc'][:10]<=last.isoformat()) and (not x['until_utc'] or x['until_utc'][:10]>=d.isoformat()):
     possible[roots[x['segment_id']]].add(s)
  cs=[]
  for i,ss in possible.items():
   hist=[v for day,v in monthly.get(i,[]) if lo<=day<d]
   if len(hist)<30:continue
   cs.append((sum(hist,Decimal(0)),i,sorted(ss),len(hist)))
  cs.sort(key=lambda z:(-z[0],z[1]))
  eligible=cs[:60]
  # Keep ties at the transport threshold; no alpha rank claim.
  if len(cs)>60:eligible=[x for x in cs if x[0]>=cs[59][0]]
  chosen={s for q,i,ss,n in eligible for s in ss}
  for s in sorted(chosen):req.append({'symbol':s,'month':m})
  inv.append({'month':m,'candidate_identities':[{'draft_root':i,'possible_pairs':ss,'prior_positive_days':n,'prior_quote_turnover':str(q)} for q,i,ss,n in cs]})
  summary.append({'month':m,'candidate_identities':len(cs),'seed_identity_count':len(eligible),'seed_pair_requests':len(chosen)})
 obj={'state':'reviewed_metadata_request_only','scope':'peer class overlay + provisional top60 identity roots by prior90 turnover and >=30 days, all possible archived pairs in month, includes ties. Transport seed only; expand after boundary checks and final identity review. Not actual rank or score.','through':through,'catalog_sha256':digest('catalog_manifest.json'),'class_overlay_sha256':digest('asset_dispositions_peer_20261226.json'),'graph_sha256':digest('candidate_identity_edges_terra_overlay.json'),'requests':req}
 p=Path('identity_monthly_seed_'+through+'.json');p.write_text(json.dumps(obj,indent=2)+'\n')
 q=Path('identity_monthly_candidate_inventory_'+through+'.json');q.write_text(json.dumps({'state':'draft pre-boundary candidate inventory local only','months':inv},separators=(',',':'))+'\n')
 out={'state':'pre-score acquisition seed only','through':through,'manifest_sha256':digest(p),'candidate_inventory_sha256':digest(q),'seed_pair_requests':len(req),'all_candidate_identities_across_months':sum(m['candidate_identities'] for m in summary),'months':summary}
 Path('identity_monthly_seed_summary_'+through+'.json').write_text(json.dumps(out,indent=2)+'\n')
 print({k:v for k,v in out.items() if k!='months'})
if __name__=='__main__':run()
