"""Public Treasury PDF parity acquisition, no market outcomes."""
import collections, concurrent.futures, datetime as dt, hashlib, json, re, subprocess, sys, time
from pathlib import Path
from urllib.request import urlopen
from decimal import Decimal, InvalidOperation
NUM=r'\$\s*([0-9][0-9,]*(?:\.\d+)?)'
def parse(row,text):
    d=dt.date.fromisoformat(row['comp_auction_close_date'])
    top='\n'.join(text.splitlines()[:20])
    date_pattern=rf'\b{d:%B}\s+0?{d.day},\s+{d.year}\b'
    immediate=re.search(r'for immediate release',top,re.I)
    date_match=re.search(date_pattern,top,re.I)
    cusip=re.search(r'\bCUSIP(?:\s+(?:No\.?|Number))?\s*:?\s+'+re.escape(row['cusip'])+r'\b',text,re.I)
    lines=text.splitlines()
    dealer=[x for x in lines if re.match(r'^\s*Primary Dealers?(?:\s*\d+)?\s+\$',x,re.I)]
    total=[x for x in lines if re.match(r'^\s*Total Competitive\s+\$',x,re.I)]
    if not immediate or not date_match or not cusip: return {'status':'identity_or_release_clock_missing'}
    if not dealer or not total: return {'status':'missing_breakdown'}
    if len(dealer)!=1 or len(total)!=1: return {'status':'ambiguous_breakdown'}
    nums=[re.findall(NUM,x) for x in (dealer[0],total[0])]
    if any(len(x)!=2 for x in nums): return {'status':'ambiguous_amounts'}
    # Modern $ dollar amounts only, legacy thousands explicit must be unambiguous.
    units=1000 if re.search(r'AMOUNTS TENDERED AND ACCEPTED\s*\(in thousands\)',text,re.I) else 1
    try:
        a,b=(Decimal(x[1].replace(',',''))*units for x in nums)
        ref=Decimal(row['prim_deal_comp_par_awarded']),Decimal(row['subtot_comp_inside_awrd'])
        if not all(x.is_finite() for x in (a,b,*ref)) or b<=0 or not 0<=a<=b:return {'status':'invalid_par'}
    except (InvalidOperation,TypeError):return {'status':'fiscal_amount_missing'}
    if (a,b)!=ref:return {'status':'amount_mismatch','pdf_amounts':[str(a),str(b)],'fiscal_amounts':[str(x) for x in ref]}
    return {'status':'verified','dealer_accepted':str(a),'competitive_accepted':str(b),'share':str(a/b)}
def fetch(row):
    d=row['comp_auction_close_date'];n=row['pdf_filenm_comp_results']
    o={k:row[k] for k in ('record_date','comp_auction_close_date','cusip','reopening','security_term','floating_rate','pdf_filenm_comp_results')}
    if row.get('prim_deal_comp_par_awarded') in ('null',None) or row.get('subtot_comp_inside_awrd') in ('null',None):
        return {**o,'status':'fiscal_breakdown_missing'}
    if row.get('floating_rate')!='No' or row.get('reopening') not in ('Yes','No'):
        return {**o,'status':'unsupported_identity'}
    if not isinstance(n,str) or not re.fullmatch(r'[A-Za-z0-9_.-]+\.pdf',n) or '..' in n:return {**o,'status':'no_pdf_filename'}
    u=f'https://www.treasurydirect.gov/instit/annceresult/press/preanre/{d[:4]}/{n}'
    dest=Path('pdfs')/f'{d}_{row["cusip"]}.pdf'
    try:
        if dest.exists(): data=dest.read_bytes()
        else:
            with urlopen(u,timeout=21) as q:data=q.read(2_000_001)
            if len(data)>2_000_000:raise ValueError('oversize')
            if not data.startswith(b'%PDF'):raise ValueError('not PDF')
            dest.write_bytes(data)
        txt=subprocess.run(['pdftotext','-layout',str(dest),'-'],capture_output=True,check=True,timeout=15).stdout.decode('utf-8',errors='replace')
        parsed=parse(row,txt)
        return {**o,'url':u,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),**parsed}
    except Exception as e:return {**o,'url':u,'status':'fetch_or_parse_error','error':str(e)[:200]}
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='qc':
        rows=json.loads(Path('qc_rows.json').read_text());out=[]
        manifest={x['date']:x for x in json.loads(Path('qc_pdf_manifest.json').read_text())}
        for r in rows:
            d=r['comp_auction_close_date'];p=Path(f'qc_{d}.txt')
            z=parse(r,p.read_text())
            out.append({'auction_date':d,'record_date':r['record_date'],'reopening':r['reopening'],**manifest[d],**z})
        result={'source_only':True,'no_yield_outcomes':True,'rows':out,'counts':collections.Counter(x['status'] for x in out)}
        Path('qc_result.json').write_text(json.dumps(result,indent=2)+'\n')
        print(result['counts'])
        assert result['counts']=={'missing_breakdown':2,'verified':4},result
    else:
        rows=json.loads(Path('auction_rows_raw.json').read_bytes())['data']
        assert len(rows)==268 and len(set((r['comp_auction_close_date'],r['cusip']) for r in rows))==268
        Path('pdfs').mkdir(exist_ok=True)
        assert Path('source_manifest.json').exists(), 'first pass required'
        # Fixed exact inventory with 4 concurrent public reads, no retries or alternative route.
        previous={(r['comp_auction_close_date'],r['cusip']):r for r in json.loads(Path('source_manifest.json').read_text())['rows']}
        def local_only(r):
            p=Path('pdfs')/f'{r["comp_auction_close_date"]}_{r["cusip"]}.pdf'
            return fetch(r) if p.exists() else previous[r['comp_auction_close_date'],r['cusip']]
        out=[]
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            for i,x in enumerate(pool.map(local_only,rows),1):
                out.append(x)
                if i%20==0: print(i,dict(collections.Counter(y['status'] for y in out)),flush=True)
        result={'source_only':True,'no_yield_outcomes':True,'fiscal_sha256':hashlib.sha256(Path('auction_rows_raw.json').read_bytes()).hexdigest(),'total':len(out),'status_counts':collections.Counter(x['status'] for x in out),'rows':out}
        Path('source_manifest_v2.json').write_text(json.dumps(result,indent=2)+'\n');print(result['status_counts'])
