"""Retrospective BLS national CPI release-clock audit; metadata only, no price or CPI values.
Source: U.S. Bureau of Labor Statistics (BLS), public-domain text and statistics,
https://www.bls.gov/opub/copyright-information.htm. No historical receipt inference.
"""
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, re, time, calendar
ROOT='https://www.bls.gov'
INDEX=ROOT+'/bls/news-release/cpi.htm'
CURRENT=ROOT+'/news.release/cpi.nr0.htm'
LAPSE=ROOT+'/bls/2025-lapse-revised-release-dates.htm'
RIGHTS=ROOT+'/opub/copyright-information.htm'
TZ=ZoneInfo('America/New_York')
MONTHS='January February March April May June July August September October November December'
MONTH='(?:'+'|'.join(MONTHS.split())+')'
DAY='(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)'
DATE=rf'({DAY}), ({MONTH}) (\d{{1,2}}), (\d{{4}})'
TIME=r'(\d{1,2}):(\d{2})\s*([ap])\.m\.'
HEADER=re.compile(r'Transmission of material in this release is embargoed until\s*'+TIME+r'\s*\(ET\)\s*'+DATE, re.I)
FOLLOW=re.compile(r'(?:The )?Consumer Price Index(?: news release)? for ('+MONTH+r') (\d{4}) (?:is scheduled to be (?:released|published)|will be released) on '+DATE+r', at '+TIME+r'\s*\(ET\)',re.I)
REPORT=re.compile(r'CONSUMER PRICE INDEX\s*[-–—]\s*('+MONTH+r') (\d{4})', re.I)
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
    p=Text();p.feed(data.decode('utf-8',errors='strict'));return p
def parse_release(data,ref,url):
    s=parse_html(data).normalized()
    h=HEADER.search(s);report=REPORT.search(s)
    if not h or not report:raise ValueError('missing national embargo header or report period')
    if monthkey(*report.groups())!=ref:raise ValueError('report period mismatch')
    et,z=utc(*h.groups())
    archive=re.search(r'/cpi_(\d{8})\.htm$',url)
    if archive and datetime.fromisoformat(et).strftime('%m%d%Y')!=archive.group(1):raise ValueError('archive date mismatch')
    if datetime.fromisoformat(et).date().isoformat()[:7]<=ref:raise ValueError('embargo before end of reference month')
    matches=FOLLOW.findall(s);upcoming=[]
    for m,y,dow,mo,d,yr,hh,mm,ap in matches:
        ne,nz=utc(hh,mm,ap,dow,mo,d,yr)
        upcoming.append({'period':monthkey(m,y),'scheduled_et':ne,'scheduled_utc':nz})
    if len(upcoming)>1 and any(x!=upcoming[0] for x in upcoming):raise ValueError('multiple contradictory next slots')
    return {'period':ref,'status':'published_header_verified','embargo_et':et,'embargo_utc':z,'historical_actual_publication_at':None,'historical_receipt_at':None,'next_slot_in_release':upcoming[0] if upcoming else None}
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
        m=re.fullmatch(r'('+MONTH+r') (202[456]) Consumer Price Index',txt)
        if not m: continue
        ref=monthkey(*m.groups())
        if ref<'2024-12' or ref>'2026-11':continue
        if ref in out:raise ValueError('duplicate monthly index '+ref)
        out[ref]=urljoin(ROOT,href)
    if '2026-11' not in out:out['2026-11']=CURRENT
    return out
def validate(rows):
    expected=[f'{y}-{m:02d}' for y in (2025,2026) for m in range(1,13 if y==2025 else 12)]
    actual={r['period']:r for r in rows}
    if len(actual)!=len(rows) or set(actual)!=set(expected):raise ValueError('incomplete or duplicate roster')
    for r in rows:
        if r['period']=='2025-10':
            if r['status']!='canceled' or r.get('embargo_utc') or r.get('historical_actual_publication_at') or r.get('historical_receipt_at'):raise ValueError('canceled month assigned clock')
        elif r['status']=='published_header_verified':
            if r['historical_actual_publication_at'] is not None or r['historical_receipt_at'] is not None:raise ValueError('historical receipt must remain unknown')
            if not r.get('embargo_utc'):raise ValueError('missing header clock')
    return sorted(rows,key=lambda r:r['period'])
def main():
    idx,idxmeta=acquire(INDEX); links=enumerate_index(parse_html(idx))
    expected={f'{y}-{m:02d}' for y in (2025,2026) for m in range(1,13 if y==2025 else 12)}
    if set(links)!=expected-{'2025-10'}|{'2024-12'}:raise ValueError('unexpected archive roster')
    lapse,lapmeta=acquire(LAPSE)
    lp=parse_html(lapse).normalized()
    if 'October 2025' not in lp or 'Canceled' not in lp:raise ValueError('missing official cancellation source')
    rows=[]
    for ref,url in sorted(links.items()):
        try:
            data,meta=acquire(url);r=parse_release(data,ref,url);r['source_receipt']=meta
        except Exception as e:r={'period':ref,'status':'unverified','source_url':url,'reason':str(e)}
        rows.append(r);print(ref,r['status'],r.get('embargo_utc'),r.get('next_slot_in_release'),flush=True);time.sleep(.6)
    # Original versus officially revised dates: explicit source table confirmation; no guessed October timestamp.
    if not re.search(r'Consumer Price Index\s+October 2025\s+Thursday, November 13, 2025\s+Canceled',lp):raise ValueError('October cancellation not confirmed')
    if not re.search(r'Consumer Price Index\s+November 2025\s+Wednesday, December 10, 2025\s+Thursday, December 18, 2025\s+8:30 AM ET',lp,re.I):raise ValueError('November delay not confirmed')
    rows.append({'period':'2025-10','status':'canceled','original_scheduled_date_et':'2025-11-13','original_scheduled_clock_et':None,'embargo_et':None,'embargo_utc':None,'historical_actual_publication_at':None,'historical_receipt_at':None,'source_receipt':lapmeta,'next_slot_in_release':None})
    reports={r['period']:r for r in rows}
    for r in rows:
        if r['period']=='2024-12':continue
        k=r['period']; preceding=[]
        for a in rows:
            if (a.get('next_slot_in_release') or {}).get('period')==k:preceding.append({'prior_report':a['period'],'prior_report_source':a.get('source_receipt',{}).get('url'),**a['next_slot_in_release']})
        r['prior_release_announcements']=preceding
        if k=='2025-11':
            r['original_scheduled_date_et']='2025-12-10';r['revised_scheduled_et']='2025-12-18T08:30:00-05:00';r['revised_schedule_source']=LAPSE
            r['headline_mom_interval_months']=2;r['one_month_headline_eligible']=False
        elif k=='2025-10':r['one_month_headline_eligible']=False
        else:r['one_month_headline_eligible']=None # clock-only audit deliberately does not parse numerical release or verify input coverage
        if r['status']=='published_header_verified' and preceding:
            r['header_minus_prior_announcement_seconds']=(datetime.fromisoformat(r['embargo_utc'])-datetime.fromisoformat(preceding[-1]['scheduled_utc'])).total_seconds()
        else:r['header_minus_prior_announcement_seconds']=None
    results=validate([r for r in rows if r['period']!='2024-12'])
    output={'scope':'2025-01 through 2026-11 reference months','index':idxmeta,'lapse_notice':lapmeta,'rights':RIGHTS,'baseline_prior_report':reports['2024-12'],'rows':results,'note':'Archived national headers establish official document embargo clock, not real-time receipt or original website publication timestamp. Archived release is not proven unchanged original vintage. No surprise calculation, consensus, prices or trades. November 2025 headline change is two months; no one-month comparison. The October 2025 national release was canceled. Some nonsurvey subseries exist but not substitute national headline. Prior announcements are not contemporaneous observations unless separately archived.', 'generated_utc':datetime.now(timezone.utc).isoformat()}
    Path('cpi_release_clock_result.json').write_text(json.dumps(output,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':main()
