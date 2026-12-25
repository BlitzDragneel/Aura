"""Kraken same-venue top-of-book context, NOT executable arbitrage.
Single public ticker response, no source event timestamps or simultaneity guarantee.
"""
import datetime as dt, decimal, hashlib, json, argparse, pathlib, urllib.request
D=decimal.Decimal
URL='https://api.kraken.com/0/public/Ticker?pair=XBTUSD,XBTUSDT,USDTUSD,USDCUSD'
PAIRS={'XXBTZUSD':'BTC/USD','XBTUSDT':'BTC/USDT','USDTZUSD':'USDT/USD','USDCUSD':'USDC/USD'}
def measure(j):
    if j.get('error') or set(j.get('result',{}))!=set(PAIRS):raise ValueError('missing/extra pair or error')
    quotes={}
    for k,p in PAIRS.items():
        r=j['result'][k];bid,ask=D(r['b'][0]),D(r['a'][0])
        if not bid.is_finite() or not ask.is_finite() or bid<=0 or ask<bid:raise ValueError('crossed/nonpositive/nonfinite quote')
        quotes[p]=(bid,ask)
    usd,tether,peg,usdc=(quotes[k] for k in ('BTC/USD','BTC/USDT','USDT/USD','USDC/USD'))
    mid=lambda p:sum(p)/2
    syn=(tether[0]*peg[0],tether[1]*peg[1])
    bp=lambda r:float(10000*(r-1))
    return {'quotes':{p:{'bid':str(q[0]),'ask':str(q[1])} for p,q in quotes.items()},
      'usdt_usd_mid_deviation_bp':bp(mid(peg)), 'usdc_usd_mid_deviation_bp':bp(mid(usdc)),
      'naive_btcusdt_vs_btcusd_mid_bp':bp(mid(tether)/mid(usd)),
      'normalized_synthetic_vs_direct_mid_bp':bp(mid(syn)/mid(usd)),
      'implied_usd_bid':str(syn[0]),'implied_usd_ask':str(syn[1]),
      'pre_fee_snapshot_sell_synthetic_buy_direct_bp':bp(syn[0]/usd[1]),
      'pre_fee_snapshot_sell_direct_buy_synthetic_bp':bp(usd[0]/syn[1]),
      'source_event_timestamp':None,'status':'context_only_source_clock_unknown','paper_only':True,'trade_signal':False}
def test():
    def q(b,a):return {'a':[str(a)],'b':[str(b)]}
    j={'error':[],'result':{'XXBTZUSD':q(100,101),'XBTUSDT':q(110,111),'USDTZUSD':q(.9,.91),'USDCUSD':q(.99,1)}}
    a=measure(j);assert a['implied_usd_bid']=='99.0' and a['implied_usd_ask']=='101.01'
    assert abs(a['usdt_usd_mid_deviation_bp']+950)<1e-9
    assert a['pre_fee_snapshot_sell_synthetic_buy_direct_bp']<0 and a['pre_fee_snapshot_sell_direct_buy_synthetic_bp']<0
    assert a['source_event_timestamp'] is None and a['trade_signal'] is False
    for bad in [{'error':['bad'],'result':j['result']},{'error':[],'result':{}},{'error':[],'result':{**j['result'],'USDTZUSD':q(1,.9)}}]:
        try:measure(bad)
        except ValueError:pass
        else:raise AssertionError('bad accepted')
    print('7 fixture checks passed')
def main():
    p=argparse.ArgumentParser();p.add_argument('--ledger',default='quote_currency_observations.jsonl');p.add_argument('--self-test',action='store_true');a=p.parse_args()
    if a.self_test:return test()
    start=dt.datetime.now(dt.timezone.utc)
    with urllib.request.urlopen(URL,timeout=20) as r:raw=r.read(1000001)
    end=dt.datetime.now(dt.timezone.utc)
    if len(raw)>1000000:raise ValueError('too long')
    res=measure(json.loads(raw));res.update(request_utc=start.isoformat(),receipt_utc=end.isoformat(),http_roundtrip_seconds=(end-start).total_seconds(),source=URL,sha256=hashlib.sha256(raw).hexdigest())
    with pathlib.Path(a.ledger).open('a') as f:f.write(json.dumps(res)+'\n')
    print(json.dumps(res,indent=2))
if __name__=='__main__':main()
