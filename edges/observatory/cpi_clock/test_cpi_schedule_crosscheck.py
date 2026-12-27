import unittest
from cpi_schedule_crosscheck import parse_schedule,crosscheck
from copy import deepcopy
import json
class Test(unittest.TestCase):
 def test_dst_and_filter(self):
  data=b'Thursday, September 11, 2025 08:30 AM Consumer Price Index for August 2025 Thursday, September 11, 2025 08:30 AM Real Earnings for August 2025'
  r=parse_schedule(data);self.assertEqual(len(r),1);self.assertEqual(r['2025-08']['latest_schedule_utc'],'2025-09-11T12:30:00+00:00')
 def test_duplicate(self):
  data=b'Thursday, September 11, 2025 08:30 AM Consumer Price Index for August 2025 Thursday, September 11, 2025 08:30 AM Consumer Price Index for August 2025'
  with self.assertRaises(ValueError):parse_schedule(data)
 def test_canceled_schedule_fails(self):
  r={'rows':[{'period':'2025-10','status':'canceled'}]}
  with self.assertRaises(ValueError):crosscheck(r,{'2025-10':{'latest_schedule_utc':'2025-11-13T13:30:00+00:00'}},{},{})
 def test_real_result_clocks(self):
  with open('cpi_release_clock_crosscheck_20261227.json') as f:o=json.load(f)
  self.assertTrue(all(x['automatic_trade_eligible'] is False for x in o['result']['rows']))
  self.assertEqual(o['summary']['canceled'],1)
  self.assertEqual(o['summary']['eligible_trade_events'],0)
if __name__=='__main__':unittest.main()
