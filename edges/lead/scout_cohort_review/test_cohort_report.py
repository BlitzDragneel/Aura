import unittest
from cohort_report import report, auc
from datetime import datetime, timezone, timedelta
H="a"*64
OLD="b"*64
def row(i=0, h=H, source="venue-a", p=.7, y=1, flag=1, **kw):
    t=datetime(2026,1,1,tzinfo=timezone.utc)+timedelta(minutes=15*i)
    r={"time":t.isoformat(),"sym":"TEST","source":source,"model_sha256":h,
       "issued_at":(t+timedelta(minutes=16)).isoformat() if h else "",
       "p_up":p,"p_down":.2,"flag_up":flag,"flag_down":0,"y_up":y,
       "y_down":None if y is None else 0}
    r.update(kw)
    return r
class Tests(unittest.TestCase):
    def test_tied_auc(self): self.assertEqual(auc([(.4,0),(.4,1)]),.5)
    def test_auc_reversed(self): self.assertEqual(auc([(.9,0),(.1,1)]),0)
    def test_one_class(self): self.assertIsNone(auc([(.8,1)]))
    def test_no_model_mixing(self):
        rs=[row(0,H,y=0),row(1,H,p=.1,y=1),row(2,OLD,y=1),row(3,"",y=1)]
        g=report(rs,H)["cohorts"];self.assertEqual(len(g),3)
        cur=next(x for x in g if x["current"]);self.assertEqual(cur["up"]["auc"],0)
        self.assertEqual(cur["up"]["flag_hits"],1)
        self.assertEqual(next(x for x in g if x["model"]=="LEGACY_UNKNOWN")["up"]["scored"],1)
    def test_source_separated(self):
        self.assertEqual(len(report([row(0),row(1,source="venue-b")],H)["cohorts"]),2)
    def test_unscored(self):
        g=report([row(y=None)],H)["cohorts"][0];self.assertEqual(g["predictions"],1);self.assertEqual(g["up"]["scored"],0)
    def test_duplicate_normalized(self):
        with self.assertRaises(ValueError): report([row(),row(time="2025-12-31T20:00:00-04:00")],H)
    def test_partial_identity(self):
        self.assertEqual(report([row(issued_at="")],H)["excluded"],{"incomplete_model_or_issue":1})
    def test_bad_clock(self):
        self.assertEqual(report([row(issued_at="bad")],H)["excluded"],{"invalid_issue_clock":1})
    def test_before_close(self):
        self.assertEqual(report([row(issued_at="2026-01-01T00:14:59Z")],H)["excluded"],{"issue_outside_observation_window":1})
    def test_known_after_horizon(self):
        self.assertEqual(report([row(issued_at="2026-01-01T04:15:00Z")],H)["excluded"],{"issue_outside_observation_window":1})
    def test_nan_rejected(self):
        self.assertEqual(report([row(p=float("nan"))],H)["excluded"],{"invalid_probability_flag_label":1})
    def test_partial_label(self):
        self.assertEqual(report([row(y_down=None)],H)["excluded"],{"invalid_probability_flag_label":1})
    def test_double_event(self):
        self.assertEqual(report([row(y_down=1)],H)["excluded"],{"invalid_probability_flag_label":1})
    def test_two_hits_one_day(self):
        g=report([row(0),row(1)],H)["cohorts"][0]["up"]
        self.assertEqual((g["flag_hits"],g["flag_hit_days"],g["flagged_days"]),(2,1,1))
    def test_no_valid_flags(self):
        g=report([row(flag=0)],H)["cohorts"][0]["up"]
        self.assertEqual(g["flags"],0);self.assertIsNone(g["flag_hit_rate"])
    def test_missing_source(self):
        self.assertEqual(report([row(source="")],H)["excluded"],{"missing_source":1})
    def test_missing_current_version(self):
        with self.assertRaises(ValueError): report([row()],"")
    def test_no_trade_action(self):
        self.assertEqual(report([row()],H)["verdict"],"REVIEW_ONLY_NO_PROMOTION")
if __name__=="__main__": unittest.main()
