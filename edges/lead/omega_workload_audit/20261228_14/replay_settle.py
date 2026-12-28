"""Read-only, synthetic, exact AST extraction of paper broker and settle. No provider import/network."""
import sys,ast,importlib.util,json,types
from pathlib import Path
import pandas as pd
p=Path(__file__).parent
spec=importlib.util.spec_from_file_location("exact_core",p/"edges/bots/core.py")
core=importlib.util.module_from_spec(spec);sys.modules["exact_core"]=core;spec.loader.exec_module(core)
tree=ast.parse((p/"edges/bots/live.py").read_text())
# Extract exactly pure helpers + entire PaperBroker class, and settle method alone.
nodes=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in {"iso","ts","PaperBroker"}]
settle=next(n for n in next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="Runner").body if isinstance(n,ast.FunctionDef) and n.name=="settle")
shell=ast.fix_missing_locations(ast.ClassDef(name="FixtureRunner",bases=[],keywords=[],body=[settle],decorator_list=[],type_params=[]))
env=dict(pd=pd,tf_delta=core.tf_delta,C=types.SimpleNamespace(log=lambda *a,**k:None))
exec(compile(ast.Module(body=nodes+[shell],type_ignores=[]),"<exact paper-only AST>","exec"),env)
broker=env["PaperBroker"]();r=env["FixtureRunner"]();r.broker=broker
base=pd.Timestamp("2026-12-28T12:00:00Z")
idx=pd.date_range(base,periods=4,freq="1h")
position=dict(id="fixture",sym="TOY",strategy="fixture",side="long",entry_kind="market",entry_bar=base.isoformat(),entry=100.,stop_price=95.,tf="1h",exit_due=idx[2].isoformat())
def run(lows, closes, now, select=None):
    d=pd.DataFrame(dict(o=[100.,100.,102.,104.],h=[106.]*4,l=lows,c=closes),index=idx)
    if select is not None:d=d.iloc[select]
    broker.bars={"1h":{"TOY":d}}
    r.state=types.SimpleNamespace(orders={},positions={"fixture":position.copy()})
    out=[]
    r._close=lambda pid,price,reason,clock:out.append(dict(reason=reason,price=price,clock=clock.isoformat()))
    r._open_position=lambda *a:None
    r.settle(pd.Timestamp(now))
    return out
cases={}
cases["on_time_no_stop"]=run([99,99,94,99],[100,103,96,104],idx[2])
cases["late_same_path_post_deadline_stop"]=run([99,99,94,99],[100,103,96,104],idx[3]+pd.Timedelta(seconds=1))
cases["pre_deadline_stop"]=run([99,94,99,99],[100,103,102,104],idx[2])
cases["late_missing_timeout_bar_stale_close"]=run([99,99,99,99],[100,103,102,104],idx[3]+pd.Timedelta(seconds=1),[0,2,3])
cases["late_no_predeadline_close_uses_postdeadline_price"]=run([99,99,99,99],[100,103,102,104],idx[3]+pd.Timedelta(seconds=1),[2,3])
assert cases["on_time_no_stop"][0]["reason"]=="time" and cases["on_time_no_stop"][0]["price"]==103
assert cases["late_same_path_post_deadline_stop"][0]["reason"]=="stop" and cases["late_same_path_post_deadline_stop"][0]["price"]==95
assert cases["pre_deadline_stop"][0]["reason"]=="stop"
assert cases["late_missing_timeout_bar_stale_close"][0]["price"]==100
assert cases["late_no_predeadline_close_uses_postdeadline_price"][0]["price"]==104
result=dict(synthetic=True,exact_source_blob="5810167328194f188a0976cb2db0daca1da335ea",cases=cases,interpretation="Same toy path on-time versus late settle: a stop first reached after scheduled timeout can override the earlier timeout because check_position scans through now before the time exit; if timeout candle is absent, exit may use an older close or newest later close. This demonstrates code path only; it does not establish actual ledger incidence or venue fills. Candidate fix would bound stop scan at min(now,exit_due), settle chronological close clocks, and explicitly mark missing timeout price unresolved; retain original ledger. Test missing/final/limit fill same-bar ordering, catch-up guards and no hindsight before any patch.")
(p/"settle_result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
print(json.dumps(result,indent=2))
