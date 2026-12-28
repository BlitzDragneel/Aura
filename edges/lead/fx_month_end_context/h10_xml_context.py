"""Official Board machine-readable alternate transport, no change in preregistered statistics."""
from h10_context import *
import xml.etree.ElementTree as E,zipfile
ZIP_PATH=Path('FRB_h10_xml.zip')
ZIP_SHA='e7a5608c4c897921dad9f97d1cc4449d180f6853c986ee92ceb3a399696690de'
MAP={'EURUSD':('EUR','RXI$US_N.B.EU'),'GBPUSD':('GBP','RXI$US_N.B.UK'),'USDJPY':('JPY','RXI_N.B.JA')}
def read_xml(raw):
    root=E.fromstring(raw);out={};meta={}
    for elem in root.iter():
        if not elem.tag.endswith('}Series'):continue
        for name,(curr,sid) in MAP.items():
            if elem.attrib.get('SERIES_NAME')!=sid:continue
            if name in out or elem.attrib.get('CURRENCY')!=curr or elem.attrib.get('FX')!=curr or elem.attrib.get('FREQ')!='9' or elem.attrib.get('UNIT_MULT')!='1':raise ValueError('series identity mismatch')
            rates={};status_counts={}
            for x in elem:
                if not x.tag.endswith('}Obs'):continue
                d=date.fromisoformat(x.attrib['TIME_PERIOD'])
                if not BEGIN<=d<=END:continue
                status=x.attrib.get('OBS_STATUS');v=x.attrib.get('OBS_VALUE')
                if status=='A':
                    if parse_val(v) is None:raise ValueError('A lacks numeric value')
                    val=parse_val(v)
                elif status=='ND':
                    if v not in (None,'','ND','.','-9999'):raise ValueError('ND has value')
                    val=None
                else:raise ValueError('unknown status')
                add(rates,d,val);status_counts[status]=status_counts.get(status,0)+1
            out[name]=rates;meta[name]={'series_attributes':elem.attrib,'status_counts':status_counts}
    if set(out)!=set(MAP):raise ValueError('missing series')
    prepared=next((e.text for e in root.iter() if e.tag.endswith('}Prepared')),None)
    return out,meta,prepared
def main():
    b=ZIP_PATH.read_bytes();sha=hashlib.sha256(b).hexdigest()
    if sha!=ZIP_SHA:raise ValueError('ZIP mismatch')
    with zipfile.ZipFile(ZIP_PATH) as z:
        raw=z.read('H10_data.xml')
    rates,meta,prepared=read_xml(raw);qcs={};sources={}
    for name,(_,fid,unit) in SERIES.items():
        f,fm=acquire(FRED.format(fid));fred=fred_rows(f,fid)
        qcs[name]=align(rates[name],fred);sources[name]={'FRED':fm,'Board_series':meta[name],'unit':unit,'attribution':'Board of Governors of the Federal Reserve System (US), H.10 Foreign Exchange Rates, via Board and FRED Federal Reserve Bank of St. Louis.'}
        print(name,qcs[name],flush=True)
    rows=month_rows(rates);assert len(rows)==215
    result={'prereg_commit':'cb646db2943e65666999fd0af68e693c3b870d15','transport_addendum':'7c9e0e2d77e61ebd97069edf2273125dd9b47936','Board_XML':{'url':'https://www.federalreserve.gov/releases/h10/data/FRB_h10_xml.zip','method':'official public browser XML link','download_observed_utc_approx':'2026-12-28T00:22Z','zip_bytes':len(b),'zip_sha256':sha,'xml_sha256':hashlib.sha256(raw).hexdigest(),'document_prepared_zone_unspecified':prepared},'sources':sources,'qc':qcs,'rows':rows,'result':evaluate(rows),'known_vintage_revision_source':'https://www.federalreserve.gov/datadownload/choose.aspx?rel=h10 (Dec8 2026 correction of Nov30 and Dec7 DDP files; latest vintage only).','limitations':'Retrospective noon buying benchmark, publicly released next week, no contemporaneous historical receipt or executable quotes; no direction, trade or return. Two publication paths of same source, not independent quotes. Source rights public domain, attribution requested. No raw data redistributed.'}
    Path('h10_context_result_20261228.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result['result'].items() if k!='years'},indent=2))
if __name__=='__main__':main()
