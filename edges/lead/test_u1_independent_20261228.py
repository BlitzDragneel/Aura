"""Review-only regression counterexamples against exact PR21 head.
All inputs synthetic, no market provider or ledger binding."""
import copy
import unittest
from unittest.mock import patch
from datetime import timedelta
from edges.lead import u1_forward as u
from edges.lead.test_u1_forward import T,H,S,trade,snapshot,empty,observed,settled

class Independent(unittest.TestCase):
    def setUp(self):
        self.base=snapshot(*[trade(f"old{i}") for i in range(124)])
        self.p=patch.object(u,"BASELINE_IDS_SHA256",u.digest(sorted(self.base["positions"])))
        self.p.start();self.addCleanup(self.p.stop)
        self.now=T+timedelta(minutes=5)
        self.ledger=u.initialize(self.base,u.BASELINE_SHA,self.base,S,T-timedelta(minutes=1))
    def lock(self,r=None,m=None,sha="b"*40):
        return u.advance(self.ledger,snapshot(r or trade()),sha,m or observed(self.now),self.now)
    def test_explicit_nonpaper_input_is_locked(self):
        b=snapshot(dict(trade(),exchange_ids={"paper":False}))
        b["mode"]="live"
        x=u.advance(self.ledger,b,"b"*40,observed(self.now),self.now)
        self.assertEqual(x["records"]["new"]["frozen"]["decision"],"LOCKED")
    def test_same_state_sha_with_different_book_is_accepted(self):
        x=self.lock(sha=S)
        self.assertEqual(x["checkpoints"][0]["state_sha"],x["checkpoints"][1]["state_sha"])
        self.assertEqual(x["records"]["new"]["frozen"]["decision"],"LOCKED")
    def test_entry_pre_activation_absent_from_initial_book_can_lock(self):
        e=T-H
        r=trade(e=e,z=T+24*H)
        m=observed(self.now)
        for sym,rows in m["bars"].items():
            old=copy.deepcopy(rows[0])
            old[0]-=3600000;old[6]-=3600000
            rows.insert(0,old)
        x=self.lock(r,m)
        self.assertEqual(x["records"]["new"]["frozen"]["decision"],"LOCKED")
    def test_invalid_ohlc_context_is_accepted(self):
        m=observed(self.now)
        m["bars"]["BTCUSDT"][0][2]="0.1" # high below both open and close
        m["bars"]["ETHUSDT"][0][3]="NaN"
        x=self.lock(m=m)
        self.assertEqual(x["records"]["new"]["frozen"]["decision"],"LOCKED")
    def test_observation_gap_does_not_remove_complete_day(self):
        x=self.lock(); now=T+25*H
        y=u.advance(x,empty(),"c"*40,settled(now),now)
        s=u.summarize(y)
        self.assertEqual(len(s["observation_gaps_over_90m"]),1)
        self.assertEqual(s["complete_weak_days"],1)
    def test_funding_rows_outside_declared_query_accepted(self):
        x=self.lock();now=T+25*H;m=settled(now)
        m["funding"]["XRPUSDT"]["rows"].append({
            "fundingTime":int((T-4*H).timestamp()*1000),
            "fundingRate":"bad","markPrice":"bad"})
        y=u.advance(x,empty(),"c"*40,m,now)
        self.assertEqual(y["records"]["new"]["settlement"]["status"],"SCORED")
    def test_ledger_mode_not_validated(self):
        x=copy.deepcopy(self.ledger);x["mode"]="LIVE"
        u.validate(x)
        self.assertEqual(u.summarize(x)["mode"],"PAPER_RESEARCH_ONLY")
    def test_incomplete_day_included_in_main_economics(self):
        x=self.lock()
        # Another first-observed closed ID on same day, thus skipped.
        b=empty();b["closed"]=[dict(trade("missed"),status="closed")]
        now=T+25*H
        y=u.advance(x,b,"c"*40,settled(now),now)
        s=u.summarize(y)
        self.assertEqual(s["complete_weak_days"],0)
        self.assertEqual(s["weak"]["active_days"],1)
if __name__=="__main__": unittest.main()
