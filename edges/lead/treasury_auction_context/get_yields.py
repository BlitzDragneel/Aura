"""Official public Treasury 10-year indicative CMT only, after prereg/evaluator freeze."""
import csv, datetime as dt, hashlib, io, json, xml.etree.ElementTree as ET
from decimal import Decimal,InvalidOperation
from pathlib import Path
from urllib.request import urlopen
BASE='https://home.treasury.gov'
LINKS=[('archive',BASE+'/system/files/276/yield-curve-rates-1990-2024.csv')]+[(str(y),BASE+f'/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value={y}') for y in (2025,2026)]
out={};sources=[];missing=[]
def add(date,value,label):
    if date<'2008-01-01' or date>'2026-12-24':return
    if value is None or value.strip().upper() in ('','N/A','NA','NULL','ND','NAN'):
        missing.append({'date':date,'source':label});return
    assert dt.date.fromisoformat(date).isoformat()==date
    x=Decimal(value);assert x.is_finite()
    assert date not in out,(date,label)
    out[date]=str(x)
for tag,url in LINKS:
    p=Path('yields_'+tag+('.csv' if tag=='archive' else '.xml'))
    if p.exists(): raw=p.read_bytes()
    else:
        with urlopen(url,timeout=35) as r:
            raw=r.read(5_000_001);assert len(raw)<5_000_001;assert r.status==200
        p.write_bytes(raw)
    before=len(out)
    if tag=='archive':
        rd=csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
        print('csv schema',rd.fieldnames)
        assert 'Date' in rd.fieldnames
        key=next(k for k in rd.fieldnames if k.strip().lower() in ('10 yr','10-year','10 year','10 yr.'))
        for row in rd:
            fmt='%m/%d/%y' if len(row['Date'].rsplit('/',1)[-1])==2 else '%m/%d/%Y'
            parsed=dt.datetime.strptime(row['Date'],fmt).date()
            assert 1990<=parsed.year<=2024
            day=parsed.isoformat()
            add(day,row[key],tag)
    else:
        root=ET.fromstring(raw)
        props=[e for e in root.iter() if e.tag.split('}')[-1]=='properties']
        assert len(props)>0
        for p2 in props:
            vals={e.tag.split('}')[-1]:e.text for e in p2}
            assert 'NEW_DATE' in vals and 'BC_10YEAR' in vals, list(vals)
            add(vals['NEW_DATE'][:10],vals['BC_10YEAR'],tag)
    sources.append({'tag':tag,'url':url,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'numeric_in_window':len(out)-before})
    print(sources[-1],flush=True)
ds=sorted(out)
r={'source':'Official Treasury CMT indicative, not trade price','first':ds[0],'last':ds[-1],'n':len(ds),'source_files':sources,'explicit_missing_numeric':missing,'yields':dict(sorted(out.items()))}
Path('official_cmt10.json').write_text(json.dumps(r,indent=2)+'\n')
print('coverage',r['first'],r['last'],r['n'],'missing numeric',len(missing))
