"""Offline research-only fixture replay of PR17 frozen source. No network, price data or sending.
Usage: python astra_freshness_replay.py paper_trades.py alerts.py result.json
Inputs are exact source files at merge 0e0075210f309e16bb10b0849449c41ae2face49.
The reference gate is a proposal, not a production patch or executable trade decision.
"""
import ast, datetime as dt, hashlib, json, math, sys, tempfile
from pathlib import Path
from types import SimpleNamespace

COMMIT = "0e0075210f309e16bb10b0849449c41ae2face49"
HASHES = ("56b7477c02ccefbf016afef608b184ac4f5c4e15ce2885f7e9ef336a7e5d7329",
          "58db98f00021666de0999882085f04b7a00f06fa68420664e97203c6a6e75c30")
UTC = dt.timezone.utc
MARK = "📄 Paper"
BASE = dt.datetime(2026, 12, 27, 20, tzinfo=UTC)
def ts(sec): return (BASE + dt.timedelta(seconds=sec)).isoformat()
def age(x):
    if not isinstance(x, str): raise ValueError("missing/non-string clock")
    d = dt.datetime.fromisoformat(x)
    if d.tzinfo is None or d.utcoffset() is None: raise ValueError("naive clock")
    return d.astimezone(UTC)

def reference(rows, queued, dispatch):
    """Strict independent evidence classification; no order or notification."""
    if not rows: return "close_only"
    q, now = age(queued), age(dispatch)
    seen = set()
    for r in rows:
        try:
            i = r["id"]
            if not isinstance(i, str) or not i or i in seen: return "unknown_identity"
            seen.add(i)
            if not all(isinstance(r.get(k), str) and r[k] for k in ("exact_instrument", "exact_venue", "rule_version", "paper_fill_proof")):
                return "unknown_provenance"
            f, a = age(r["entry_time"]), age(r["entry_acted_at"])
            if not f <= a <= q <= now: return "clock_order"
            late = r.get("entry_late_min")
            if type(late) not in (int, float) or not math.isfinite(late) or late < 0: return "unknown_lateness"
            if abs((a-f).total_seconds()-60*late)>3.01: return "inconsistent_lateness"
            if (now-f).total_seconds() >= 15 or late != 0 or r.get("exit_time"):
                return "history"
        except (KeyError, ValueError, TypeError, OverflowError): return "unknown_clock"
    return "fresh_paper_only"

def source_env(paper_path, alerts_path):
    contents = [Path(p).read_bytes() for p in (paper_path, alerts_path)]
    assert tuple(hashlib.sha256(x).hexdigest() for x in contents) == HASHES, "unmatched frozen source"
    pt, at = [ast.parse(x.decode()) for x in contents]
    env = dict(dt=dt, UTC=UTC, MAX_AGE_H=3, PAPER_MARK=MARK, ENTRY_WINDOW_S=15,
               Path=Path, json=json, VENUE={"synthetic":"Synthetic"}, entry_audit=SimpleNamespace(follow=lambda *args:None))
    funcs = [x for x in pt.body if isinstance(x, ast.FunctionDef) and x.name in {"when","recent_event","coin","bot_book"}]
    funcs += [x for x in at.body if isinstance(x, ast.FunctionDef) and x.name=="paper_delivery"]
    assert len(funcs)==5
    exec(compile(ast.Module(body=funcs,type_ignores=[]),"<pinned AST>","exec"),env)
    ass = [x for x in ast.walk(pt) if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="timing" for t in x.targets)
           and isinstance(x.value,ast.Call) and any(k.arg=="first_open" for k in x.value.keywords)]
    assert len(ass)==1
    timing_code = compile(ast.Expression(ass[0].value),"<pinned timing expression>","eval")
    return env, timing_code

def fixture(i="a", **kw):
    r = dict(id=i, strategy="synthetic", sym="SYNTHUSDT", side="long", qty=1, entry=1,
         entry_source="synthetic", entry_time=ts(0), entry_acted_at=ts(0), entry_late_min=0,
         exact_venue="synthetic", exact_instrument="synthetic-perp", paper_fill_proof="fixture", rule_version="fixture-v1")
    r.update(kw)
    return r

def classify(text, silent):
    return {"kind":"fresh" if "fill •" in text.splitlines()[0] else "history" if "history •" in text.splitlines()[0] else "unchanged",
            "quiet":bool(silent)}

def replay(env, timing_code, rows, *, dispatch=5, queued=2, close=False, quiet=False, overrides=None, legacy=False):
    with tempfile.TemporaryDirectory(prefix="paper-fixtures-") as path:
        root=Path(path); (root/"home").mkdir()
        # The fixture positions use separate storage keys so duplicate IDs survive.
        (root/"home"/"state.json").write_text(json.dumps({"positions":{str(j):r for j,r in enumerate(rows)},"closed":[]}))
        booked,_=env["bot_book"](root)
    now=age(ts(queued))
    new=[r for r in booked if env["recent_event"](r,"opened",now)]
    header=MARK+" trade opened" if len(new)==1 and not close else MARK+" trades: "+str(len(new))+" opened"+(", 1 closed" if close else "")
    if not new: header=MARK+" trade closed" if close else MARK+" test: no new paper event"
    m=dict(text=header+"\nSynthetic only.", quiet=quiet, at=ts(queued))
    if new and not legacy:
        m.update(eval(timing_code,dict(env,new=new,done=[{}] if close else [])))
    if overrides: m.update(overrides)
    actual=classify(*env["paper_delivery"](m,age(ts(dispatch))))
    expected=reference(rows,ts(queued),ts(dispatch))
    if legacy or overrides:
        # Independently invalid or unlinked queue evidence cannot prove freshness.
        expected="unverified_queue" if new else expected
    return {"upstream_rows":len(booked),"queued_entries":len(new),"actual":actual,"reference":expected,
            "queue_clock_fields":{k:m.get(k) for k in ("first_open","last_open","at","recovered","has_close") if k in m}}

def main():
    env, timing=source_env(sys.argv[1],sys.argv[2])
    cases=[
      ("fresh_exact",[fixture()],{},("fresh",False,"fresh_paper_only")),
      ("dispatch_14_99",[fixture()],dict(dispatch=14.99),("fresh",False,"fresh_paper_only")),
      ("dispatch_15",[fixture()],dict(dispatch=15),("history",True,"history")),
      ("old_fill_fresh_action_missing_late",[fixture(entry_time=ts(-3600),entry_late_min=None)],{},("fresh",False,"unknown_lateness")),
      ("old_fill_fresh_action_zero_late",[fixture(entry_time=ts(-3600))],{},("fresh",False,"inconsistent_lateness")),
      ("missing_original_fill",[fixture(entry_time=None)],{},("fresh",False,"unknown_clock")),
      ("future_original_fill",[fixture(entry_time=ts(60))],{},("fresh",False,"clock_order")),
      ("missing_action_clock",[fixture(entry_acted_at=None)],{},("fresh",False,"unknown_clock")),
      ("missing_lateness_on_fresh_record",[fixture(entry_late_min=None)],{},("fresh",False,"unknown_lateness")),
      ("boolean_false_lateness",[fixture(entry_late_min=False)],{},("fresh",False,"unknown_lateness")),
      ("known_recovery",[fixture(entry_time=ts(-60),entry_late_min=1)],{},("history",True,"history")),
      ("source_unknown",[fixture(exact_instrument=None)],{},("fresh",False,"unknown_provenance")),
      ("naive_actual_fill_and_action",[fixture(entry_time=ts(0)[:-6],entry_acted_at=ts(0)[:-6])],{},("fresh",False,"unknown_clock")),
      ("duplicate_event_id",[fixture(),fixture()],{},("fresh",False,"unknown_identity")),
      ("mixed_fresh_and_old_missing_late",[fixture(),fixture("b",entry_time=ts(-7200),entry_late_min=None)],{},("fresh",False,"unknown_lateness")),
      ("mixed_recovered_and_close",[fixture(entry_time=ts(-60),entry_late_min=1)],dict(close=True),("history",False,"history")),
      ("mixed_recovered_and_close_quiet_hours",[fixture(entry_time=ts(-60),entry_late_min=1)],dict(close=True,quiet=True),("history",True,"history")),
      ("legacy_open_no_metadata",[fixture()],dict(legacy=True),("history",True,"unverified_queue")),
      ("legacy_mixed_open_close_no_metadata",[fixture()],dict(legacy=True,close=True),("history",False,"unverified_queue")),
      ("invalid_at_metadata",[fixture()],dict(overrides={"at":"bad"}),("history",True,"unverified_queue")),
      ("contradictory_queue_clocks",[fixture()],dict(overrides={"last_open":ts(-1)}),("history",True,"unverified_queue")),
      ("missing_recovery_flag",[fixture()],dict(overrides={"recovered":None}),("history",True,"unverified_queue")),
      ("close_only",[],dict(close=True),("unchanged",False,"close_only")),
    ]
    result=[]
    for name,rows,kw,expected in cases:
        r=replay(env,timing,rows,**kw)
        observed=(r["actual"]["kind"],r["actual"]["quiet"],r["reference"])
        assert observed==expected,(name,observed,expected)
        r["name"]=name; r["counterexample"]=r["actual"]["kind"]=="fresh" and r["reference"]!="fresh_paper_only"
        result.append(r)
    out={"paper_only":True,"synthetic":True,"merge_commit":COMMIT,
         "source_sha256":{"paper_trades.py":HASHES[0],"alerts.py":HASHES[1]},
         "assertions":len(result),"counterexamples":[r["name"] for r in result if r["counterexample"]],
         "cases":result,"caveat":"Synthetic AST extraction of upstream row conversion, recent_event, exact timing expression, dispatch classifier. No real Telegram receipt or market execution tested; entry_audit.follow stubbed because irrelevant to clocks. Reference is conservative proposed evidence policy, not production."}
    Path(sys.argv[3]).write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({k:out[k] for k in ("assertions","counterexamples","caveat")},indent=2))
if __name__=="__main__": main()
