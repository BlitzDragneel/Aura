"""BLS Employment Situation document clocks and availability metadata only."""
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, re, time, calendar
ROOT='https://www.bls.gov'
INDEX=ROOT+'/bls/news-release/empsit.htm'
CURRENT=ROOT+'/news.release/empsit.nr0.htm'
LAPSE=ROOT+'/bls/2025-lapse-revised-release-dates.htm'
RIGHTS=ROOT+'/opub/copyright-information.htm'
TZ=ZoneInfo('America/New_York')
MONTHS='January February March April May June July August September October November December'
MONTH='(?:'+'|'.join(MONTHS.split())+')'
DAY='(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)'
DATE=rf'({DAY}), ({MONTH}) (\d{{1,2}}), (\d{{4}})'
TIME=r'(\d{1,2}):(\d{2})\s*([ap])\.m\.'
def monthkey(m,y):return f'{y}-{MONTHS.split().index(m.title())+1:02d}'
def utc(hh,mm,ap,day,m,d,y):
    hh=int(hh); mm=int(mm)
    if not 1<=hh<=12 or not 0<=mm<60:raise ValueError('bad clock')
    a=datetime(int(y),MONTHS.split().index(m.title())+1,int(d),hh%12+(12 if ap.lower()=='p' else 0),mm,tzinfo=TZ)
    if calendar.day_name[a.weekday()]!=day.title():raise ValueError('weekday mismatch')
    return a.isoformat(),a.astimezone(timezone.utc).isoformat()
class Text(HTMLParser):
    def __init__(self):
        super().__init__();self.parts=[];self.links=[];self.href=None;self.a_text=[]
    def handle_starttag(self,tag,attrs):
        if tag=='a':self.href=dict(attrs).get('href');self.a_text=[]
    def handle_endtag(self,tag):
        if tag=='a' and self.href:
            self.links.append((self.href,' '.join(''.join(self.a_text).split())));self.href=None
    def handle_data(self,d):
        self.parts.append(d)
        if self.href:self.a_text.append(d)
    def normalized(self):return ' '.join(' '.join(self.parts).split())
def parse_html(data):
    p=Text()
    try: decoded=data.decode('utf-8',errors='strict');p.decode_mode='utf-8'
    except UnicodeDecodeError: decoded=data.decode('cp1252',errors='replace');p.decode_mode='cp1252_fallback'
    p.feed(decoded);return p

HEADER=re.compile(r'Transmission of material in this (?:news )?release is embargoed until\s*(?:USDL-\d{2}-\d+\s*)?'+TIME+r'\s*\(ET\)\s*'+DATE,re.I)
REPORT=re.compile(r'THE EMPLOYMENT SITUATION\s*[-–—]+\s*('+MONTH+r') (\d{4})',re.I)
FOLLOW=re.compile(r'(?:The )?Employment Situation(?: news release)? for ('+MONTH+r')(?: (\d{4}))? (?:is scheduled to be (?:released|published)|will be (?:released|published)) on '+DATE+r', at '+TIME+r'\s*\(ET\)',re.I)
REV=ROOT+'/web/empsit/cesnaicsrev.htm'
EXPECTED={f'{y}-{m:02d}' for y in (2025,2026) for m in range(1,13 if y==2025 else 12)}
SHIFTS={'2025-09':('2025-10-03','2025-11-20'),'2025-10':('2025-11-07',None),'2025-11':('2025-12-05','2025-12-16'),'2026-01':('2026-02-06','2026-02-11')}
def parse_release(data,ref,url):
    doc=parse_html(data);s=doc.normalized()
    h=HEADER.search(s);report=REPORT.search(s)
    if not h or not report:raise ValueError('missing national header or report period')
    if monthkey(*report.groups())!=ref:raise ValueError('reference mismatch')
    et,z=utc(*h.groups())
    archive=re.search(r'/empsit_(\d{8})\.htm$',url)
    if archive and datetime.fromisoformat(et).strftime('%m%d%Y')!=archive.group(1):raise ValueError('archive date mismatch')
    if et[:7]<=ref:raise ValueError('header before end of reference month')
    upcoming=[]
    for m,y,dow,mo,d,yr,hh,mm,ap in FOLLOW.findall(s):
        ne,nz=utc(hh,mm,ap,dow,mo,d,yr)
        year=int(yr)-(MONTHS.split().index(m.title())>=MONTHS.split().index(mo.title()))
        k=monthkey(m,y or str(year))
        if k<=ref or ne<=et:raise ValueError('next slot not later')
        upcoming.append({'period':k,'scheduled_et':ne,'scheduled_utc':nz})
    if len(upcoming)>1 and any(x!=upcoming[0] for x in upcoming):raise ValueError('contradictory next slots')
    return {'period':ref,'decode_mode':doc.decode_mode,'status':'published_header_verified','embargo_et':et,'embargo_utc':z,'historical_actual_publication_at':None,'historical_receipt_at':None,'next_slot_in_release':upcoming[0] if upcoming else None}
def acquire(url, max_bytes=5_000_000):
    started=datetime.now(timezone.utc).isoformat()
    with urlopen(url,timeout=25) as r:
        data=r.read(max_bytes+1)
        if len(data)>max_bytes:raise ValueError('response exceeds size limit')
        if r.status!=200:raise ValueError('HTTP status '+str(r.status))
        final=r.geturl()
    if not final.startswith(ROOT+'/'):raise ValueError('unexpected redirect')
    return data,{'url':url,'final_url':final,'source':'U.S. Bureau of Labor Statistics','sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'request_utc':started,'retrieved_utc':datetime.now(timezone.utc).isoformat()}

def enumerate_index(p):
    out={}
    for href,txt in p.links:
        m=re.fullmatch(r'('+MONTH+r') (202[456]) Employment Situation',txt)
        if not m:continue
        ref=monthkey(*m.groups())
        if ref not in EXPECTED|{'2024-12'}:continue
        if ref in out:raise ValueError('duplicate index '+ref)
        if not re.fullmatch(r'/news.release/archives/empsit_\d{8}\.htm',href):raise ValueError('unexpected link '+href)
        out[ref]=urljoin(ROOT,href)
    if set(out)!=EXPECTED-{'2025-10'}|{'2024-12'}:raise ValueError('unexpected archive roster')
    return out
def reconcile(rows,lapse_text,revision_text):
    lookup={r['period']:r for r in rows}
    if len(rows)!=len(lookup) or set(lookup)!=EXPECTED-{'2025-10'}|{'2024-12'}:raise ValueError('bad report roster')
    # Validate specific official lapse table row, not unrelated cancellation text.
    def label(k):return MONTHS.split()[int(k[5:])-1]+' '+k[:4]
    def date_label(k):
        dt=datetime.fromisoformat(k)
        return dt.strftime('%A, %B ')+str(dt.day)+dt.strftime(', %Y')
    for k,(old,new) in SHIFTS.items():
        pat='Employment Situation '+label(k)+' '+date_label(old)+' '+(date_label(new)+' 8:30 AM ET' if new else 'Canceled')
        if pat not in lapse_text:raise ValueError('lapse source mismatch '+k)
        if new and lookup[k].get('embargo_et','')[:10]!=new:raise ValueError('revised clock mismatch '+k)
    if not ('Establishment survey data from the Current Employment Statistics survey for October 2025' in lapse_text and 'were published with the November 2025 data' in lapse_text and 'will not be collected retroactively' in lapse_text):raise ValueError('October series coverage unverified')
    if not ('Data unavailable due to the 2025 lapse in appropriations' in revision_text and 'Initial release of October estimates due to the 2025 lapse in appropriations' in revision_text):raise ValueError('revision metadata notes absent')
    n=lookup['2025-11'];n['household_change_interval_months']=2;n['household_monthly_change_eligible']=False;n['payroll_publication_reference_months']=['2025-10','2025-11'];n['special_collection_and_revision_context']=True
    lookup['2025-10']={'period':'2025-10','status':'canceled','embargo_et':None,'embargo_utc':None,'historical_actual_publication_at':None,'historical_receipt_at':None,'next_slot_in_release':None,'household_survey':'not_collected_no_retroactive_collection','payroll_first_publication_report':'2025-11','payroll_first_publication_document_embargo_utc':n['embargo_utc'],'payroll_actual_historical_receipt_at':None,'household_monthly_change_eligible':False}
    for k,r in lookup.items():
        announcements=[{'prior_report':a['period'],**a['next_slot_in_release']} for a in rows if (a.get('next_slot_in_release') or {}).get('period')==k]
        r['prior_report_next_slot']=announcements
        if r['status']=='published_header_verified' and announcements:
            r['document_minus_prior_slot_seconds']=(datetime.fromisoformat(r['embargo_utc'])-datetime.fromisoformat(announcements[-1]['scheduled_utc'])).total_seconds()
        else:r['document_minus_prior_slot_seconds']=None
        if k in SHIFTS:r['original_schedule_et_date'],r['revised_schedule_et_date']=SHIFTS[k]
        r['historical_actual_publication_at']=None;r['historical_receipt_at']=None;r['archive_original_vintage_verified']=False;r['automatic_trade_eligible']=False
    return [lookup[k] for k in sorted(EXPECTED)]
def main():
    idx,idxmeta=acquire(INDEX);links=enumerate_index(parse_html(idx))
    lapse,lapsemeta=acquire(LAPSE); lt=parse_html(lapse).normalized()
    rev,revmeta=acquire(REV);rt=parse_html(rev).normalized()
    rows=[]
    for k,u in sorted(links.items()):
        data,meta=acquire(u);r=parse_release(data,k,u);r['source_receipt']=meta;rows.append(r);print(k,r['embargo_utc'],r['next_slot_in_release'],flush=True);time.sleep(.6)
    result=reconcile(rows,lt,rt)
    output={'scope':'Jan2025-Nov2026 reference months; Dec2024 prior-report baseline','attribution':'U.S. Bureau of Labor Statistics','index':idxmeta,'lapse_notice':lapsemeta,'revision_table_metadata':revmeta,'rights':RIGHTS,'baseline':rows[0],'rows':result,'notes':['Official national document embargo clock is not historical website receipt/publication or first-vintage proof.','October 2025 separate payroll and household availability; November household comparisons cover two months.','Revision table notes distinguish unavailable and delayed first publication. Estimate sequence must follow actual release chronology and source-specific first/second/third labels; not assumed from reference-month offset. No numerical estimates or revisions retained.','No consensus, price, trading rule or score. All automatic trading gates false.'],'generated_utc':datetime.now(timezone.utc).isoformat()}
    Path('employment_release_clock_result.json').write_text(json.dumps(output,indent=2)+'\n')
if __name__=='__main__':main()
