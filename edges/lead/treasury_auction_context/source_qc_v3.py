"""Source-only correction for new November 2026 Treasury result layout.
No new downloads or market outcomes. Only two v2 identity/clock failures.
"""
from pathlib import Path
from decimal import Decimal
import collections, datetime as dt, json, re, subprocess, hashlib
def parse_new(r,text):
    day=dt.date.fromisoformat(r['comp_auction_close_date'])
    top='\n'.join(text.splitlines()[:10])
    assert re.search(r'For Immediate Release:\s*'+re.escape(day.strftime('%m/%d/%Y')),top,re.I)
    assert re.search(r'\n\s*CUSIP\s*\n\s*\.+\s*\n\s*'+re.escape(r['cusip'])+r'\b',text)
    assert re.search(r'PAR RECOGNIZED \(\$\)\s+PAR AWARDED \(\$\)',text)
    region=text.split('INSIDE OF OFFERING AMOUNT',1)[1].split('OUTSIDE OF OFFERING AMOUNT',1)[0]
    ds=re.findall(r'^\s*Primary Dealers?\s*\d+\s+(.*?)\s*$',region,re.M)
    ts=re.findall(r'^\s*Subtotal\s+(.*?)\s*$',region,re.M)
    assert len(ds)==len(ts)==1
    a,b=[re.findall(r'(?<!\w)[0-9][0-9,]*',x[0]) for x in (ds,ts)]
    assert len(a)==len(b)==4,(a,b)
    pa,ta=Decimal(a[-1].replace(',','')),Decimal(b[-1].replace(',',''))
    assert Decimal(r['prim_deal_comp_par_awarded'])==pa and Decimal(r['subtot_comp_inside_awrd'])==ta and 0<=pa<=ta and ta>0
    return {'status':'verified','dealer_accepted':str(pa),'competitive_accepted':str(ta),'share':str(pa/ta),'source_parser':'new_2026_layout'}
if __name__=='__main__':
    fiscal=json.loads(Path('auction_rows_raw.json').read_bytes())['data']; lookup={(r['comp_auction_close_date'],r['cusip']):r for r in fiscal}
    m=json.loads(Path('source_manifest_v2.json').read_bytes()); n=0
    for r in m['rows']:
        if r['status']!='identity_or_release_clock_missing':continue
        assert r['comp_auction_close_date'] in ('2026-11-10','2026-12-08')
        p=Path('pdfs')/f'{r["comp_auction_close_date"]}_{r["cusip"]}.pdf'
        assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
        text=subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode()
        r.update(parse_new(lookup[r['comp_auction_close_date'],r['cusip']],text));n+=1
    assert n==2
    m['status_counts']=dict(collections.Counter(r['status'] for r in m['rows']))
    m['source_only']=True;m['no_yield_outcomes']=True;m['parser_addendum']='v3: two 2026 format rows local reparse only; no fetch retry.'
    Path('source_manifest_v3.json').write_text(json.dumps(m,indent=2)+'\n')
    print(m['status_counts'])
