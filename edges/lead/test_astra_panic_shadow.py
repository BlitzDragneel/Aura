"""Synthetic-only end-to-end fixture; no actual market data or account."""
import copy, json, pathlib, subprocess, sys, tempfile
from astra_panic_shadow import *

now='2026-12-26T22:00:00Z'
opened='2026-12-25T21:00:00Z'; due='2026-12-26T21:00:00Z'
p=dict(id='x',strategy='panic_h1',sym='EXAMPLEUSDT',side='long',entry=100.,entry_time=opened,entry_acted_at=opened,entry_bar='2026-12-25T20:00:00Z',exit_due=due,stop_price=50.,entry_kind='limit',exchange_ids={'paper':True},status='closed')
L=dict(opened=opened,levels=dict(entry=100.,stop=98.,tp=[102.,104.,106.],side=1,emergency=50.,stop_kind='emergency',goal_own=False))
v=dict(paper_id='x',symbol='EXAMPLEUSDT',venue='binance',instrument='EXAMPLEUSDT',market_type='linear_perpetual',source_record_ref='synthetic',confirmed_paper_fill=True,reachable_entry_price=100.,guide_frozen_at=opened,signal_recorded_at=opened,quote_at=opened)
def paper(*ps):return dict(positions={},closed=list(ps))
def lv(l=L):return {'trades':{'x':l}}
def valid():return enroll(new_ledger(),paper(p),lv(),now,{'x':v})
a=epoch(opened);end=epoch(due)
b=[dict(open_ms=x,o=100.,h=101.,l=99.,c=100.) for x in range(a,end+1,FIVE)]
b[0].update(h=105.,c=104.)
b[1].update(o=104.,h=105.,l=101.,c=102.)
e=dict(id='x',venue='binance',instrument='EXAMPLEUSDT',market_type='linear_perpetual',complete_through='2026-12-26T21:05:00Z',funding_complete=True,source_ref='synthetic',candles=b,funding=[dict(fundingTime=a+8*3600000,fundingRate='0.001',markPrice='100')])

# Enrollment only uses post-freeze Panic H1 paper IDs; repeated snapshots are idempotent.
old=dict(p,id='old',entry_time='2026-12-24T21:00:00Z',entry_acted_at='2026-12-24T21:00:00Z')
other=dict(p,id='other',strategy='upscout')
J=enroll(new_ledger(),paper(p,old,other),lv(),now)
assert len(J['entries'])==1 and J['entries']['x']['outcome_status']=='pending_provenance'
J=enroll(J,paper(p),lv(),now,{'x':v})
assert len(J['entries'])==1 and J['entries']['x']['outcome_status']=='awaiting_market_evidence'
# Complete paired score, guide vs ladder distinct, paper gate holds.
score_one(J['entries']['x'],e,now)
r=J['entries']['x'];assert r['outcome_status']=='scored_paper' and r['score']['result']['ladder']['exit']==102. and r['score']['result']['guide']['exit']==100.
assert report(J,now)['minimum_60_trades_and_12_weeks_met'] is False
assert 'ladder' not in report(J,now)
first=copy.deepcopy(r['score']);score_one(r,e,now);assert r['score']==first
# Immutable changes and mismatched evidence do not rewrite scores.
changed=copy.deepcopy(e);changed['source_ref']='replacement';score_one(r,changed,now)
assert r['score']==first and r['outcome_status']=='conflict'
# Missing candle, source mismatch, no funding coverage, or not yet finalized.
for bad,kind in [(dict(e,candles=b[1:]),'missing candle'),(dict(e,venue='okx'),'source evidence'),(dict(e,funding_complete=False),'not finalized'),(dict(e,funding=[]),'missing or duplicate funding')]:
    r=valid()['entries']['x'];score_one(r,bad,now);assert r['outcome_status']=='awaiting_market_evidence' and kind in r['evidence_issue']
r=valid()['entries']['x'];score_one(r,e,'2026-12-26T21:00:00Z');assert r['outcome_status']=='awaiting_market_evidence'
# Late/recovered events or retroactively assigned guide cannot enter scored cohort.
late=dict(p,entry_acted_at='2026-12-25T21:05:00Z')
r=enroll(new_ledger(),paper(late),lv(),now,{'x':v})['entries']['x'];assert any('stale/recovered' in i for i in r['issues'])
later=copy.deepcopy(L);later['set_later']='2026-12-25T21:05:00Z'
r=enroll(new_ledger(),paper(p),lv(later),now,{'x':v})['entries']['x'];assert r['outcome_status']=='pending_provenance'
# Non-paper and future rows are retained as unknown, never scored.
r=enroll(new_ledger(),paper(dict(p,exchange_ids={'paper':False})),lv(),now,{'x':v})['entries']['x'];assert 'not explicitly paper' in r['issues']
r=enroll(new_ledger(),paper(p),lv(),'2026-12-25T20:45:00Z',{'x':v})['entries']['x'];assert 'entry after observation timestamp' in r['issues']
# A missing timestamp does not disappear; revised immutable terms conflict.
r=enroll(new_ledger(),paper(dict(p,entry_time=None)),lv(),now)['entries']['x'];assert r['outcome_status']=='pending_provenance'
J=valid();J=enroll(J,paper(dict(p,entry=101.)),lv(),now,{'x':v});assert J['entries']['x']['outcome_status']=='conflict'
# Actual offline CLI entry point writes/reloads only separate shadow ledger; inputs unchanged.
with tempfile.TemporaryDirectory() as td:
    z=pathlib.Path(td);pp=z/'paper.json';ll=z/'levels.json';pr=z/'prov.json';ev=z/'evidence.json';ld=z/'shadow.json'
    for path,data in [(pp,paper(p)),(ll,lv()),(pr,{'x':v}),(ev,{'x':e})]:save(path,data)
    before={x:x.read_bytes() for x in (pp,ll,pr,ev)}
    cmd=[sys.executable,str(pathlib.Path(__file__).with_name('astra_panic_shadow.py')),'--ledger',str(ld),'--paper',str(pp),'--levels',str(ll),'--now',now,'--provenance',str(pr),'--evidence',str(ev)]
    for i in range(2):
        result=json.loads(subprocess.check_output(cmd));assert result['scored']==1 and result['enrolled']==1
    assert all(x.read_bytes()==v for x,v in before.items())
print('19+ synthetic checks passed, including actual CLI/reload, unknown/stale/gaps/conflicts, score immutability and no input writes.')
