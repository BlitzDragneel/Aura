import urllib.request as u, urllib.parse as p, re, pathlib as P, json, hashlib, zipfile, io, concurrent.futures
base='https://www.histdata.com'
pairs=['eurusd','gbpusd','usdjpy']
months=[(2025,5),(2025,6)]
def acquire(j):
    sym,y,m=j; date=f'{y}{m:02d}'; out=P.Path(f'{sym}_{date}.zip')
    url=f'{base}/download-free-forex-historical-data/?/ascii/tick-data-quotes/{sym}/{y}/{m}'
    try:
        with u.urlopen(u.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30) as r: html=r.read().decode()
        form=re.search(r'<form id="file_down".*?</form>',html,re.S).group()
        data=dict(re.findall(r'name="([^"]+)"[^>]*value="([^"]+)"',form))
        assert data['fxpair']==sym.upper() and data['datemonth']==date and data['timeframe']=='T'
        req=u.Request(base+'/get.php',p.urlencode(data).encode(),headers={'Referer':url,'User-Agent':'Mozilla/5.0','Content-Type':'application/x-www-form-urlencoded'})
        with u.urlopen(req,timeout=90) as r:
            raw=r.read()
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            members=z.namelist(); assert any(x.lower().endswith('.csv') for x in members)
            assert z.testzip() is None
        out.write_bytes(raw)
        result={'symbol':sym.upper(),'month':date,'source_page':url,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'members':members}
    except Exception as e: result={'symbol':sym.upper(),'month':date,'source_page':url,'error':str(e)}
    print(json.dumps(result),flush=True)
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    results=list(pool.map(acquire,[(s,y,m) for s in pairs for y,m in months]))
P.Path('source_manifest.json').write_text(json.dumps(results,indent=2))
