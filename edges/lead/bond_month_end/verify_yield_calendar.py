"""Documented fixed-income holiday recommendations, cross-checked with both current government series.
Observation calendar only, not executable session/announcement vintage.
"""
import calendar,csv,datetime as dt,json,hashlib
from pathlib import Path
D=dt.date;T=dt.timedelta
# Fixed from SIFMA historical calendar, 2015-25 archive and 2026 schedule;
# employment-day Good Friday early-close overrides, not inferred from missing rates.
good_friday_full={2009:'04-10',2011:'04-22',2013:'03-29',2014:'04-18',2016:'03-25',2017:'04-14',2018:'03-30',2019:'04-19',2020:'04-10',2022:'04-15',2024:'03-29',2025:'04-18'}
good_friday_early={2010:'04-02',2012:'04-06',2015:'04-03',2021:'04-02',2023:'04-07',2026:'04-03'}
def nth(y,m,w,n):return next(D(y,m,i) for i in range(1,calendar.monthrange(y,m)[1]+1) if D(y,m,i).weekday()==w and ((i-1)//7+1)==n)
def last_monday(y,m):return max(D(y,m,i) for i in range(1,calendar.monthrange(y,m)[1]+1) if D(y,m,i).weekday()==0)
def observed(d,sat_prior=True):
 if d.weekday()==5:return d-T(days=1) if sat_prior else None
 if d.weekday()==6:return d+T(days=1)
 return d
hol={}
def add(d,label):
 if d and D(2009,1,1)<=d<=D(2026,11,30):hol[d.isoformat()]=label
for y in range(2009,2027):
 add(observed(D(y,1,1),False),'New Year')
 add(nth(y,1,0,3),'MLK')
 add(nth(y,2,0,3),'Presidents Day')
 if y in good_friday_full:add(D.fromisoformat(f'{y}-{good_friday_full[y]}'),'Good Friday full close')
 add(last_monday(y,5),'Memorial Day')
 if y>=2022:add(observed(D(y,6,19)),'Juneteenth')
 add(observed(D(y,7,4)),'Independence Day')
 add(nth(y,9,0,1),'Labor Day')
 add(nth(y,10,0,2),'Columbus Day')
 add(observed(D(y,11,11),False),'Veterans Day')
 add(nth(y,11,3,4),'Thanksgiving')
 add(observed(D(y,12,25)),'Christmas')
add(D(2012,10,30),'Hurricane Sandy full-close recommendation')
add(D(2018,12,5),'National day of mourning Bush full-close recommendation')
start,end=D(2009,1,1),D(2026,11,30)
workdays={d.isoformat() for d in (start+T(days=i) for i in range((end-start).days+1)) if d.weekday()<5}
expected=workdays-set(hol)
qa=json.loads(Path('date_crosscheck_20261227.json').read_text())
observed_no=set(qa['weekdays_without_either'])
difference=sorted(set(hol)^observed_no)
invalid=sorted({d[:7] for d in difference+qa['treasury_only_nonmissing']+qa['fed_only_nonmissing']+qa['weekend_observations']+[d for d in qa['invalid_treasury_rows'] if d not in hol]})
assert not qa['treasury_only_nonmissing'] and not qa['fed_only_nonmissing'] and not qa['weekend_observations']
assert expected==workdays-observed_no, difference
# Explicit blank Columbus Day in Treasury archive is a classified nonobservation, never silently impute.
with open('treasury_cmt10_normalized.csv') as h:
 rows=list(csv.DictReader(h))
 keep=[r for r in rows if r['date'] not in hol]
 excluded=[r for r in rows if r['date'] in hol]
 assert all(not r['yield_pct'] for r in excluded)
with open('treasury_cmt10_observations.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=['date','yield_pct'],lineterminator='\n');w.writeheader();w.writerows(keep)
with open('expected_observation_calendar.csv','w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['date']);w.writerows((d,) for d in sorted(expected))
audit={'documented_scope':'2009-01 through 2026-11','date_set_verified':True,'scope':'published observation date coverage, corroborated with Treasury and Fed H15 DGS10; SIFMA recommendations are not proof of tradability','source_urls':['https://www.sifma.org/wp-content/uploads/2017/08/Misc-US-Historical-Holiday-Market-Recommendations-SIFMA.pdf','https://www.sifma.org/resources/general/us-holiday-archive','https://www.sifma.org/resources/general/holiday-schedule','https://www.sifma.org/news/press-releases/sifma-recommends-early-market-close-on-april-3-for-trading-of-us-dollar-denominated-fixed-income-securities-in-the-us-in-observance-of-the-good-friday-holiday','https://www.sifma.org/news/press-releases/sifma-recommends-an-early-market-close-on-april-2-in-the-u-s-in-observance-of-good-friday','https://www.sifma.org/news/press-releases/sifma-recommends-an-early-market-close-on-april-7-in-the-u-s-in-observance-of-good-friday','https://www.sifma.org/news/press-releases/sifma-fixed-income-market-close-recommendations-in-the-u-s-the-u-k-and-japan-for-good-friday-easter-monday-holidays-2026','https://www.sifma.org/news/blog/closing-time','https://www.sifma.org/news/press-releases/sifma-recommends-full-market-close-wednesday-december-5-in-honor-of-former-president-george-h-w-bush','https://www.sifma.org/news/press-releases/sifma-recommends-early-market-close-on-january-9-2025-for-the-national-day-of-mourning-in-honor-of-former-president-carter','https://www.sifma.org/news/press-releases/sifma-revises-2022-fixed-income-market-close-recommendations-in-the-u-s-to-include-full-close-for-juneteenth-national-independence-day','https://www.federalreserve.gov/newsevents/pressreleases/other20210617b.htm','https://fred.stlouisfed.org/series/DGS10','https://www.federalreserve.gov/releases/h15/about.htm'],'weekdays':len(workdays),'documented_full_close_weekdays':len(hol),'expected_observations':len(expected),'both_government_observations':qa['both_valid'],'calendar_differences':difference,'invalid_months':invalid,'known_nonobservation_blank_treasury_rows':[r['date'] for r in excluded],'full_closure_dates':hol,'early_close_good_friday':{f'{y}-{d}':'early close, valid observation' for y,d in good_friday_early.items()},'exception_notes':['2015 initial PDF recommends full close; later March 9 2015 press release confirms early noon close; use later actual calendar.','2021 June 18 Board of Governors closed but financial services open and SIFMA full close begins 2022. Both government series contain June18 observation; publication may occur later.','2025 Jan9 early close rather than full closure; both government series valid.','2010 Oct11 Columbus Day blank archive row agrees with both missing, excluded as nonobservation not missing trading date.','2026 Good Friday U.S. noon early close; UK/Japan full close, do not import foreign holiday.'],'value_match_count':qa['equal_when_both_valid'],'version':'latest-vintage data, not initial publication evidence'}
Path('calendar_audit_20261227.json').write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n')
print({k:v for k,v in audit.items() if k in ('weekdays','documented_full_close_weekdays','expected_observations','both_government_observations','calendar_differences','invalid_months','known_nonobservation_blank_treasury_rows','value_match_count')})
