"""Cross-check document clocks against current revised schedule; no trading eligibility."""
from employment_release_clock import *
from collections import Counter
SCHED=re.compile(DATE+r'\s+(\d{1,2}):(\d{2})\s*([AP])M\s+Employment Situation for ('+MONTH+r') (\d{4})',re.I)
def parse_schedule(data):
    out={}
    for day,m,d,y,h,minute,ap,rm,ry in SCHED.findall(parse_html(data).normalized()):
        k=monthkey(rm,ry)
        if k in out:raise ValueError('duplicate slot '+k)
        et,z=utc(h,minute,ap,day,m,d,y)
        out[k]={'scheduled_et':et,'scheduled_utc':z}
    return out
def main():
    result=json.loads(Path('employment_release_clock_result.json').read_text())
    schedules={};sources=[]
    for y in (2025,2026):
        data,receipt=acquire(ROOT+f'/schedule/{y}/home.htm');sub=parse_schedule(data)
        if schedules.keys() & sub.keys():raise ValueError('schedule duplicate')
        schedules.update(sub);sources.append(receipt)
    rows=result['rows'];ok=[]
    for row in rows:
        k=row['period'];s=schedules.get(k);row['latest_revised_schedule']=s
        if row['status']=='canceled':
            if s or row['embargo_utc']:raise ValueError('canceled slot has clock')
            row['header_current_schedule_match']=None
        else:
            match=bool(s and s['scheduled_utc']==row['embargo_utc'])
            row['header_current_schedule_match']=match
            if not match:raise ValueError('current schedule discrepancy '+k)
            ok.append(row)
    summary={'published_header_verified':len(ok),'canceled':1,'current_schedule_matches':sum(x['header_current_schedule_match'] for x in ok),'utc_clock_counts':dict(Counter(x['embargo_utc'][11:16] for x in ok)),'prior_announcement_comparable':sum(x['document_minus_prior_slot_seconds'] is not None for x in ok),'prior_announcement_exact':sum(x['document_minus_prior_slot_seconds']==0 for x in ok),'original_shifts':[{ 'period':k,'old':o,'revised':n,'delay_calendar_days':(datetime.fromisoformat(n)-datetime.fromisoformat(o)).days if n else None} for k,(o,n) in SHIFTS.items()],'historical_receipt_verified':0,'automatic_trade_events':0}
    if len(ok)!=22 or len(rows)!=23:raise ValueError('coverage incomplete')
    final={'summary':summary,'annual_schedule_sources':sources,'result':result,'limitations':'Current BLS schedule is revised, available now not verified vintage. No original publication clock or historical receipt assumed. No numeric surprise or price as trade evidence.'}
    Path('employment_release_clock_crosscheck_20261227.json').write_text(json.dumps(final,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
