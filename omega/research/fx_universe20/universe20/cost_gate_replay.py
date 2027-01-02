"""Paper-only paired quote gate and account-risk sizing; fixed baseline and signals."""
from pathlib import Path
import json, numpy as np,pandas as pd
import suite
base=suite.base
H=base.H; DAY=base.DAY; FIVE=base.FIVE; SEC=10**9
ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/'cost_gate_windows.json').read_text())

def gate_index(t,b,a,when,side,risk_frac,slip,gate):
    i=int(np.searchsorted(t,when+3*SEC))
    if i>=len(t) or t[i]>when+60*SEC:return None,'missed'
    entry=a[i]+slip if side==1 else b[i]-slip
    # Gate on the first eligible quote, not on a subsequent narrower quote.
    if gate:
        if (a[i]-b[i]+2*slip)>0.10*entry*risk_frac:return None,'rejected'
        i=int(np.searchsorted(t,t[i]+SEC))
        if i>=len(t) or t[i]>when+60*SEC:return None,'missed'
    return i,'accepted'

def intended(t,b,a,fastB,fastA,sig,slip,gate):
    picked=[]; next_ok=0; missed=0; rejected=0; skipped_embargo=0
    for when,side,risk_frac in sig:
        if when<next_ok:skipped_embargo+=1;continue
        i,status=gate_index(t,b,a,when,side,risk_frac,slip,gate)
        if status=='rejected':rejected+=1;continue
        if status=='missed':missed+=1;continue
        entry=(a[i]+slip) if side==1 else (b[i]-slip)
        risk=entry*risk_frac; stop=entry-side*risk
        deadline=when//DAY*DAY+20*H
        k=int(np.searchsorted(fastB['t'],when,side='right'))
        j=None;reason='timeout';max_r=0
        for q in range(k,len(fastB['t'])):
            end=int(fastB['t'][q])
            if end>deadline:break
            fb=fastB if side==1 else fastA
            use_high=end-FIVE>=t[i]
            mark=float(fb['close'][q])-side*slip
            if end==deadline or side*(mark-stop)<=0:
                j=int(np.searchsorted(t,end+3*SEC));reason='timeout' if end==deadline else 'stop';break
            if use_high:
                extreme=float(fb['hi'][q] if side==1 else fb['lo'][q])-side*slip
                n=min(3,max(0,int(np.floor(side*(extreme-entry)/risk+1e-10))))
                max_r=max(max_r,n)
                if n>=1:
                    new=entry+side*(max(0,n-1)*risk)
                    stop=max(stop,new) if side==1 else min(stop,new)
        if j is None:j=int(np.searchsorted(t,deadline+3*SEC))
        if j>=len(t) or t[j]>deadline+60*SEC or j<=i:missed+=1;continue
        picked.append(dict(when=int(when),side=side,i=i,j=j,entry=float(entry),risk=float(risk),reason=reason,max_r=max_r))
        next_ok=when+DAY
    return picked,dict(missed=missed,rejected=rejected,embargo=skipped_embargo)

def sizing(sym,equity,lev,entry,risk,bid,ask,slip,cap):
    original=equity/3*lev
    units=original if sym=='USDJPY' else original/entry
    if cap:
        # Conservative nominal loss denominator including observed entry spread and additional roundtrip slippage.
        # JPY-denominated loss converted at bid. Fractional contracts; broker minimums not modeled.
        distance=risk+ask-bid+2*slip
        cap_units=.01*equity*(bid if sym=='USDJPY' else 1.0)/distance
        units=min(units,cap_units)
    margin=units*(1 if sym=='USDJPY' else entry)/lev
    return units,margin

def simulate(sym,t,b,a,trades,lev,slip,cap):
    equity=10000.;peak=equity;dd=0.;closed=[];liq=0;daystart={};dayend={};nominal=[]
    for tr in trades:
        i,j,side,entry=tr['i'],tr['j'],tr['side'],tr['entry']
        units,margin=sizing(sym,equity,lev,entry,tr['risk'],b[i],a[i],slip,cap)
        nominal.append(100*units*(tr['risk']+a[i]-b[i]+2*slip)/(equity*(b[i] if sym=='USDJPY' else 1.0)))
        exitp=(b[i:j+1]-slip) if side==1 else(a[i:j+1]+slip)
        pnl=side*units*(exitp-entry)
        if sym=='USDJPY':pnl=pnl/np.where(pnl>=0,a[i:j+1],b[i:j+1])
        hits=np.flatnonzero(pnl<=-margin)
        n=int(hits[0]) if len(hits) else len(pnl)-1
        liquidated=bool(len(hits));liq+=int(liquidated)
        path=equity+pnl[:n+1];peaks=np.maximum.accumulate(np.r_[peak,path])[1:]
        dd=max(dd,float(np.max((peaks-path)/peaks)));peak=float(max(peak,np.max(path)))
        old=equity;equity=float(path[-1])
        day=pd.Timestamp(t[i],unit='ns',tz='UTC').strftime('%Y-%m-%d')
        daystart.setdefault(day,old);dayend[day]=equity
        closed.append(dict(date=day,return_pct=(equity/old-1)*100,pnl=float(pnl[n]),reason='isolated_margin_exhausted' if liquidated else tr['reason'],ratio=(a[i]-b[i]+2*slip)/tr['risk']))
        if equity<=0:break
    days={x:100*(dayend[x]/daystart[x]-1) for x in dayend}
    return dict(trades=len(closed),wins=sum(x['pnl']>0 for x in closed),return_pct=(equity/10000-1)*100,max_drawdown_pct=dd*100,liquidated=liq,best_day=max([0]+list(days.values())),worst_day=min([0]+list(days.values())),days_ge20=sum(x>=20 for x in days.values()),days=days,nominal_risk_max=max([0]+nominal),ordinary_trades=sum(x['ratio']<=.1 for x in closed),high_spread_trades=sum(x['ratio']>.1 for x in closed),ordinary_avg_pct=float(np.mean([x['return_pct'] for x in closed if x['ratio']<=.1])) if any(x['ratio']<=.1 for x in closed) else None,high_spread_avg_pct=float(np.mean([x['return_pct'] for x in closed if x['ratio']>.1])) if any(x['ratio']>.1 for x in closed) else None)

def run(period):
    plan=PLAN['periods'][period];folder=ROOT/period;start=int(pd.Timestamp(plan[2],tz='UTC').value);end=int(pd.Timestamp(plan[3],tz='UTC').value)
    results={'period':period,'symbols':{}}
    for sym in PLAN['assets']:
        try:t,b,a,qc=suite.load(sym,folder,plan[:2])
        except (ValueError,AssertionError,FileNotFoundError) as exc:
            results['symbols'][sym]={'qc_failed':str(exc),'rows':[]};print(period,sym,'QC FAIL',str(exc)[:240],flush=True);continue
        hr=base.aggregate(t,(b+a)/2,H);fb=base.aggregate(t,b,FIVE);fa=base.aggregate(t,a,FIVE)
        assert np.array_equal(fb['t'],fa['t'])
        sig=suite.signal(hr,fb,start,end);warm=t<start;stress=float(np.median((a[warm]+b[warm])/2)*.0001)
        rows=[]
        for bps,slip in [(0,0.),(1,stress)]:
            for fam in suite.FAMILIES:
                for gate in (False,True):
                    tr,counts=intended(t,b,a,fb,fa,sig[fam],slip,gate)
                    if not gate:
                        original,missed=base.intended(t,b,a,fb,fa,sig[fam],slip)
                        assert tr==original and counts['missed']==missed
                    for lev in PLAN['leverage']:
                        for cap in (False,True):
                            variant=('both' if cap else 'gate_only') if gate else ('cap_only' if cap else 'original')
                            r=simulate(sym,t,b,a,tr,lev,slip,cap)
                            if variant=='original':
                                a0=base.simulate(sym,t,b,a,tr,lev,slip)
                                for key in ['trades','wins','return_pct','max_drawdown_pct','liquidated','best_day','worst_day','days_ge20']:
                                    assert abs(a0[key]-r[key])<1e-8,(sym,period,fam,key,a0[key],r[key])
                            if cap:assert r['nominal_risk_max']<=1+1e-10
                            assert abs(100*(np.prod([1+x/100 for x in r['days'].values()])-1)-r['return_pct'])<1e-7
                            r.update(family=fam,variant=variant,leverage=lev,stress_bp_per_side=bps,candidates=len(sig[fam]),**counts)
                            rows.append(r)
        results['symbols'][sym]={'qc':qc,'rows':rows}
        print(period,sym,'rows',sum(x['rows'] for x in qc),'tests',len(rows),flush=True)
        (folder/'cost_gate_result.json').write_text(json.dumps(results,indent=2,allow_nan=False,default=lambda x:x.item()))
    (folder/'cost_gate_result.json').write_text(json.dumps(results,indent=2,allow_nan=False,default=lambda x:x.item()))

if __name__=='__main__':
    import sys
    for period in sys.argv[1:]:run(period)
