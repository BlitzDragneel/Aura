"""Public Kraken L2 bounded capture; no authentication or orders. Source-clock and checksum QC."""
import asyncio, collections, datetime, decimal, json, statistics, time, zlib, argparse
import websockets
D=decimal.Decimal
URL='wss://ws.kraken.com/v2'
SYMS=['BTC/USD','ETH/USD']
def utc():return datetime.datetime.now(datetime.timezone.utc)
def digits(v):return format(v,'f').replace('.','').lstrip('0')
def checksum(b):
    return zlib.crc32(''.join(digits(p)+digits(q) for side in ('asks','bids') for p,q in b[side]).encode()) & 0xffffffff
def apply(book,row,snapshot=False):
    if not snapshot and book is None:raise ValueError('update without snapshot')
    out={}
    for side in ('asks','bids'):
        # Replace equal numeric key, retaining supplied Decimal scale for CRC.
        m={} if snapshot else dict(book[side])
        for x in row[side]:
            p,q=x['price'],x['qty']
            if p<=0 or q<0 or not p.is_finite() or not q.is_finite():raise ValueError('invalid level')
            m.pop(p,None)
            if q:m[p]=q
        out[side]=sorted(m.items(),reverse=side=='bids')[:10]
        if not out[side]:raise ValueError('empty side')
    if out['bids'][0][0]>=out['asks'][0][0]:raise ValueError('crossed book')
    if checksum(out)!=int(row['checksum']):raise ValueError('checksum mismatch')
    return out
def metrics(b):
    bid,ask=b['bids'][0][0],b['asks'][0][0];mid=(bid+ask)/2
    return {'spread_bp':float((ask-bid)/mid*10000),'bid10_usd':float(sum(p*q for p,q in b['bids'])),'ask10_usd':float(sum(p*q for p,q in b['asks']))}
def fixture():
    b={'asks':[(D('101.00'),D('1.00'))],'bids':[(D('100.00'),D('2.00'))]}
    r={s:[{'price':p,'qty':q} for p,q in b[s]] for s in b};r['checksum']=checksum(b)
    assert apply(None,r,True)==b
    new={'asks':[(D('102.00'),D('2.00'))],'bids':b['bids']}
    u={'asks':[{'price':D('101.00'),'qty':D('0')},{'price':D('102.00'),'qty':D('2.00')}],'bids':[],'checksum':checksum(new)}
    assert apply(b,u)==new
    u['checksum']=0
    try:apply(b,u)
    except ValueError:pass
    else:raise AssertionError('bad CRC accepted')
    assert metrics(b)['ask10_usd']==101 and digits(D('0.00100'))=='100'
async def capture():
    state={};counts=collections.Counter();errs=[];samples={s:[] for s in SYMS};times={}
    start=utc();deadline=time.monotonic()+15
    try:
        async with websockets.connect(URL,open_timeout=8,close_timeout=2) as ws:
            await ws.send(json.dumps({'method':'subscribe','params':{'channel':'book','symbol':SYMS,'depth':10,'snapshot':True}}))
            while time.monotonic()<deadline and sum(counts.values())<5000:
                try:raw=await asyncio.wait_for(ws.recv(),timeout=max(.01,deadline-time.monotonic()))
                except asyncio.TimeoutError:break
                receive=utc();x=json.loads(raw,parse_float=D,parse_int=D)
                if x.get('channel')!='book':continue
                for r in x['data']:
                    sym=r['symbol'];typ=x['type']
                    if sym not in SYMS:continue
                    try:
                        if typ not in ('snapshot','update'):raise ValueError('unknown type')
                        if typ=='update' and sym not in state:raise ValueError('missing verified snapshot')
                        stamp=datetime.datetime.fromisoformat(r['timestamp'])
                        age=(receive-stamp).total_seconds()
                        if age<-.5 or age>5:raise ValueError('event clock out of bounds')
                        if sym in times and stamp<times[sym]:raise ValueError('regressing timestamp')
                        state[sym]=apply(state.get(sym),r,typ=='snapshot');times[sym]=stamp
                        counts[(sym,typ)]+=1
                        # At most one verified update per local receipt second per symbol.
                        a=samples[sym]
                        if not a or receive.replace(microsecond=0)!=datetime.datetime.fromisoformat(a[-1]['receipt_utc']).replace(microsecond=0):
                            a.append({'event_utc':stamp.isoformat(),'receipt_utc':receive.isoformat(),'age_seconds':age,'checksum':int(r['checksum']),**metrics(state[sym])})
                    except Exception as e:
                        errs.append({'symbol':sym,'receipt_utc':receive.isoformat(),'reason':str(e)})
                        state.pop(sym,None)
                        # Do not process deltas against a corrupt book; end capture immediately.
                        raise
    except Exception as e:errs.append({'capture_error':type(e).__name__+': '+str(e)})
    return {'start_utc':start.isoformat(),'end_utc':utc().isoformat(),'source':URL,'paper_only':True,'trade_signal':False,'scope':'15-second bounded local receipt sample, not execution','counts':{s+'/'+t:n for (s,t),n in counts.items()},'errors':errs,'samples':samples,'valid':not errs and all(counts[(s,'snapshot')]>0 and counts[(s,'update')]>0 for s in SYMS)}
if __name__=='__main__':
    fixture();p=argparse.ArgumentParser();p.add_argument('--ledger',required=True);a=p.parse_args()
    r=asyncio.run(capture())
    with open(a.ledger,'a') as f:f.write(json.dumps(r)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='samples'},indent=2))
    for s,rs in r['samples'].items():
        if rs:print(s,'samples',len(rs),'median spread bp',statistics.median(x['spread_bp'] for x in rs),'median observed age sec',statistics.median(x['age_seconds'] for x in rs))
