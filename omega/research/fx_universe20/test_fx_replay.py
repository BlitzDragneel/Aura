import unittest, numpy as np, pandas as pd
import fx_replay as f
class FXTests(unittest.TestCase):
 def test_actual_side_and_liq(self):
  t=np.array([f.START, f.START+f.M, f.START+2*f.M])
  b=np.array([99.9,98,95.]);a=b+.1
  tr=dict(i=0,j=2,side=1,entry=100.,reason='timeout',max_r=0)
  low=f.simulate('EURUSD',t,b,a,[tr],10,0)
  high=f.simulate('EURUSD',t,b,a,[tr],25,0)
  self.assertEqual(low['liquidated'],0)
  self.assertEqual(high['liquidated'],1)
  self.assertAlmostEqual(low['return_pct'],-100/6)
 def test_short_ask(self):
  t=np.array([f.START,f.START+f.M])
  tr=dict(i=0,j=1,side=-1,entry=100.,reason='timeout',max_r=0)
  z=f.simulate('EURUSD',t,np.array([100.,98.]),np.array([100.1,98.1]),[tr],5,0)
  self.assertAlmostEqual(z['return_pct'],5/3*1.9)
 def test_jpy_conversion(self):
  t=np.array([f.START,f.START+f.M])
  tr=dict(i=0,j=1,side=1,entry=100.,reason='timeout',max_r=0)
  z=f.simulate('USDJPY',t,np.array([99.9,101.]),np.array([100.,101.1]),[tr],5,0)
  self.assertAlmostEqual(z['return_pct'],100*(5/3)/101.1)
 def test_no_same_bar_ratchet_and_next_quote(self):
  when=int(pd.Timestamp('2025-06-03T07:00:00Z').value)
  t=np.arange(when,when+13*f.H+f.M, f.M,dtype=np.int64)
  # quote available at t+3s; 1min spacing. Stops use completed bars then next quote.
  t+=3*10**9
  b=np.full(len(t),100.0);a=b+.01
  b[2]=102.;a[2]=102.01 # pre-entry-window 5m extreme excluded
  b[6]=102.;a[6]=102.01 # full next five-minute bar high
  b[12]=99.9;a[12]=100.
  fb=f.aggregate(t,b,f.FIVE);fa=f.aggregate(t,a,f.FIVE)
  rows,miss=f.intended(t,b,a,fb,fa,[(when,1,.01)],0)
  self.assertEqual(miss,0);self.assertEqual(len(rows),1)
  self.assertEqual(rows[0]['i'],0)
  self.assertGreaterEqual(t[rows[0]['j']],when+15*f.M+3*10**9)
  self.assertEqual(rows[0]['reason'],'stop')
if __name__=='__main__':unittest.main()
