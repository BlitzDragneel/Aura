"""Inspect official CMS notices locally; output metadata / factual matches only.
Body is transient, no reuse of copyrighted prose or inference of original vintage.
"""
import json, re, html, urllib.request, concurrent.futures as cf
from html.parser import HTMLParser
from pathlib import Path
from identity_publication_qc import parse
class Strip(HTMLParser):
    def __init__(self):super().__init__();self.parts=[]
    def handle_data(self,data):self.parts.append(data)
    def handle_starttag(self,tag,attrs):
        if tag in ('p','li','br','tr','div','h1','h2','h3','h4'):self.parts.append('\n')
    def handle_endtag(self,tag):
        if tag in ('p','li','tr','div','h1','h2','h3','h4'):self.parts.append('\n')
def body_text(s):
    try:d=json.loads(s)
    except (ValueError,TypeError):
        p=Strip();p.feed(s);return html.unescape(''.join(p.parts))
    def visit(x):
        if not isinstance(x,dict):return ''
        if x.get('node')=='text':return x.get('text','')
        z=''.join(visit(v) for v in x.get('child',[]))
        return '\n'+z+'\n' if x.get('tag') in ('p','li','div','br','tr','h1','h2','h3','h4') else z
    return visit(d)
def get(code,prior):
    url='https://www.binance.com/bapi/composite/v1/public/cms/article/detail/query?articleCode='+code
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'}),timeout=18) as r:b=r.read()
        a=parse(b,code);body=json.loads(b)['data']['body'];t=body_text(body)
        # Factual tokens only: extract date/time, unit equalities, limited keywords
        # with exact numeric values; no excerpts.
        times=[]
        for m in re.finditer(r'\b(20\d\d)[\-/](\d{1,2})[\-/](\d{1,2})(?:[ T]+(\d{1,2}):(\d\d)(?::(\d\d))?\s*(AM|PM)?)?',t,re.I):
            y,mo,da,h,mi,ss,ap=m.groups()
            if h:
                h=int(h);h=(h%12+(12 if ap.upper()=='PM' else 0)) if ap else h
                token=f'{y}-{int(mo):02}-{int(da):02}T{h:02}:{mi}:{ss or "00"}'
            else:token=f'{y}-{int(mo):02}-{int(da):02}'
            times.append(token)
        # Common exact-unit form. A result is a candidate, NOT semantic proof.
        ratios=[]
        for m in re.finditer(r'(?<![\w.])([0-9][0-9,.]*)\s*(?:old\s+)?([A-Z][A-Z0-9]{0,12})\s*(?:=|:|to)\s*([0-9][0-9,.]*)\s*(?:new\s+)?([A-Z][A-Z0-9]{0,12})(?![\w.])',t):
            ratios.append(list(m.groups()))
        revision=bool(re.search(r'(?:announcement|article|notice) (?:has been|was|is|will be) (?:updated|amended|revised)|(?:updated|amended|revised) on 20\d\d',t,re.I))
        return {'state':'parsed','same_body_sha':a['body_sha256']==prior['body_sha256'],'same_publication':a['publication_utc']==prior['publication_utc'],'body_sha256':a['body_sha256'],'dates':sorted(set(times)),'ratio_candidates':sorted({tuple(r) for r in ratios}),'explicit_revision_language':revision,'spot_word':bool(re.search(r'\bspot\b',t,re.I)),'halt_word':bool(re.search(r'\b(?:halt|cease|suspend|remove|delist)',t,re.I)),'open_word':bool(re.search(r'\b(?:open|resum|relist)',t,re.I))}
    except Exception as e:return {'state':'unknown','error':str(e)[:200]}
if __name__=='__main__':
    data=json.load(open('identity_mapping_work_queue.json'));sources=data['sources'];p=Path('identity_semantic_extract.json');out=json.loads(p.read_text()) if p.exists() else {}
    pending=[c for c in sources if c not in out]
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for c,x in zip(pending,pool.map(lambda c:get(c,sources[c]),pending)):
            out[c]=x;p.write_text(json.dumps(out,indent=2)+'\n')
    print('parsed',sum(v['state']=='parsed' for v in out.values()),'changed',sum(v.get('same_body_sha') is False for v in out.values()),'revision_flags',sum(v.get('explicit_revision_language',False) for v in out.values()),'ratio_candidates',sum(bool(v.get('ratio_candidates')) for v in out.values()))
