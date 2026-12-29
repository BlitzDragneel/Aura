import copy
import unittest
from datetime import datetime,timedelta,timezone
from unittest.mock import patch
from edges.lead import u1_forward as u

T=datetime(2026,12,28,12,0,tzinfo=timezone.utc)
H=timedelta(hours=1)
S="a"*40

def empty():
    return {"orders":{},"positions":{},"closed":[]}

def trade(id="new", sym="XRPUSDT", e=T, z=T+24*H):
    return {"id":id,"strategy":"upscout_watch","side":"long","sym":sym,"status":"open",
        "entry_time":e.isoformat(),"entry_bar":(e-H).isoformat(),"exit_due":z.isoformat()}

def snapshot(*rows):
    b=empty(); b["positions"]={r["id"]:r for r in rows}; return b

def kline(t,op,close):
    return [int(t.timestamp()*1000),str(op),"10000","0.001",str(close),"1",
        int((t+H).timestamp()*1000)-1]

def observed(now,weak=True):
    bars={}
    for sym in (*u.CONTEXT,"XRPUSDT"):
        bars[sym]=[kline(T-25*H+i*H,100,
                    101 if i==24 and (sym=="BTCUSDT" or not weak) else 100) for i in range(25)]
    return {"source":u.SOURCE,"retrieved_at":now.isoformat(),"bars":bars}

def settled(now,e=T+H,z=T+24*H):
    def funding():
        return {"start":(e-timedelta(seconds=15)).isoformat(),"end":(z+timedelta(seconds=15)).isoformat(),
          "complete":True,"rows":[{"fundingTime":int((e+i*H).timestamp()*1000),
            "fundingRate":"0.0001","markPrice":"100"} for i in (0,8,16,23)]}
    m={"source":u.SOURCE,"retrieved_at":now.isoformat(),"bars":{},"funding":{}}
    for sym,last in [("XRPUSDT",105),("BTCUSDT",102)]:
        m["bars"][sym]=[kline(e+i*H,last if i==23 else 100,100) for i in range(24)]
        m["funding"][sym]=funding()
    return m

class U1Tests(unittest.TestCase):
    def setUp(self):
        self.base=snapshot(*[trade(f"old{i}") for i in range(124)])
        self.p=patch.object(u,"BASELINE_IDS_SHA256",u.digest(sorted(self.base["positions"])))
        self.p.start(); self.addCleanup(self.p.stop)
        self.ledger=u.initialize(self.base,u.BASELINE_SHA,self.base,S,T-timedelta(minutes=1))

    def lock(self,row=None,market=None,now=T+timedelta(minutes=5)):
        row=row or trade()
        return u.advance(self.ledger,snapshot(row),S,market or observed(now),now)

    def test_weak_and_entry_strictly_after_observation(self):
        r=self.lock()["records"]["new"]["frozen"]
        self.assertEqual(r["classification"],"weak"); self.assertEqual(r["breadth_count"],1)
        self.assertEqual(r["entry_due"],(T+H).isoformat())
        # Observation exactly on an hourly boundary still waits for the next hour.
        r=self.lock(market=observed(T+H),now=T+H)["records"]["new"]["frozen"]
        self.assertEqual(r["entry_due"],(T+2*H).isoformat())

    def test_strong_and_strict_ties(self):
        now=T+timedelta(minutes=5)
        r=self.lock(market=observed(now,False))["records"]["new"]["frozen"]
        self.assertEqual((r["classification"],r["breadth_count"]),("comparison",3))

    def test_baseline_no_retrospective_and_no_reset(self):
        n=copy.deepcopy(self.base); n["positions"]["new"]=trade()
        x=u.initialize(self.base,u.BASELINE_SHA,n,S,T)
        self.assertEqual(x["records"]["new"]["frozen"]["decision"],"SKIPPED")
        self.assertIn("before evaluator",x["records"]["new"]["frozen"]["reason"])
        with self.assertRaises(ValueError): u.initialize(n,u.BASELINE_SHA,n,S,T)
        tampered=copy.deepcopy(self.ledger); tampered["baseline_ids"][0]="changed"
        with self.assertRaises(ValueError):u.validate(tampered)

    def test_missing_context_rejects_not_assumes_weak(self):
        now=T+timedelta(minutes=5); m=observed(now)
        del m["bars"]["SOLUSDT"][10]
        r=self.lock(market=m)["records"]["new"]["frozen"]
        self.assertEqual(r["decision"],"SKIPPED"); self.assertIsNone(r["classification"])

    def test_stale_wrong_source_and_future_rejected(self):
        now=T+timedelta(minutes=5)
        for m in (observed(now-timedelta(minutes=6)),observed(now+H)):
            self.assertEqual(self.lock(market=m)["records"]["new"]["frozen"]["decision"],"SKIPPED")
        m=observed(now);m["source"]="okx-swap"
        self.assertEqual(self.lock(market=m)["records"]["new"]["frozen"]["decision"],"SKIPPED")

    def test_bad_time_expiry_and_candidate_unavailable(self):
        for r in (trade(z=T+H),trade(e=T+timedelta(minutes=3)),trade(sym="UNKNOWNUSDT")):
            self.assertEqual(self.lock(row=r)["records"]["new"]["frozen"]["decision"],"SKIPPED")
        r=trade();r["entry_bar"]=(T-2*H).isoformat()
        self.assertEqual(self.lock(row=r)["records"]["new"]["frozen"]["decision"],"SKIPPED")

    def test_closed_and_pending_no_backfill(self):
        b=empty();t=trade();t["status"]="closed";b["closed"].append(t)
        x=u.advance(self.ledger,b,S,observed(T),T)
        self.assertEqual(x["records"]["new"]["frozen"]["decision"],"SKIPPED")
        self.assertEqual(x["records"]["new"]["frozen"]["scheduled_day"],"2026-12-28")
        b=empty();b["orders"]["new"]=trade()
        x=u.advance(self.ledger,b,S,observed(T),T)
        self.assertEqual(x["records"],{})

    def test_frozen_immutable_and_duplicate_or_reverse_rejected(self):
        x=self.lock(); orig=copy.deepcopy(x["records"]["new"])
        y=u.advance(x,snapshot(trade(sym="ETHUSDT")),S,observed(T+H),T+H)
        self.assertEqual(y["records"]["new"],orig)
        y["records"]["new"]["frozen"]["symbol"]="ETHUSDT"
        with self.assertRaises(ValueError):u.validate(y)
        with self.assertRaises(ValueError):u.advance(x,empty(),S,{},T)
        bad=snapshot(trade());bad["closed"]=[trade()]
        with self.assertRaises(ValueError):u.advance(self.ledger,bad,S,{},T)

    def test_score_actual_funding_and_stress_matched_btc(self):
        x=self.lock(); now=T+25*H; y=u.advance(x,empty(),S,settled(now),now)
        r=y["records"]["new"]["settlement"]
        self.assertEqual(r["status"],"SCORED")
        self.assertAlmostEqual(r["asset"]["net20"],.05-.002-.0002)
        self.assertAlmostEqual(r["asset"]["net50"],.05-.005-.0002-.0002)
        self.assertAlmostEqual(r["btc"]["net20"],.02-.002-.0002)
        self.assertEqual(u.summarize(y)["complete_weak_days"],1)
        self.assertFalse(u.summarize(y)["review_sample_met"])
        self.assertEqual(u.summarize(y)["verdict"],"WATCH_ONLY_NO_AUTOMATIC_PROMOTION")
        self.assertEqual(x["records"]["new"]["settlement"],None)
        y["records"]["new"]["settlement"]["asset"]["net20"]=100
        with self.assertRaises(ValueError):u.validate(y)

    def test_missing_funding_wait_then_terminal(self):
        x=self.lock(); now=T+25*H; m=settled(now);m["funding"]["XRPUSDT"]["complete"]=False
        y=u.advance(x,empty(),S,m,now)
        self.assertIsNone(y["records"]["new"]["settlement"])
        now=T+73*H; m=settled(now);m["funding"]["XRPUSDT"]["rows"]=[]
        y=u.advance(y,empty(),S,m,now)
        self.assertEqual(y["records"]["new"]["settlement"]["status"],"DATA_MISSING")
        self.assertEqual(u.summarize(y)["complete_weak_days"],0)

    def test_missing_exit_waits_and_never_rewrites_lock(self):
        x=self.lock(); now=T+25*H; m=settled(now);m["bars"]["BTCUSDT"].pop()
        y=u.advance(x,empty(),S,m,now)
        self.assertIsNone(y["records"]["new"]["settlement"])
        self.assertEqual(y["records"]["new"]["frozen"],x["records"]["new"]["frozen"])

    def test_equal_day_not_equal_trade(self):
        rows=[]
        for i in range(10):
            rows.append({"frozen":{"scheduled_day":"2026-12-28"},"settlement":{
                "asset":{"net20":.1,"net50":.09},"btc":{"net20":0}}})
        rows.append({"frozen":{"scheduled_day":"2026-12-29"},"settlement":{
            "asset":{"net20":-.1,"net50":-.11},"btc":{"net20":0}}})
        self.assertAlmostEqual(u.stats(rows)["mean_day_net20"],0)
        self.assertEqual(u.stats(rows)["active_days"],2)
        self.assertAlmostEqual(u.stats(rows)["hypothetical_daily_compounded_drawdown"],-.1)

    def test_linkage_exact_and_ambiguous(self):
        b=empty()
        b["closed"]=[trade("a"),trade("b","ETHUSDT"),trade("c","SOLUSDT")]
        p={"sym":"XRPUSDT","time":(T-H).isoformat(),"flag_up_move":"1","source":"okx-swap"}
        q={"sym":"ETHUSDT","time":(T-H).isoformat(),"flag_up_move":"1","source":"okx-swap"}
        r=u.audit_linkage(b,[p,q,q])["counts"]
        self.assertEqual((r["exact"],r["missing"],r["ambiguous"],r["flagged"]),(1,1,1,1))

if __name__=="__main__":
    unittest.main()
