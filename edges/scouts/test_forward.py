import unittest
import pandas as pd
from edges.scouts.forward import advance, summarize

def row(sym="BTCUSDT", issued="2026-12-20T21:17:00Z", down=0, t="2026-12-20T21:00:00Z"):
    return dict(time=t,sym=sym,issued_at=issued,model_sha256="test",
                flag_up_move=1,flag_down_move=down,source="okx-swap",
                p_up_move=.3,p_down_move=.15)

class ForwardTest(unittest.TestCase):
    def test_lock_score_once_no_lookahead(self):
        p=pd.DataFrame([row()])
        ledger=advance([],p,{},{},"2026-12-20T21:18:00Z")
        self.assertEqual(ledger[0]["entry_due"],"2026-12-20T21:30:00+00:00")
        self.assertEqual(ledger[0]["status"],"PENDING")
        self.assertEqual(ledger[0]["locked_at"],"2026-12-20T21:18:00+00:00")
        d=pd.DataFrame({"o":[100.]*16,"c":[102.]*16},index=pd.date_range(
            "2026-12-20T21:30Z",periods=16,freq="15min"))
        src={"BTCUSDT":"okx-swap"}
        self.assertEqual(advance(ledger,p,{"BTCUSDT":d},src,"2026-12-21T01:29Z")[0]["status"],"PENDING")
        scored=advance(ledger,p,{"BTCUSDT":d},src,"2026-12-21T01:30Z")
        self.assertEqual(len(scored),1)
        self.assertEqual(scored[0]["status"],"SCORED")
        self.assertAlmostEqual(scored[0]["net20"],.018)
        self.assertEqual(advance(scored,p,{},{},"2026-12-22T01:30Z"),scored)
        self.assertEqual(summarize(scored)["cohorts"][0]["active_days"],1)
    def test_block_old_conflict_and_overlap(self):
        p=pd.DataFrame([row(),row("ETHUSDT",down=1),row("XRPUSDT",issued="2026-12-20T20:00Z"),
                        row("SOLUSDT",issued=None)])
        ledger=advance([],p,{},{},"2026-12-20T21:18:00Z")
        self.assertEqual({x["symbol"]:x["status"] for x in ledger},
          {"BTCUSDT":"PENDING","ETHUSDT":"BLOCKED_CONFLICT","XRPUSDT":"BLOCKED_STALE_OR_FUTURE"})
        p2=pd.DataFrame([row(t="2026-12-20T21:15:00Z",issued="2026-12-20T21:32Z")])
        ledger=advance(ledger,p2,{},{},"2026-12-20T21:33Z")
        self.assertEqual(ledger[-1]["status"],"BLOCKED_OVERLAP")
        old=advance([],pd.DataFrame([row()]),{},{},"2026-12-21T04:00Z")
        self.assertEqual(old[0]["status"],"BLOCKED_STALE_OR_FUTURE")
    def test_source_mismatch_gap_and_missing(self):
        p=pd.DataFrame([row()])
        ledger=advance([],p,{},{},"2026-12-20T21:18:00Z")
        d=pd.DataFrame({"o":[100.]*16,"c":[102.]*16},index=pd.date_range(
            "2026-12-20T21:30Z",periods=16,freq="15min"))
        self.assertEqual(advance(ledger,p,{"BTCUSDT":d},{"BTCUSDT":"binance"},"2026-12-21T01:30Z")[0]["status"],"PENDING")
        self.assertEqual(advance(ledger,p,{"BTCUSDT":d.iloc[1:]},{"BTCUSDT":"okx-swap"},"2026-12-21T13:30Z")[0]["status"],"DATA_MISSING")
if __name__=="__main__": unittest.main()
