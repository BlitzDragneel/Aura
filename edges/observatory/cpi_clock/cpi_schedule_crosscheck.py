"""Cross-check archived release header clock vs latest revised BLS annual schedule.
BLS sources are public domain, attribution requested: U.S. Bureau of Labor Statistics.
Historical actual receipt and original website publication timestamp remain unknown.
"""
from cpi_release_clock import *
SCHED=re.compile(DATE+r'\s+(\d{1,2}):(\d{2})\s*([AP])M\s+Consumer Price Index for ('+MONTH+r') (\d{4})',re.I)
FAQ=ROOT+'/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm'
def parse_schedule(data):
    rows={}
    for day,m,d,y,hh,mm,ap,rmonth,ryear in SCHED.findall(parse_html(data).normalized()):
        k=monthkey(rmonth,ryear)
        if k in rows:raise ValueError('duplicate schedule period '+k)
        et,z=utc(hh,mm,ap,day,m,d,y)
        rows[k]={'latest_schedule_et':et,'latest_schedule_utc':z}
    return rows
def crosscheck(result,schedules,faq_meta,lapse_meta):
    rows=result['rows']
    for r in rows:
        period=r['period'];sched=schedules.get(period)
        r['latest_revised_schedule']=sched
        r['automatic_trade_eligible']=False
        if r['status']=='canceled':
            if sched is not None:raise ValueError('canceled release still on current schedule')
            r['header_current_schedule_match']=None;continue
        if r['status']!='published_header_verified' or sched is None:
            r['header_current_schedule_match']=None;continue
        r['header_current_schedule_match']=(r['embargo_utc']==sched['latest_schedule_utc'])
        if period in ['2025-09','2026-01']:
            if period=='2025-09':
                r['official_published_date_et']='2025-10-24';r['official_published_date_source']=faq_meta['url'];r['original_schedule_source']=r['prior_release_announcements'][0]['prior_report_source']
            else:
                r['official_revised_schedule_source']=lapse_meta['url'];r['original_schedule_source']=r['prior_release_announcements'][0]['prior_report_source']
        elif period=='2025-11':
            r['official_published_date_et']='2025-12-18';r['official_published_date_source']=lapse_meta['url']
    states={r['status'] for r in rows}
    if states!={'canceled','published_header_verified'}:raise ValueError('unverified release remains')
    published=[r for r in rows if r['status']=='published_header_verified']
    if len(published)!=22 or any(r['header_current_schedule_match'] is not True for r in published):raise ValueError('header/current schedule mismatch')
    original_changes=[{'period':r['period'],'old':r['prior_release_announcements'][0]['scheduled_utc'],'new':r['embargo_utc'],'delay_seconds':r['header_minus_prior_announcement_seconds']} for r in published if r['header_minus_prior_announcement_seconds'] not in (None,0)]
    nov=next(r for r in rows if r['period']=='2025-11')
    original_changes.append({'period':'2025-11','old_date_et':'2025-12-10','old_clock_unverified':True,'new':nov['embargo_utc'],'delay_calendar_days':8})
    return {'result':result,'summary':{'published_header_verified':len(published),'canceled':1,'all_header_latest_schedule_match':True,'prior_release_announcement_comparable':sum(r['header_minus_prior_announcement_seconds'] is not None for r in published),'prior_release_announcement_exact':sum(r['header_minus_prior_announcement_seconds']==0 for r in published),'known_original_schedule_changes':sorted(original_changes,key=lambda x:x['period']),'utc_1230':sum('T12:30:' in r['embargo_utc'] for r in published),'utc_1330':sum('T13:30:' in r['embargo_utc'] for r in published),'historic_receipt_verified':0,'eligible_trade_events':0},'source_limitations':'Current annual calendar is retrospective/latest revised and may not be vintage as of original date; matched clock confirms document consistency only. BLS FAQ confirms September 2025 publication date, not second-level time; BLS revised schedule says November published Dec18. No headline surprise without same-interval verified vintage and contemporaneous consensus.'}
def main():
    r=json.load(open('cpi_release_clock_result.json'))
    sources=[];sched={}
    for y in (2025,2026):
        b=Path(f'schedule_{y}.html').read_bytes();m=json.load(open(f'schedule_{y}_receipt.json'));assert hashlib.sha256(b).hexdigest()==m['sha256']
        sub=parse_schedule(b)
        if set(sub)&set(sched):raise ValueError('cross-year duplicate')
        sched.update(sub);sources.append(m)
    b,faq=acquire(FAQ)
    if not re.search(r'September 2025 CPI which was released on October 24, 2025',parse_html(b).normalized(),re.I):raise ValueError('official publication day not found')
    res=crosscheck(r,sched,faq,r['lapse_notice'])
    res['annual_schedule_sources']=sources;res['shutdown_faq_source']=faq
    Path('cpi_release_clock_crosscheck_20261227.json').write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(res['summary'],indent=2))
if __name__=='__main__':main()
