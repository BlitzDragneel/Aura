"""Paper safety regression tests; synthetic prices and mocked state only."""
import datetime as dt
import json
import pandas as pd
import pytest
from edges.bots.live import PaperBroker
from edges.bots import live
from edges.alerts import paper_trades as P, levels, plans
from edges.watch import oi_move
from edges.tests_bots import fakes as F
from edges.tests_bots.test_runner import setup, MARKET

T = pd.Timestamp("2027-01-02T00:00:00Z")
STEP = pd.Timedelta("5min")

def position(side="long"):
    return dict(sym="TEST", side=side, tf="5m", entry_kind="market", entry_bar=T.isoformat(),
                exit_due=(T+3*STEP).isoformat(), entry=100., stop_price=90. if side=="long" else 110.)

def broker(side="long"):
    b=PaperBroker()
    d=pd.DataFrame({"o":[100,100,100,80 if side=="long" else 120],
                    "h":[101,101,102,121 if side=="short" else 101],
                    "l":[99,99,98,79 if side=="long" else 99],
                    "c":[100,100,101,80 if side=="long" else 120]},
                    index=pd.date_range(T,periods=4,freq=STEP))
    b.bars={"5m":{"TEST":d}}
    return b

@pytest.mark.parametrize("side",["long","short"])
def test_after_deadline_stop_cannot_override_timeout(side):
    b=broker(side);p=position(side)
    assert b.check_position(p,T+4*STEP)==(True,None,"")
    assert b.exit(p,T+4*STEP)==101.

@pytest.mark.parametrize("missing",["drop","nan","duplicate"])
def test_missing_deadline_never_falls_back(missing):
    b=broker();p=position();d=b.bars["5m"]["TEST"]
    if missing=="drop":d=d.drop(T+2*STEP)
    elif missing=="nan":d.loc[T+2*STEP,"c"]=float("nan")
    else:d=pd.concat([d,d.loc[[T+2*STEP]]])
    b.bars["5m"]["TEST"]=d
    assert b.exit(p,T+4*STEP) is None

def test_missing_deadline_keeps_runner_unsettled(monkeypatch,bots_home):
    fr=F.hourly()
    fr,at,st,clock,mkt=setup(monkeypatch,bots_home,MARKET,frame=fr)
    runner=live.Runner(mode="paper",market=mkt,now_fn=clock)
    runner.cycle()
    p=next(iter(runner.state.positions.values()))
    clock.at_close(fr.index[24])
    monkeypatch.setattr(runner.broker,"exit",lambda p,now:None)
    runner.cycle()
    assert p["settlement_pending"]=="missing_exact_deadline_bar" and not runner.state.d["closed"]
    monkeypatch.setattr(runner.broker,"exit",lambda p,now:100.)
    runner.settle(clock())
    assert len(runner.state.d["closed"])==1 and "settlement_pending" not in runner.state.d["closed"][0]

def raw_row(sym="1000PEPEUSDT"):
    return dict(id="test",strategy="upscout_watch",sym=sym,side="long",qty=1000.,entry=.00369869,
                stop_price=.00184935,target_price=.0045,exit_due="2027-01-03T00:00:00Z",
                entry_time=T.isoformat(),entry_acted_at=T.isoformat(),entry_now_price=.0037,
                entry_source="okx-swap",entry_now_source="okx-swap",entry_kind="market",
                exchange_ids={"paper":True})
def write(root,p,mode="paper"):
    (root/"home").mkdir(exist_ok=True)
    (root/"home"/"state.json").write_text(json.dumps(dict(mode=mode,positions={"test":p},closed=[])))

def test_multiplier_all_price_fields_and_labels(tmp_path):
    write(tmp_path,raw_row());row=P.bot_book(tmp_path)[0][0]
    assert row["entry"]==pytest.approx(.00000369869) and row["target"]==pytest.approx(.0000045)
    assert row["stop"]==pytest.approx(.00000184935)
    out=P.opened_line(row,T.to_pydatetime(),lv=levels.make(row,.01))
    assert "1000PEPEUSDT" in out and "Raw ledger entry 0.00369869" in out and "(/1000)" in out
    assert "BUY" not in out and "SELL" not in out and "not an executable quote" in out
    m=P.paper_entry_timing([row],[])["entry_clocks"][0]
    assert m["paper_price"]==.00369869 and m["quote_price"]==.0037 and m["display_multiplier"]==1000

def test_long_and_short_waiting_labels():
    o=dict(sym="1000PEPEUSDT",side="short",price=.00369869,ref_price=.0035,
           strategy="upscout_watch",expires_at="2027-01-03T00:00:00Z")
    t=P.orders_text([o],T.to_pydatetime())[0]
    assert "1000PEPEUSDT raw ledger quote 0.00369869" in t and "per-token display" in t
    assert "not an order instruction" in t and "SELL" not in t

def test_nonpaper_state_never_in_paper_book(tmp_path):
    write(tmp_path,raw_row(),mode="live")
    assert P.bot_book(tmp_path)==([],[])
    write(tmp_path,dict(raw_row(),exchange_ids={"paper":False}))
    assert P.bot_book(tmp_path)==([],[])
    write(tmp_path,dict(raw_row(),exchange_ids=[]))
    assert P.bot_book(tmp_path)==([],[])

def test_nan_price_is_not_rendered():
    for v in (float("nan"),float("inf"),-1.,True,None):
        assert P.price(v)=="?" and plans.px(v)=="?"

@pytest.mark.parametrize("side",["long","short"])
def test_guide_vs_actual_compact_alert(side):
    row=dict(rule="upscout_watch",market="TEST",side=side,entry=100.,
             stop=50. if side=="long" else 150.,stop_far=True,target=None,
             due=(T+STEP).isoformat(),opened=T.isoformat())
    msg=levels.short(row,levels.make(row,.1),lambda x:"time")
    assert "actual emergency stop" in msg and "guide stop" in msg and msg.count("guide only")==3

def test_oi_empty_input_no_crash():
    assert oi_move.signal(pd.Series(dtype=float),pd.DataFrame()) is None

@pytest.mark.parametrize("missing",[False,True])
def test_oi_timeout_at_open_not_later_extreme(tmp_path,monkeypatch,missing):
    bar=int(T.timestamp()*1000); due=bar+16*oi_move.M15
    ob=dict(bar=bar-oi_move.M15,entry_t=bar,entry=100.,dir=1,stop=90.,target=110.,atr=3.)
    (tmp_path/"watch").mkdir()
    (tmp_path/"watch"/"oi_move_okx_XAU.json").write_text(json.dumps(dict(open=ob,closed=[],last_bar=bar)))
    ix=[bar+i*oi_move.M15 for i in range(18) if not (missing and i==16)]
    df=pd.DataFrame(dict(o=100.,h=101.,l=99.,c=100.),index=ix)
    if not missing: df.loc[due]=[103.,120.,80.,90.]   # after open, both levels touched
    else: df.loc[due+oi_move.M15]=[80.,120.,75.,90.]
    monkeypatch.setattr(oi_move,"candles",lambda *a:df)
    monkeypatch.setattr(oi_move,"oi_history",lambda *a:(pd.Series([1.],index=[bar]),"okx"))
    monkeypatch.setattr(oi_move,"signal",lambda *a:None)
    _,state=oi_move.step("XAU",tmp_path,None)
    if missing:
        assert state["open"]["settlement_pending"]=="missing_exact_deadline_bar" and not state["closed"]
    else:
        assert state["closed"][0]["why"]=="time" and state["closed"][0]["exit"]==103.

def test_limit_missing_eligible_bar_refuses_later_hit():
    b=broker()
    o=dict(sym="TEST",tf="5m",side="long",signal_bar=T.isoformat(),valid_for_bars=3,
           price=90.,qty=1.,expires_at=(T+4*STEP).isoformat(),written_at=(T+STEP).isoformat())
    b.bars["5m"]["TEST"]=b.bars["5m"]["TEST"].drop(T+STEP)
    assert b.entry_status(o,T+4*STEP)=={"state":"expired","reason":"missing_entry_path"}

def test_missing_stop_path_cannot_certify_timeout():
    b=broker();p=position();b.bars["5m"]["TEST"]=b.bars["5m"]["TEST"].drop(T+STEP)
    assert b.check_position(p,T+4*STEP)==(True,None,"missing_stop_path")

def test_paper_kill_uses_current_bar_not_scheduled_deadline():
    b=broker();p=position()
    assert b.kill_price(p,T+2*STEP)==100.
    assert b.kill_price(p,T+8*STEP) is None

def test_paper_kill_calls_own_reference_before_deadline(monkeypatch,bots_home):
    fr=F.hourly()
    fr,at,st,clock,mkt=setup(monkeypatch,bots_home,MARKET,frame=fr)
    runner=live.Runner(mode="paper",market=mkt,now_fn=clock)
    runner.cycle()
    assert runner.state.positions
    monkeypatch.setattr(runner.broker,"exit",lambda *a: (_ for _ in ()).throw(AssertionError("timeout path during kill")))
    out=runner.kill()
    assert len(out["closed"])==1 and runner.state.d["closed"][-1]["exit_reason"]=="kill"

def test_explicit_cross_mode_state_rejected_before_market_or_broker(monkeypatch,bots_home):
    from edges.bots.state import State
    state=State();state.d["mode"]="paper"
    state.d["positions"]["p"]={"exchange_ids":{"paper":True}}
    monkeypatch.setattr(live,"MarketData",lambda *a,**k: (_ for _ in ()).throw(AssertionError("must not instantiate")))
    with pytest.raises(SystemExit,match="execution mode"):
        live.Runner(mode="testnet",state=state)

def test_unknown_source_mismatch_no_paper_result():
    b=broker();p=dict(position(),entry_source="first")
    b.bars["5m"]["TEST"].attrs["source"]="other"
    assert b.check_position(p,T+4*STEP)==(True,None,"source_mismatch")
    assert b.exit(p,T+4*STEP) is None

def test_oi_gapped_price_bars_rejected():
    t=int(T.timestamp()*1000)
    ix=[t+i*oi_move.M15 for i in range(18) if i!=3]
    k=pd.DataFrame(dict(o=100.,h=101.,l=99.,c=100.),index=ix)
    assert oi_move.signal(pd.Series([1.],index=[ix[-1]]),k) is None

def test_waiting_summary_hides_nonpaper(tmp_path):
    write(tmp_path,raw_row(),mode="testnet")
    f=tmp_path/"home"/"state.json";j=json.loads(f.read_text())
    j["orders"]={"o":dict(id="o",side="long",kind="limit",sym="1000PEPEUSDT",price=.003,strategy="upscout_watch",expires_at="2027-01-03T00:00:00Z")}
    f.write_text(json.dumps(j))
    assert not any("1000PEPEUSDT" in x for x in P.waiting_for(tmp_path,T.to_pydatetime()))

def test_standalone_crossmode_kill_refused_before_broker(monkeypatch,bots_home):
    from edges.bots.state import State
    state=State();state.d["mode"]="paper";state.d["positions"]["p"]={"exchange_ids":{"paper":True}};state.save()
    monkeypatch.setattr(live,"BinanceFutures",lambda *a,**k: (_ for _ in ()).throw(AssertionError("no broker allowed")))
    with pytest.raises(SystemExit,match="execution mode"):
        live.standalone_kill(mode="live")
