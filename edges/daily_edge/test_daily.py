import tempfile
import unittest
from pathlib import Path
from daily_brief import generate, publish
from daily_edge import FEATURES, fit, predict
import pandas as pd
import numpy as np

class Tests(unittest.TestCase):
    def test_conflict_expiration_future_and_watch(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"fixture.csv"
            p.write_text("time,sym,close,p_up_move,p_down_move,flag_up_move,flag_down_move\n"
                         "2026-12-20T21:00:00Z,BTCUSDT,100,0.30,0.20,1,0\n"
                         "2026-12-20T21:00:00Z,ETHUSDT,20,0.29,0.31,1,1\n")
            r=generate(p,"2026-12-20T21:25:00Z")
            self.assertEqual(r["trade_signal"],"NO TRADE")
            self.assertEqual([w["classification"] for w in r["watch"]],
                ["UNVALIDATED_UP_WATCH","BLOCKED_CONFLICT"])
            for t in ["2026-12-20T21:10:00Z","2026-12-20T22:01:00Z"]:
                self.assertEqual(generate(p,t)["watch"],[])
    def test_daily_publish_never_rewrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            (d/"predictions.csv").write_text("time,sym,close,p_up_move,p_down_move,flag_up_move,flag_down_move\n"
                         "2026-12-20T12:45:00Z,BTCUSDT,100,0.30,0.20,1,0\n")
            publish(d,"2026-12-20T12:59:00Z")
            self.assertFalse((d/"daily_briefs").exists())
            publish(d,"2026-12-20T13:05:00Z")
            report=d/"daily_briefs/2026-12-20.json"
            first=report.read_bytes()
            publish(d,"2026-12-20T14:05:00Z")
            self.assertEqual(first,report.read_bytes())
            self.assertNotEqual(first,(d/"latest_brief.json").read_bytes())
    def test_duplicate_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"fixture.csv"
            row="2026-12-20T21:00:00Z,BTCUSDT,100,0.30,0.20,1,0\n"
            p.write_text("time,sym,close,p_up_move,p_down_move,flag_up_move,flag_down_move\n"+row+row)
            with self.assertRaises(ValueError): generate(p,"2026-12-20T21:25:00Z")
    def test_model_finite_and_deterministic(self):
        rng=np.random.default_rng(11)
        df=pd.DataFrame(rng.normal(size=(100,6)),columns=FEATURES)
        df["return"]=rng.normal(size=100)
        model=fit(df)
        p=predict(df,model)
        self.assertTrue(np.isfinite(p).all())
        self.assertTrue(((p>=0)&(p<=1)).all())
        self.assertEqual(model,fit(df))
if __name__=="__main__": unittest.main()
