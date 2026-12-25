"""PAPER-only fixed paired historical markout; protocol GitHub issue #3 comments
8075807953/8075829578. Binance UM futures public inputs; source unverified
against old paper fills. Run --self-test or --fetch or --score. Never trades.
"""
import argparse, concurrent.futures, collections, datetime as dt, hashlib, json, math, pathlib, time, urllib.request, urllib.parse, urllib.error
import numpy as np
import pandas as pd

P=pathlib.Path(__file__).resolve().parent
API='https://fapi.binance.com'
FIVE=300000; HOUR=3600000
COST=.01
STATE_BLOB='2f6b0135d750f72c47f99e8c4b5740cd5e0150cc'
def ms(x): return int(pd.Timestamp(x).timestamp()*1000)
def read_json(p): return json.loads(p.read_text())
def write_json(p,d):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(d,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(p)
def prepare(source):
    raw=pathlib.Path(source).read_bytes()
    sha=hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()
    if sha!=STATE_BLOB: raise ValueError('paper state does not match frozen Git blob')
    j=json.loads(raw); trades=[]
    for t in j['closed']:
        if t['strategy']!='panic_h1': continue
        if t['exchange_ids'].get('paper') is not True: raise ValueError('nonpaper entry')
        trades.append(dict(id=t['id'],sym=t['sym'],entry=t['entry'],
            opened=t.get('entry_acted_at') or t['entry_time'],entry_bar=t['entry_bar'],
            due=t['exit_due'],emergency=t['stop_price'],recorded_exit=t['exit'],
            recorded_exit_time=t['exit_time'],recorded_result=t['pnl_usdt']/(t['qty']*t['entry']),
            recorded_why=t['exit_reason']))
    if len(trades)!=92 or len({x['id'] for x in trades})!=92: raise ValueError('cohort mismatch')
    write_json(P/'paper_snapshot.json',dict(source_sha=sha,scope='All 92 closed Panic H1 records in snapshot, all paper, no personal trades',trades=trades))
    print('Prepared all 92 frozen paper records (no orders).')

def query(path, **params):
    u=API+path+'?'+urllib.parse.urlencode(params)
    for i in range(3):
        try:
            req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=15) as f:
                data=json.load(f)
            if not isinstance(data,list): raise ValueError(str(data)[:180])
            return data
        except urllib.error.HTTPError as e:
            if e.code in (400,404,451): raise
            if e.code in (418,429): raise RuntimeError('Rate limited: stop batch rather than retry')
            if i==2: raise
        except (urllib.error.URLError,TimeoutError,ValueError) as e:
            if i==2: raise
        time.sleep(.5*2**i)
def fetch_one(t):
    p=P/'source'/f"{t['id']}.json"
    if p.exists(): return read_json(p).get('status')
    out={'id':t['id'],'source':API,'status':'ok'}
    try:
        start, due, fill=ms(t['opened']),ms(t['due']),ms(t['entry_bar'])
        if not due>start: raise ValueError('nonpositive recorded duration')
        # Include recorded hourly fill bar even if notice was late.
        h0=min(start-14*24*HOUR,fill)
        h0=(h0//HOUR)*HOUR
        h1=max(start,fill+HOUR)
        rows=query('/fapi/v1/klines',symbol=t['sym'],interval='1h',startTime=h0,endTime=h1-1,limit=1500)
        out['hour']=rows
        rows=query('/fapi/v1/klines',symbol=t['sym'],interval='5m',startTime=(start//FIVE)*FIVE,endTime=((due+FIVE-1)//FIVE)*FIVE,limit=1500)
        out['five']=rows
        out['funding']=query('/fapi/v1/fundingRate',symbol=t['sym'],startTime=start,endTime=((due+FIVE-1)//FIVE)*FIVE,limit=1000)
    except Exception as e:
        out.update(status='fetch_error',error=f'{type(e).__name__}: {e}')
    write_json(p,out)
    return out['status']

def fetch(trades):
    (P/'source').mkdir(exist_ok=True)
    counts=collections.Counter();t0=time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for n, result in enumerate(ex.map(fetch_one,trades),1):
            counts[result]+=1
            if n%10==0 or n==len(trades): print('acquired',n,dict(counts),'seconds',round(time.monotonic()-t0,1),flush=True)

def parse_bars(raw,step):
    rows={}
    for k in raw:
        ts=int(k[0]); o,h,l,c=map(float,k[1:5])
        if ts%step or int(k[6])!=ts+step-1 or ts in rows or not all(math.isfinite(x) and x>0 for x in (o,h,l,c)) or not l<=min(o,c)<=max(o,c)<=h: raise ValueError('invalid or duplicate OHLC')
        rows[ts]=(o,h,l,c)
    return rows

def guide(entry,hours,prior):
    if len(prior)<100: raise ValueError('fewer than 100 pre-entry hourly bars')
    return .5*float(np.mean([(h-l)/c for o,h,l,c in prior]))*math.sqrt(hours)*entry

def funding_cost(raw, entry, opened, exit_at):
    total=0.
    for r in raw:
        at=int(r['fundingTime'])
        if not opened < at <= exit_at: continue
        rate=float(r['fundingRate']); mark=float(r.get('markPrice') or 0)
        if not math.isfinite(rate) or not math.isfinite(mark) or mark<=0: raise ValueError('missing/invalid funding mark')
        # Exit at exact funding instant is ambiguous; positive charge only.
        if at==exit_at and rate<0: continue
        total+=rate*mark/entry
    return total

def replay(entry,opened,due,bars,emergency,step,rule):
    if rule not in ('original','guide','ladder'): raise ValueError(rule)
    stop=emergency if rule=='original' else entry-step
    tp2=entry+2*step;tp3=entry+3*step
    first=opened//FIVE*FIVE; time_at=(due+FIVE-1)//FIVE*FIVE
    armed=0
    for at in range(first,time_at,FIVE):
        o,h,l,c=bars[at]
        partial=at<opened
        if l<=stop:
            px=stop if partial else min(o,stop)
            # Intrabar crossing time unknown; use end-of-bar for conservative positive funding convention.
            # If gap through a stop, exact execution model is opening print.
            ex_at=min(at+FIVE,time_at) if partial or o>stop else at
            return dict(exit=px,at=ex_at,why='stop_partial_unknown' if partial else 'stop',armed=armed)
        if rule=='ladder' and not partial:
            # Old stop checked FIRST, including a candle that simultaneously reaches the next target.
            nxt=3 if h>=tp3 else 2 if h>=tp2 else 0
            if nxt>armed:
                armed=nxt; stop=max(stop,entry+(armed-1)*step)
                # Ratchet is only effective at the next bar, no same-bar retroactive execution.
    return dict(exit=bars[time_at][0],at=time_at,why='time',armed=armed)

def assess(t, raw):
    out={'id':t['id'],'sym':t['sym'],'opened':t['opened'],'recorded_result':t['recorded_result']}
    if raw.get('status')!='ok': return dict(out,status='unscorable_fetch',reason=raw.get('error','unknown'))
    try:
        entry=float(t['entry']); opened,due,fill=ms(t['opened']),ms(t['due']),ms(t['entry_bar'])
        if entry<=0 or due<=opened or not 0<float(t['emergency'])<entry: raise ValueError('invalid entry/due/emergency')
        hr=parse_bars(raw['hour'],HOUR)
        b=parse_bars(raw['five'],FIVE)
        if fill not in hr: raise ValueError('recorded fill-hour missing')
        o,hi,lo,c=hr[fill]
        if not lo<=entry<=hi: raise ValueError('recorded limit outside Binance model fill-hour range')
        prior_times=sorted(x for x in hr if opened-14*24*HOUR<=x and x+HOUR<=opened)
        if len(prior_times)<100 or any(y-x!=HOUR for x,y in zip(prior_times,prior_times[1:])): raise ValueError('missing/gappy 14-day hourly history')
        if prior_times[-1]+HOUR!=opened//HOUR*HOUR: raise ValueError('latest pre-entry hourly bar missing')
        step=guide(entry,(due-opened)/HOUR,[hr[x] for x in prior_times])
        if not 0<step<entry: raise ValueError('unsupported guide stop distance')
        all_times=list(range(opened//FIVE*FIVE, ((due+FIVE-1)//FIVE)*FIVE+1,FIVE))
        if any(x not in b for x in all_times): raise ValueError('missing 5m interval or timeout bar')
        funding=raw['funding']
        # A successful endpoint with no observations over a full eight-hour convention
        # cannot justify a zero-funding estimate for a historical derivative.
        if due-opened>=8*HOUR and not funding: raise ValueError('funding history unavailable over >=8h')
        if len({int(x['fundingTime']) for x in funding})!=len(funding): raise ValueError('duplicate funding rows')
        result={}
        for rule in ('original','guide','ladder'):
            z=replay(entry,opened,due,b,float(t['emergency']),step,rule)
            gross=z['exit']/entry-1
            f=funding_cost(funding,entry,opened,z['at'])
            result[rule]=dict(z,gross=gross,funding=f,net=gross-COST-f)
        out.update(status='scored_source_unverified',step=step,time_open_ms=opened,source_fill_range=[lo,hi],result=result)
    except (ValueError,KeyError,TypeError,IndexError) as e: out.update(status='unscorable_input',reason=str(e))
    return out

def stats(rows,rule):
    r=np.array([x['result'][rule]['net'] for x in rows],dtype=float)
    if not len(r):return {'n':0}
    return dict(n=len(r),avg_pct=100*float(r.mean()),win_pct=100*float((r>0).mean()),worst_pct=100*float(r.min()),median_pct=100*float(np.median(r)),arithmetic_total_pct=100*float(r.sum()),stop_count=sum(x['result'][rule]['why'].startswith('stop') for x in rows))
def paired(rows,a,b):
    if not rows:return {'n':0}
    d=np.array([x['result'][a]['net']-x['result'][b]['net'] for x in rows])
    weeks=collections.defaultdict(float); m=float(d.mean())
    for x,v in zip(rows,d):
        w=pd.Timestamp(x['opened']).isocalendar();weeks[(w.year,w.week)]+=float(v-m)
    den=math.sqrt(sum(x*x for x in weeks.values()))
    return dict(n=len(d),delta_mean_pct=100*m,better_pct=100*float((d>0).mean()),week_count=len(weeks),cluster_t=(m*len(d)/den if den>0 and len(weeks)>1 else None))
def score(trades):
    rows=[]
    for t in trades:
        p=P/'source'/f"{t['id']}.json"
        rows.append(assess(t,read_json(p)) if p.exists() else dict(id=t['id'],sym=t['sym'],opened=t['opened'],status='unscorable_not_fetched'))
    ok=[x for x in rows if x['status']=='scored_source_unverified']
    ok.sort(key=lambda x:x['opened'])
    # Split fixed complete cohort by entry timestamp, not successful score subset.
    ordered=sorted(trades,key=lambda x:x['opened']);mid=ordered[len(ordered)//2]['opened']
    summary={'universe':len(trades),'scored':len(ok),'unscorable':dict(collections.Counter(x.get('reason',x['status']) for x in rows if x not in ok)),'cost_roundtrip':COST,'mid_split':mid}
    for name,subset in [('all',ok),('first',[x for x in ok if x['opened']<mid]),('second',[x for x in ok if x['opened']>=mid])]:
        summary[name]={rule:stats(subset,rule) for rule in ('original','guide','ladder')}
        summary[name]['ladder_vs_original']=paired(subset,'ladder','original')
        summary[name]['ladder_vs_guide']=paired(subset,'ladder','guide')
        summary[name]['guide_vs_original']=paired(subset,'guide','original')
        summary[name]['tp2_or_tp3_armed']=sum(x['result']['ladder']['armed']>=2 for x in subset)
        summary[name]['tp3_armed']=sum(x['result']['ladder']['armed']>=3 for x in subset)
    # Compare source-unverified benchmark with recorded paper return, not exact fill.
    if ok:summary['recorded_paper_avg_scored_pct']=100*float(np.mean([x['recorded_result'] for x in ok]))
    write_json(P/'paired_score.json',dict(summary=summary,rows=rows))
    print(json.dumps(summary,indent=2))

def self_test():
    e=100.; s=2.; a=0; due=3*FIVE
    def row(o,h,l,c):return (o,h,l,c)
    b={0:row(100,105,99,104),FIVE:row(104,104.5,101,102),2*FIVE:row(102,103,101,102),3*FIVE:row(102,103,101,102)}
    assert replay(e,a,due,b,50,s,'ladder')['exit']==102
    assert replay(e,a,due,b,50,s,'guide')['why']=='time'
    # Price touches TP3 and falls below original guide in same candle: stop first.
    b[0]=row(100,108,97,104)
    assert replay(e,a,due,b,50,s,'ladder')['exit']==98
    # TP3 in first candle, gap through TP2 at next open: worse opening print.
    b[0]=row(100,107,99,106);b[FIVE]=row(101,104,99,100)
    assert replay(e,a,due,b,50,s,'ladder')['exit']==101
    # No arming from a partial entry candle; another full bar does not hit TP2.
    b[0]=row(100,107,99,106);b[FIVE]=row(102,103,99,100)
    assert replay(e,1000,due,b,50,s,'ladder')['armed']==0
    # Touching only TP1 doesn't ratchet.
    b[0]=row(100,103,99,102)
    assert replay(e,a,due,b,50,s,'ladder')['armed']==0
    # Funding after exit excluded.
    assert funding_cost([dict(fundingTime=FIVE,fundingRate='.001',markPrice='100'),dict(fundingTime=2*FIVE,fundingRate='.002',markPrice='100')],100,0,FIVE)==.001
    # Guide step uses causal hours and 14-day normal range.
    assert math.isclose(guide(100,24,[(100,101,99,100)]*100),math.sqrt(24))
    print('7 synthetic assertions passed.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--prepare',help='local copy of the exact frozen paper state Git blob');p.add_argument('--self-test',action='store_true');p.add_argument('--fetch',action='store_true');p.add_argument('--score',action='store_true');args=p.parse_args()
    if args.prepare:prepare(args.prepare)
    if args.self_test:self_test()
    if args.fetch or args.score:
        trades=read_json(P/'paper_snapshot.json')['trades']
        if args.fetch:fetch(trades)
        if args.score:score(trades)
