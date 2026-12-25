"""Offline prospective Panic H1 shadow tracker. No network, orders, alerts or broker.
Input: OMEGA paper book + immutable alert-level JSON, optionally a separately
auditable provenance map and normalized verified market evidence. Unknown inputs
remain enrolled/pending. Report is diagnostic, never an order instruction.
"""
import argparse, collections, copy, hashlib, json, math, os, pathlib, tempfile
from datetime import datetime, timezone
from astra_panic_tp_ladder_replay import replay, funding_cost, FIVE, COST

FREEZE='2026-12-25T20:32:00Z'
VERSION='panic-h1-tp-ladder-v1'
RULES=('original','guide','ladder')
def epoch(x):
    if not isinstance(x,str): raise ValueError('timestamp missing')
    d=datetime.fromisoformat(x.replace('Z','+00:00'))
    if d.tzinfo is None: raise ValueError('timestamp not timezone-aware')
    return int(d.timestamp()*1000)
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def read(path): return json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
def save(path,data):
    path=pathlib.Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    f=tempfile.NamedTemporaryFile(dir=path.parent,delete=False,mode='w',encoding='utf-8')
    try:
        with f: json.dump(data,f,sort_keys=True,indent=2,allow_nan=False); f.write('\n')
        os.replace(f.name,path)
    finally:
        if os.path.exists(f.name):os.unlink(f.name)
def new_ledger():
    return {'version':VERSION,'freeze':FREEZE,'paper_only':True,'entries':{}}
def finite(x):
    return isinstance(x,(float,int)) and not isinstance(x,bool) and math.isfinite(x)
def terms(p):
    return {k:p.get(k) for k in ('sym','side','entry','entry_time','entry_acted_at','entry_bar','exit_due','stop_price','entry_kind')}
def normalize_levels(l):
    if not isinstance(l,dict) or not isinstance(l.get('levels'),dict):return None
    L=l['levels']
    return {'entry':L.get('entry'),'stop':L.get('stop'),'tp':L.get('tp'),'side':L.get('side'),'emergency':L.get('emergency'),'stop_kind':L.get('stop_kind'),'goal_own':L.get('goal_own'),'set_later':l.get('set_later'),'opened':l.get('opened')}
def problems(row):
    a,L,v=row['terms'],row.get('levels'),row.get('provenance') or {}
    issues=[]
    if row.get('conflict'):issues.append('immutable record conflict')
    if row.get('future_record'):issues.append('entry after observation timestamp')
    if row.get('not_paper'):issues.append('not explicitly paper')
    try:
        intended=epoch(a['entry_time']); due=epoch(a['exit_due'])
        actual=epoch(a.get('entry_acted_at'))
        if intended<epoch(FREEZE) or actual<epoch(FREEZE):issues.append('pre-freeze event')
        if due<=actual:issues.append('timeout before arrival')
        if not 0<=actual-epoch(a['entry_bar'])-3600000<=180000:issues.append('stale/recovered event (>3 minutes past fill-bar close)')
    except (ValueError,KeyError,TypeError):issues.append('missing verified entry/acted/due/bar timestamps')
    if not isinstance(L,dict):issues.append('immutable guide levels absent')
    else:
        try:
            e=a['entry'];s=L['stop'];tp=L['tp'];step=e-s
            if epoch(L['opened'])!=epoch(a['entry_acted_at']) or not all(finite(x) for x in (e,s,step,L['emergency'],a['stop_price'],*tp)) or len(tp)!=3 or not 0<s<e or L['side']!=1 or a['side']!='long' or L['goal_own'] is not False or L['stop_kind']!='emergency' or L['set_later'] or L['entry']!=e or L['emergency']!=a['stop_price'] or not all(math.isclose(tp[i],e+(i+1)*step,rel_tol=1e-10) for i in range(3)):
                issues.append('guide terms invalid, deferred, or inconsistent')
        except (TypeError,KeyError,IndexError,ValueError):issues.append('guide terms invalid')
    if not (v.get('venue') in ('binance','okx','gate') and v.get('market_type')=='linear_perpetual' and isinstance(v.get('instrument'),str) and v.get('instrument') and v.get('source_record_ref') and v.get('confirmed_paper_fill') is True):
        issues.append('exact venue/instrument/paper fill provenance absent')
    else:
        try:
            entry=a['entry']; price=v.get('reachable_entry_price')
            if not finite(price) or price>entry or price<=0:issues.append('planned price unverified as reachable for long')
            if epoch(v['guide_frozen_at'])>epoch(a['entry_acted_at']):issues.append('guide levels frozen after entry')
            if epoch(v['signal_recorded_at'])>epoch(a['entry_acted_at']):issues.append('signal recorded after entry')
            if epoch(v['quote_at'])!=epoch(a['entry_acted_at']):issues.append('reachable quote is not timestamp-matched')
            if v.get('paper_id')!=row['id'] or v.get('symbol')!=a['sym']:issues.append('provenance does not match paper ID/symbol')
        except (ValueError,KeyError,TypeError):issues.append('provenance timestamps missing')
    return sorted(set(issues))
def enroll(ledger,paper,levels,now,provenance=None):
    if ledger.get('version')!=VERSION or not ledger.get('paper_only'):raise ValueError('wrong shadow ledger/version')
    prov=provenance or {}; seen=epoch(now)
    by={}
    # Include every record with the right strategy, do not silently count missing timestamps as old.
    for p in list(paper.get('positions',{}).values())+list(paper.get('closed',[])):
        if p.get('strategy')!='panic_h1':continue
        pid=p.get('id')
        if not isinstance(pid,str) or not pid:raise ValueError('Panic H1 record missing ID')
        try:
            intended=epoch(p['entry_time'])
            acted=epoch(p.get('entry_acted_at') or p['entry_time'])
            if max(intended,acted)<epoch(FREEZE):continue
        except (ValueError,KeyError,TypeError):pass
        t=terms(p)
        if pid in by and by[pid]!=t:
            raise ValueError('duplicate conflicting paper ID in one snapshot')
        by[pid]=t
        is_paper=(p.get('exchange_ids') or {}).get('paper') is True
        lv=normalize_levels((levels.get('trades')or{}).get(pid))
        ev=prov.get(pid)
        row=ledger['entries'].get(pid)
        if row is None:
            row={'id':pid,'terms':t,'terms_hash':digest(t),'first_seen':now,'not_paper':not is_paper,'levels':lv,'provenance':ev,'outcome_status':'pending'}
            ledger['entries'][pid]=row
        else:
            if row['terms']!=t or row.get('not_paper')!= (not is_paper):row['conflict']=True
            for k,v in [('levels',lv),('provenance',ev)]:
                if v is None:continue
                if row.get(k) is None:row[k]=v
                elif row[k]!=v:row['conflict']=True
        row['last_seen']=now;row['source_state']=p.get('status')
        try:
            if max(epoch(t['entry_time']),epoch(t.get('entry_acted_at') or t['entry_time']))>seen:row['future_record']=True
        except (ValueError,KeyError,TypeError):pass
        row['issues']=problems(row)
        if row['issues']:row['outcome_status']='conflict' if row.get('conflict') else 'pending_provenance'
        elif row.get('score') is None:
            row['outcome_status']='awaiting_timeout' if seen<epoch(t['exit_due']) else 'awaiting_market_evidence'
    ledger['last_checked_at']=now
    return ledger

def score_one(row,path,now):
    """Score only supplied, provenance-matched finalized market evidence; no API calls.
    Evidence: id, venue, instrument, market_type, complete_through, funding_complete,
    source_ref, candles[{open_ms,o,h,l,c}], funding[official fundingTime, rate, markPrice].
    """
    row['issues']=problems(row)
    if row['issues']:row['outcome_status']='conflict' if row.get('conflict') else 'pending_provenance';return row
    a,v,L=row['terms'],row['provenance'],row['levels']
    opened,due=epoch(a['entry_acted_at']),epoch(a['exit_due'])
    end=(due+FIVE-1)//FIVE*FIVE
    try:
        if path['id']!=row['id'] or any(path.get(k)!=v.get(k) for k in ('venue','instrument','market_type')):raise ValueError('source evidence does not match paper instrument')
        if not path.get('source_ref') or path.get('funding_complete') is not True or epoch(path['complete_through'])<end+FIVE or epoch(now)<end+FIVE:raise ValueError('price/funding evidence not finalized')
        b={}
        for k in path['candles']:
            at=k['open_ms'];o,h,l,c=(k[x] for x in 'ohlc')
            if not isinstance(at,int) or at%FIVE or at in b or not all(finite(x) and x>0 for x in (o,h,l,c)) or not l<=min(o,c)<=max(o,c)<=h:raise ValueError('invalid/duplicate candle')
            b[at]=(o,h,l,c)
        if any(x not in b for x in range(opened//FIVE*FIVE,end+1,FIVE)):raise ValueError('missing candle interval')
        f=path['funding']
        if not isinstance(f,list) or len({int(x['fundingTime']) for x in f})!=len(f) or (due-opened>=8*3600000 and not f):raise ValueError('missing or duplicate funding evidence')
        e=a['entry'];step=e-L['stop'];r={}
        for rule in RULES:
            z=replay(e,opened,due,b,a['stop_price'],step,rule)
            z['gross']=z['exit']/e-1; z['funding']=funding_cost(f,e,opened,z['at']);z['net']=z['gross']-COST-z['funding']
            r[rule]=z
        score={'evidence_hash':digest(path),'terms_hash':row['terms_hash'],'levels_hash':digest(L),'result':r}
        if row.get('score') is not None and row['score']!=score:
            row['conflict']=True;row['outcome_status']='conflict';row['evidence_issue']='immutable score revised; preserve original';return row
        row['score']=score;row['outcome_status']='scored_paper';row.pop('evidence_issue',None)
    except (KeyError,TypeError,ValueError,IndexError) as err:
        row['evidence_issue']=str(err)
        if row.get('score'):row['conflict']=True;row['outcome_status']='conflict'
        else:row['outcome_status']='awaiting_market_evidence'
    return row

def report(ledger,now):
    rows=list(ledger['entries'].values());s=[x for x in rows if x['outcome_status']=='scored_paper' and x.get('score')]
    statuses=dict(collections.Counter(x['outcome_status'] for x in rows))
    # No candidate result until frozen minimum count and elapsed observation window.
    mature=len(s)>=60 and epoch(now)-epoch(FREEZE)>=12*7*24*3600000
    out={'version':VERSION,'paper_only':True,'checked_at':now,'enrolled':len(rows),'statuses':statuses,'scored':len(s),'unscored':len(rows)-len(s),'issues':dict(collections.Counter(k for x in rows for k in x.get('issues',[]))),'minimum_60_trades_and_12_weeks_met':mature,'promotion':'not authorized; peer review required'}
    if mature:
        for rule in RULES:
            n=[x['score']['result'][rule]['net'] for x in s]
            out[rule]={'mean_net':sum(n)/len(n),'win_rate':sum(v>0 for v in n)/len(n),'worst':min(n)}
        # Missing or conflicted entries preclude a complete-cohort verdict.
        out['coverage_complete']=(len(s)==len(rows));out['incremental_inference']='requires separate week-clustered reproducible review, not automatic promotion'
    return out

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--ledger',required=True);p.add_argument('--paper',required=True);p.add_argument('--levels',required=True);p.add_argument('--now',required=True);p.add_argument('--provenance');p.add_argument('--evidence');a=p.parse_args()
    q=pathlib.Path(a.ledger);led=read(q) if q.exists() else new_ledger()
    led=enroll(led,read(a.paper),read(a.levels),a.now,read(a.provenance) if a.provenance else {})
    if a.evidence:
        for pid,path in read(a.evidence).items():
            if pid not in led['entries']:raise ValueError('unregistered paper ID')
            score_one(led['entries'][pid],path,a.now)
    save(q,led);print(json.dumps(report(led,a.now),indent=2))
if __name__=='__main__':main()
