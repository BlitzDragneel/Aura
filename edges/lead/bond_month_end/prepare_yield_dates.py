"""Normalize official data and compare published dates with H15; no return or yield-change scoring."""
import csv,datetime as dt,xml.etree.ElementTree as ET,json
from pathlib import Path
from decimal import Decimal,InvalidOperation
START,END='2009-01-01','2026-11-30'
def validate(v):
 try:
  x=Decimal(str(v));return x if x.is_finite() and x>=0 else None
 except (InvalidOperation,ValueError):return None
def add(table,d,v):
 if START<=d<=END:
  if d in table:raise ValueError(f'duplicate {d}')
  table[d]=validate(v)
t={};f={}
for r in csv.DictReader(open('treasury_1990_2024.csv',encoding='utf-8-sig')):
 d=dt.datetime.strptime(r['Date'],'%m/%d/%y').date().isoformat();add(t,d,r['10 Yr'])
for name in ('treasury_2025.xml','treasury_2026.xml'):
 root=ET.parse(name).getroot();rows=root.findall('{http://www.w3.org/2005/Atom}entry')
 for row in rows:
  p=row.find('.//{http://schemas.microsoft.com/ado/2007/08/dataservices/metadata}properties')
  q={k.tag.split('}')[-1]:k.text for k in p};d=q['NEW_DATE'][:10];dt.date.fromisoformat(d);add(t,d,q['BC_10YEAR'])
for r in csv.DictReader(open('fred_dgs10.csv',encoding='utf-8-sig')):
 d=r['observation_date'];dt.date.fromisoformat(d);add(f,d,r['DGS10'])
days=[d.isoformat() for d in (dt.date.fromisoformat(START)+dt.timedelta(days=i) for i in range((dt.date.fromisoformat(END)-dt.date.fromisoformat(START)).days+1)) if d.weekday()<5]
a={d for d,v in t.items() if v is not None};b={d for d,v in f.items() if v is not None}
m={'treasury_rows':len(t),'treasury_valid':len(a),'fed_rows':len(f),'fed_valid':len(b),'both_valid':len(a&b),'treasury_only_nonmissing':sorted(a-b),'fed_only_nonmissing':sorted(b-a),'equal_when_both_valid':sum(t[d]==f[d] for d in a&b),'value_mismatch_dates':sorted(d for d in a&b if t[d]!=f[d]),'invalid_treasury_rows':sorted(d for d in t if t[d] is None),'weekend_observations':sorted((a|b)-set(days)),'weekdays_without_either':sorted(set(days)-(a|b))}
Path('date_crosscheck_20261227.json').write_text(json.dumps(m,indent=2)+'\n')
with open('treasury_cmt10_normalized.csv','w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['date','yield_pct']);w.writerows((d,t[d] if t[d] is not None else '') for d in sorted(t))
print({k:v for k,v in m.items() if k!='weekdays_without_either' and k!='value_mismatch_dates'})
print('both missing calendar weekdays',len(m['weekdays_without_either']),'value mismatches',len(m['value_mismatch_dates']))
