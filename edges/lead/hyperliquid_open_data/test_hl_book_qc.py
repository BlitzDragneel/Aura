import unittest
from hl_book_qc import *
def row(t='2026-06-03T12:00:01.123456789',e=1780488001000,b='10',a='11',coin='BTC'):
 return json.dumps({'time':t,'ver_num':1,'raw':{'channel':'l2Book','data':{'time':e,'coin':coin,'levels':[[{'px':b,'sz':'2','n':1}],[{'px':a,'sz':'2','n':1}]]}}}).encode()
class T(unittest.TestCase):
 def test_ns(self):self.assertEqual(outer_ns('2026-06-03T12:00:01.123456789')%1000000000,123456789)
 def test_valid(self):
  r=qc(row(), 'BTC','20260603')
  self.assertEqual(r['valid_sorted_uncrossed'],1);self.assertEqual(r['both_top_level_notional_ge10_rows'],1);self.assertFalse(r['actual_historical_receipt_verified'])
 def test_cross(self):self.assertEqual(qc(row(b='11'),'BTC','20260603')['issues']['crossed_or_locked'],1)
 def test_wrong_market(self):self.assertEqual(qc(row(coin='ETH'),'BTC','20260603')['issues']['parse:ValueError'],1)
 def test_repeat(self):
  self.assertEqual(qc(row()+b'\n'+row(t='2026-06-03T12:00:02.0'),'BTC','20260603')['event_repeat_same_book'],1)
  self.assertEqual(qc(row()+b'\n'+row(t='2026-06-03T12:00:02.0',a='12'),'BTC','20260603')['event_repeat_conflicting_book'],1)
 def test_before_hour(self):self.assertEqual(qc(row(e=1780487999000),'BTC','20260603')['event_outside_file_hour'],1)
 def test_no_zone_assertion(self):
  with self.assertRaises(ValueError):outer_ns('2026-06-03T12:00:01.0Z')
if __name__=='__main__':unittest.main()
