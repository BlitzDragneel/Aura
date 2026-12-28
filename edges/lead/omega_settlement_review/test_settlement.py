import unittest
from dataclasses import replace
import pandas as pd
from settlement_candidate import decide
BASE=pd.Timestamp('2026-12-28T12:00:00Z')
IDX=pd.date_range(BASE,periods=4,freq='1h')
P=dict(id='fixture',sym='TOY',strategy='fixture',side='long',entry_kind='market',entry_bar=BASE.isoformat(),entry=100.,stop_price=95.,tf='1h',exit_due=IDX[2].isoformat())
LATE=IDX[3]+pd.Timedelta(seconds=1)
def frame(lows=(99.,99.,94.,99.),closes=(100.,103.,96.,104.)):
    return pd.DataFrame(dict(o=[100.,100.,102.,104.],h=[106.]*4,l=lows,c=closes),index=IDX)
class Checks(unittest.TestCase):
    def test_same_path_on_time_late(self):
        a,b=[decide(P,frame(),n) for n in (IDX[2],LATE)]
        self.assertEqual((a.status,a.reason,a.price),(b.status,b.reason,b.price))
        self.assertEqual((b.status,b.reason,b.price),('modeled_close','time',103))
        self.assertEqual(b.observed_bar_close,IDX[2].isoformat())
        self.assertNotEqual(a.checked_at,b.checked_at)
    def test_stop_before_deadline(self):
        z=decide(P,frame([99,94,99,99],[100,103,102,104]),LATE)
        self.assertEqual((z.reason,z.price),('stop',95))
        self.assertEqual(z.observed_bar_close,IDX[2].isoformat())
    def test_missing_stale(self):
        z=decide(P,frame().iloc[[0,2,3]],LATE)
        self.assertEqual(z.status,'unresolved');self.assertIsNone(z.price)
    def test_missing_future(self):
        z=decide(P,frame().iloc[[2,3]],LATE)
        self.assertEqual(z.status,'unresolved');self.assertIsNone(z.price)
    def test_unclosed(self):
        z=decide(P,frame(),IDX[2]-pd.Timedelta(seconds=1))
        self.assertEqual(z.status,'open')
    def test_missing_before_later_stop(self):
        p=dict(P,exit_due=IDX[3].isoformat())
        z=decide(p,frame().iloc[[0,2,3]],LATE)
        self.assertEqual(z.reason,'missing_or_duplicate_stop_bar')
    def test_stop_before_missing_later(self):
        p=dict(P,exit_due=IDX[3].isoformat())
        z=decide(p,frame([99,94,99,99],[100,103,102,104]).iloc[[0,1,3]],LATE)
        self.assertEqual((z.reason,z.price),('stop',95))
    def test_invalid_bar(self):
        f=frame();f.loc[IDX[1],'l']=float('nan')
        self.assertEqual(decide(P,f,LATE).reason,'invalid_stop_bar')
    def test_duplicate(self):
        f=frame();f=pd.concat([f,f.iloc[[1]]])
        self.assertEqual(decide(P,f,LATE).reason,'missing_or_duplicate_stop_bar')
    def test_after_deadline_ignored(self):
        f=frame();f.loc[IDX[2],'l']=float('nan')
        self.assertEqual(decide(P,f,LATE).price,103)
    def test_first_market_gap(self):
        f=frame([99,90,94,99]);f.loc[IDX[1],'o']=93
        z=decide(P,f,LATE)
        self.assertEqual((z.reason,z.price),('stop_gap',93))
    def test_short_gap(self):
        f=frame([99,99,94,99]);f.loc[IDX[1],['o','h']]=[108,109]
        z=decide(dict(P,side='short',stop_price=105),f,LATE)
        self.assertEqual((z.reason,z.price),('stop_gap',108))
    def test_limit_ambiguous(self):
        f=frame([94,99,94,99])
        self.assertEqual(decide(dict(P,entry_kind='limit'),f,LATE).reason,'limit_fill_stop_same_bar_ambiguous')
    def test_limit_resolved(self):
        z=decide(dict(P,entry_kind='limit'),frame(),LATE)
        self.assertEqual((z.reason,z.price),('time',103))
    def test_no_stop_exact_timeout(self):
        p=dict(P,stop_price=None,exit_due=IDX[3].isoformat())
        z=decide(p,frame().iloc[[2,3]],LATE)
        self.assertEqual((z.status,z.reason,z.price),('modeled_close','time',96))
    def test_no_stop_no_fallback(self):
        p=dict(P,stop_price=None)
        z=decide(p,frame().iloc[[0,2,3]],LATE)
        self.assertEqual(z.reason,'missing_or_duplicate_timeout_bar')
    def test_naive_clock(self):
        self.assertEqual(decide(P,frame(),LATE.tz_localize(None)).status,'unresolved')
    def test_invalid_due(self):
        self.assertEqual(decide(dict(P,exit_due=(IDX[2]+pd.Timedelta(seconds=1)).isoformat()),frame(),LATE).reason,'invalid_position')
    def test_state_unchanged(self):
        p=P.copy();f=frame();orig=f.copy(deep=True)
        decide(p,f,LATE);self.assertEqual(p,P);pd.testing.assert_frame_equal(f,orig)
if __name__=='__main__':unittest.main()
