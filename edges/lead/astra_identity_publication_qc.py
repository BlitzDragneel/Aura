"""Public CMS publication metadata, not historical receipt or revision proof.
Only source clocks and hashes; no prices, rank, or scoring. Bounded requests."""
import json, hashlib, datetime as dt, re, urllib.request, concurrent.futures as cf
from pathlib import Path
UTC=dt.timezone.utc
def sha(b):return hashlib.sha256(b).hexdigest()
def utc(ms):
    if type(ms) is not int or not 10**12<=ms<10**13:raise ValueError('invalid publication timestamp')
    return dt.datetime.fromtimestamp(ms/1000,UTC).isoformat().replace('+00:00','Z')
def article_code(url):
    m=re.fullmatch(r'https://www\.binance\.com/[^/]+/support/announcement/detail/([0-9a-f]{12}|[0-9a-f]{32})(?:\?.*)?',url)
    return m.group(1) if m else None
def parse(b,code):
    d=json.loads(b); a=d.get('data')
    if d.get('code')!='000000' or not isinstance(a,dict) or a.get('code')!=code or not isinstance(a.get('body'),str) or not a['body'] or not isinstance(a.get('title'),str):raise ValueError('missing or wrong article')
    t=utc(a['publishDate'])
    return {'state':'publication_metadata_verified','article_code':code,'publication_utc':t,'title':a['title'],'body_sha256':sha(a['body'].encode()),'response_sha256':sha(b),'revision_history_verified':False,'historical_receipt_verified':False}
def fetch(code):
    u='https://www.binance.com/bapi/composite/v1/public/cms/article/detail/query?articleCode='+code
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'}),timeout=18) as r:b=r.read()
        return {**parse(b,code),'endpoint':u,'retrieved_utc':dt.datetime.now(UTC).isoformat()}
    except Exception as e:return {'state':'unknown','article_code':code,'endpoint':u,'error':str(e)[:200]}
def run():
    p=Path('identity_notes.json');n=json.loads(p.read_text());refs={}
    for i,e in enumerate(n['entries']):
        urls=sorted(set([x for x in [e.get('source'),e.get('completion_source'),*e.get('sources',[])] if isinstance(x,str)]))
        refs[i]=urls
    # Canonical CMS counterparts located from official pages; retain original links.
    extra={23:'bf29506a33a94c17a5d5a01e74e646d2',35:'a01dc1c2ea4e43dcb559e37d3a776fc5',52:'5838bf69f36b4838b5c5fdebc0969b95',56:'12a08da1cb944761a7517bf21d59d5af'}
    for i,c in extra.items():refs[i]=sorted(set(refs[i]+['https://www.binance.com/en/support/announcement/detail/'+c]))
    codes=sorted({article_code(u) for urls in refs.values() for u in urls if article_code(u)})
    cache=Path('identity_publication_cache.json')
    rec=json.loads(cache.read_text()) if cache.exists() else {}
    pending=[c for c in codes if c not in rec][:120]
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for c,result in zip(pending,pool.map(fetch,pending)):
            rec[c]=result; tmp=cache.with_suffix('.tmp');tmp.write_text(json.dumps(rec,indent=2)+'\n');tmp.replace(cache)
    rows=[]
    for i,urls in refs.items():
        rows.append({'identity_row':i,'symbols':n['entries'][i]['symbols'],'sources':[{'url':u,'meta':rec.get(article_code(u),{'state':'unknown_non_cms_or_not_fetched'})} for u in urls],'mapping_approved':False,'source_semantics_need_review':True})
    out={'state':'public article publication timestamp and present-body hash only; not proven historical original text, receipt, credits, eligibility or score','identity_register_sha256':sha(p.read_bytes()),'unique_codes':len(codes),'verified_codes':sum(rec.get(c,{}).get('state')=='publication_metadata_verified' for c in codes),'identity_events':rows}
    Path('identity_publication_qc.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='identity_events'})
def tests():
    code='a'*32; data={'code':'000000','data':{'code':code,'publishDate':1591144327000,'title':'synthetic','body':'original text'}}
    def b(d):return json.dumps(d).encode()
    assert parse(b(data),code)['publication_utc']=='2020-06-03T00:32:07Z'
    assert parse(b(data),code)['revision_history_verified'] is False
    assert article_code('https://www.binance.com/en/support/announcement/detail/'+code)==code
    assert article_code('https://example.com/en/support/announcement/detail/'+code) is None
    for bad in [{**data,'code':'FAIL'},{**data,'data':{**data['data'],'code':'b'*32}},{**data,'data':{**data['data'],'publishDate':1591144327}},{**data,'data':{**data['data'],'body':''}}]:
        try:parse(b(bad),code)
        except ValueError:pass
        else:raise AssertionError(bad)
    print('PASS 8 synthetic assertions')
if __name__=='__main__':
    import sys
    if '--self-test' in sys.argv:tests()
    else:run()
