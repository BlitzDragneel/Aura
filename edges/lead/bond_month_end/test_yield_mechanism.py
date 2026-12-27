import unittest
from yield_mechanism import *
class Test(unittest.TestCase):
 def setUp(self):
  self.d=[f'2020-01-{k:02}' for k in range(1,22)]
  self.t={d:Decimal(2)-Decimal(i)/100 for i,d in enumerate(self.d)}
 def test_indices(self):
  r,s=score_months(self.t,self.d,set(),'2020-01','2020-01')
  self.assertFalse(s);self.assertEqual((r[0]['prior_start'],r[0]['entry'],r[0]['end']), ('2020-01-11','2020-01-16','2020-01-21'))
  self.assertEqual((r[0]['month_end_bp'],r[0]['preceding_bp'],r[0]['paired_difference_bp']),(-5,-5,0))
 def test_missing(self):
  q=dict(self.t);q.pop(self.d[2]);self.assertTrue(score_months(q,self.d,set(),'2020-01','2020-01')[1])
 def test_missing_month(self):
  self.assertTrue(score_months({},[],set(),'2020-01','2020-01')[1])
 def test_invalid(self):
  q=dict(self.t);q[self.d[0]]='N/A';self.assertTrue(score_months(q,self.d,set(),'2020-01','2020-01')[1])
 def test_unverified_calendar(self):
  self.assertTrue(score_months(self.t,self.d,{'2020-01'},'2020-01','2020-01')[1])
 def test_no_support_with_gap(self):
  self.assertFalse(evaluate(self.t,self.d,set(),'2020-01','2020-02')['mechanism_support'])
 def test_hac(self):
  r=[dict(month=f'2020-{i:02}',v=x) for i,x in enumerate([1,2,3,4],1)]
  s=stats(r,'v');self.assertAlmostEqual(s['nw_lag3_se_bp'],(1.0625/4)**.5)
 def test_full_period_count(self):self.assertEqual(len(list(months())),215)
if __name__=='__main__':unittest.main()
