import unittest
from decimal import Decimal as D
from funding_context import calc_months,paired,stats,unique
class Test(unittest.TestCase):
 def setUp(self):
  self.d=[f'2024-01-{x:02}' for x in range(1,7)]
  self.io={d:D('5') for d in self.d}
  self.ny={d:D('5.01') for d in self.d};self.ny[self.d[-1]]=D('5.11')
 def test_pressure(self):
  self.assertAlmostEqual(calc_months(self.ny,self.ny,self.io,self.d,self.d)['2024-01']['pressure_bp'],10)
 def test_missing_repo(self):
  with self.assertRaises(ValueError):calc_months(self.ny,{k:v for k,v in self.ny.items() if k!=self.d[-1]},self.io,self.d,self.d)
 def test_value_conflict(self):
  f=dict(self.ny);f[self.d[0]]=D('5.02')
  with self.assertRaises(ValueError):calc_months(self.ny,f,self.io,self.d,self.d)
 def test_missing_iorb(self):
  with self.assertRaises(ValueError):calc_months(self.ny,self.ny,{},self.d,self.d)
 def test_duplicates(self):
  with self.assertRaises(ValueError):unique([{'d':self.d[0],'v':'1'},{'d':self.d[0],'v':'2'}],'d','v')
 def test_partial(self):
  rows={f'2024-0{i}':{'month':f'2024-0{i}','pressure_bp':v} for i,v in enumerate([2,4,13,10],1)}
  q,p=paired(rows);self.assertEqual(q[0]['paired_bp'],10);self.assertEqual(p[0]['quarter'],'2024Q2')
 def test_hac(self):
  a=stats([1,2,3],2);self.assertAlmostEqual(a['hac_t'],2/((4/27)**.5),places=9)
 def test_dates_last_six(self):
  d=['2024-01-01']+[f'2024-01-{i:02}' for i in range(25,31)]
  r={v:D('5') for v in d};r[d[0]]=D('99');r[d[-1]]=D('5.1')
  self.assertEqual(calc_months(r,r,{x:D('5') for x in d},d,d)['2024-01']['pressure_bp'],10)
if __name__=='__main__':unittest.main()
