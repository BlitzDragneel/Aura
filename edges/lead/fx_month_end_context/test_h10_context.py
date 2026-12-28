import unittest
from h10_context import *
class T(unittest.TestCase):
 def data(self):
  a={x:Decimal('1') for x in weekdays(date(2026,11,1),date(2026,11,30))}
  return {k:dict(a) for k in SERIES}
 def test_rows(self):
  r,_=board_rows(b'<table><tr><td>1-DEC-08</td><td>1.03</td></tr><tr><td>2-DEC-08</td><td>ND</td></tr></table>')
  self.assertEqual(r,{date(2008,12,1):Decimal('1.03'),date(2008,12,2):None})
 def test_board_duplicate(self):
  with self.assertRaises(ValueError):board_rows(b'<tr><td>1-DEC-08</td><td>1</td></tr><tr><td>1-DEC-08</td><td>2</td></tr>')
 def test_csv(self):
  self.assertEqual(fred_rows(b'observation_date,DEXUSEU\n2008-12-01,1.03\n2008-12-02,\n','DEXUSEU'),{date(2008,12,1):Decimal('1.03'),date(2008,12,2):None})
 def test_reject_coverage(self):
  with self.assertRaises(ValueError):align({}, {})
 def test_nonpositive(self):
  with self.assertRaises(ValueError):parse_val('0')
 def test_controls_and_zero(self):
  r=month_rows(self.data(),(2026,11),(2026,11))[0];self.assertEqual((r['status'],r['end_dates'],r['calendar_gaps'],r['paired_difference_bp']),('paired',['2026-11-30','2026-11-23','2026-11-16'],[3,3,3],0))
 def test_skip_missing_control(self):
  a=self.data()
  for v in a.values():v[date(2026,11,23)]=None
  self.assertEqual(month_rows(a,(2026,11),(2026,11))[0]['status'],'skip')
 def test_skip_unequal_gap(self):
  a=self.data()
  for v in a.values():v[date(2026,11,20)]=None
  self.assertEqual(month_rows(a,(2026,11),(2026,11))[0]['reason'],'different calendar gaps')
 def test_reject_asymmetric_calendar(self):
  a=self.data();a['EURUSD'][date(2026,11,23)]=None
  with self.assertRaises(ValueError):month_rows(a,(2026,11),(2026,11))
 def test_inversion(self):
  a=self.data()
  for v in a.values():v[date(2026,11,30)]=Decimal('1.05')
  r=month_rows(a,(2026,11),(2026,11))[0]
  for v in a.values():v[date(2026,11,30)]=Decimal('1')/Decimal('1.05')
  q=month_rows(a,(2026,11),(2026,11))[0];self.assertAlmostEqual(r['paired_difference_bp'],q['paired_difference_bp'],places=9)
 def test_calendar_hac(self):
  rows=[{'month':m,'status':'paired','paired_difference_bp':x,'month_end_abs_bp':x+10,'control_abs_bp':10,'pair_differences_bp':{k:x for k in SERIES}} for m,x in [('2026-01',1),('2026-02',2),('2026-05',4)]]
  rr=stat(rows);mu=mean([1,2,4]);a,b,c=[1-mu,2-mu,4-mu];variance=a*a+b*b+c*c+2*.75*a*b+2*.25*b*c
  self.assertAlmostEqual(rr['hac_t'],mu*3/math.sqrt(variance))
if __name__=='__main__':unittest.main()
