"""Build draft identity edge / segment constraints from reviewed event register.
No final eligibility or rankings. Missing first listings remain unknown.
Semantic extraction only supplies candidate clock matches for peer inspection.
"""
import json,hashlib,datetime as dt
from decimal import Decimal
from pathlib import Path
read=lambda p:json.loads(Path(p).read_text())
w=read('identity_mapping_work_queue.json');sem=read('identity_semantic_extract.json');rev=read('identity_revision_semantics.json');schedule=read('identity_schedule_revision_qc.json')
revision={r['article_code']:r['edits'] for r in rev['rows']}
supp={i:r for i,r in [(p['identity_row'],p) for p in schedule['policies']]}
def time(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
def factstamp(s):return time(s).strftime('%Y-%m-%dT%H:%M:%S')
def source_candidates(e,b):
 ret=[]
 for r in e['sources']:
  c=r.get('article_code');a=sem.get(c,{});p=w['sources'].get(c,{})
  if a.get('state')=='parsed' and a.get('same_body_sha') and factstamp(b['notice_utc']) in a.get('dates',[]):
   ret.append({'article_code':c,'publication_utc':p['publication_utc'],'match':'literal time token; spot-role semantic review needed','amendments':revision.get(c,[])})
 extras={(28,'EPXUSDT','resume'):('eps_delay','revised opening on May23 stated by official postponement notice'),(38,'BNXUSDT','resume'):('bnx_revision','early opening on Feb22 stated in official revision')}
 k=(e['identity_row'],b['symbol'],b['kind'])
 if k in extras:
  code,why=extras[k];p=schedule['publications'][code];ret.append({'article_code':p['article_code'],'publication_utc':p['publication_utc'],'match':why,'amendments':[]})
 direct={(33,'GTOUSDT','cease'):'f88299165488493cba3e53208c19080d',(33,'GFTUSDT','resume'):'fe93095a80944d31b42fa7eb2afdb12c'}
 if k in direct:
  c=direct[k];p=w['sources'][c];a=sem[c]
  if factstamp(b['notice_utc']) in a.get('dates',[]):ret.append({'article_code':c,'publication_utc':p['publication_utc'],'match':'USDT-specific original removal/addition notice; no BUSD bridge','amendments':revision.get(c,[])})
 return sorted(ret,key=lambda a:a['publication_utc'])
def ratio_parts(e):
 a,b=e['ratio_candidate']['old'],e['ratio_candidate']['new']
 explicit={2:(1,1),3:(1000,1),45:(1000,1),46:(1,1),58:(1,1),59:(1,1),60:(1,1)}
 if a is None or b is None:a,b=explicit.get(e['identity_row'],(None,None))
 return [str(a),str(b)] if a is not None else None
def ratio_candidates(e,ratio):
 if ratio is None:return []
 a,b=e['symbols'][0][:-4],e['symbols'][-1][:-4]
 if a==b:return [] # same ticker needs old/new semantic direction
 expected=Decimal(ratio[1])/Decimal(ratio[0]);res=[]
 for r in e['sources']:
  c=r.get('article_code');v=sem.get(c,{});p=w['sources'].get(c,{})
  for x,y,z,k in v.get('ratio_candidates',[]):
   try:
    xn,zn=Decimal(x.replace(',','')),Decimal(z.replace(',',''))
    if xn<=0 or zn<=0:continue
    match=(y==a and k==b and zn/xn==expected) or (y==b and k==a and xn/zn==expected)
    if match:res.append({'article_code':c,'publication_utc':p['publication_utc'],'literal_unit_values':[x,y,z,k],'amendments':revision.get(c,[])})
   except Exception:continue
 return res
# Create symbolic event ordering, not inferred listings.
def earliest(e):
 return min((time(b['notice_utc']) for b in e['boundary_checks']),default=dt.datetime.max.replace(tzinfo=dt.timezone.utc))
segments={};active={};edges=[];eventrows=[]
def old_segment(sym):
 if sym not in active:
  k=sym+'@preexisting_unknown_start';segments[k]={'segment_id':k,'symbol':sym,'from_utc':None,'until_utc':None,'review_state':'draft','known_at':None,'reason':'first listing / class source must be reviewed'};active[sym]=k
 return active[sym]
def close(sym,t):
 k=old_segment(sym);assert segments[k]['until_utc'] is None, 'already closed';segments[k]['until_utc']=t;del active[sym];return k
def new_segment(sym,t):
 assert sym not in active,'overlapping explicit event segment'
 k=sym+'@'+t; assert k not in segments
 segments[k]={'segment_id':k,'symbol':sym,'from_utc':t,'until_utc':None,'review_state':'draft','known_at':None,'reason':'event opening candidate; class/listing and source-known fields must be reviewed'};active[sym]=k;return k
for e in sorted(w['events'],key=lambda e:(earliest(e),e['identity_row'])):
 i=e['identity_row'];r=ratio_parts(e);bs=e['boundary_checks'];prev=[];nxt=[]
 # Event 9 is a reused ticker and no exact original cessation notice.
 if i==9:
  k=old_segment('LUNAUSDT');segments[k]['last_positive_bar_start_candidate']='2022-05-13T00:35:00Z';segments[k]['until_utc']=None;segments[k]['end_unknown']=True;del active['LUNAUSDT'];prev.append(k)
  nxt.append(new_segment('LUNAUSDT','2022-05-31T06:00:00Z'))
  nxt.append(new_segment('LUNCUSDT','2022-09-09T08:00:00Z'))
 else:
  for b in bs:
   if b['kind']=='cease':
    k=close(b['symbol'],b['notice_utc']);prev.append(k)
    if b['contradicting_bars']:segments[k]['quarantine']='archive activity contradicts announced cessation'
   elif b['kind']=='resume':
    # use verified first positive start only as activity bound, not exchange activation proof
    actual=time(b['first_positive']).isoformat().replace('+00:00','Z') if b['first_positive'] else b['notice_utc']
    k=new_segment(b['symbol'],actual);nxt.append(k)
    if actual!=b['notice_utc']:segments[k]['quarantine']='first positive differs from announced opening'
 if e['kind_candidate']=='absorption_no_join':
  nxt=[old_segment(e['symbols'][-1])]
 if e['kind_candidate'] in ('fixed_conversion','same_token_pair_relist','fork_or_multi_in_reset','absorption_no_join'):
  for a in prev:
   for b in nxt:
    edges.append({'identity_row':i,'from_segment':a,'to_segment':b,'kind_candidate':e['kind_candidate'],'activation_utc_candidate':segments[b]['from_utc'] if e['kind_candidate']!='absorption_no_join' else min(x['notice_utc'] for x in bs),'ratio_candidate':r,'known_at':None,'review_state':'draft','source_semantics_verified':False})
 eventrows.append({'identity_row':i,'kind_candidate':e['kind_candidate'],'symbols':e['symbols'],'from_segments':prev,'to_segments':nxt,'ratio_candidate':r,'ratio_literal_candidates':ratio_candidates(e,r),'boundary_source_time_candidates':[{'symbol':b['symbol'],'kind':b['kind'],'notice_utc':b['notice_utc'],'source_candidates':source_candidates(e,b)} for b in bs],'revision_schedule_evidence':supp.get(i),'coverage_flags':e['coverage_flags'],'known_at':None,'review_state':'draft','note':'literal matches not semantic proof; source-known fields intentionally unknown until exact join claim reviewed'})
out={'state':'symbolic edge/segment constraints, drafts only; not rank inputs, no returns or lifecycle approval','segments':list(segments.values()),'edges':edges,'events':eventrows}
Path('candidate_identity_edges.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
print('segments',len(segments),'edges',len(edges),'events',len(eventrows),'ratio literal matches',sum(bool(r['ratio_literal_candidates']) for r in eventrows),'boundary candidate coverage',sum(bool(b['source_candidates']) for e in eventrows for b in e['boundary_source_time_candidates']),'/',sum(len(e['boundary_source_time_candidates']) for e in eventrows))
