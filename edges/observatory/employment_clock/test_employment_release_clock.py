import unittest
from employment_release_clock import parse_release
class T(unittest.TestCase):
 def row(self,header,report='NOVEMBER 2025',nextslot='',ref='2025-11',url='https://www.bls.gov/news.release/archives/empsit_12162025.htm'):
  s=f'Transmission of material in this news release is embargoed until USDL-25-1581 {header} THE EMPLOYMENT SITUATION -- {report} {nextslot}'
  return parse_release(s.encode(),ref,url)
 def test_winter(self):
  r=self.row('8:30 a.m. (ET) Tuesday, December 16, 2025')
  self.assertEqual(r['embargo_utc'],'2025-12-16T13:30:00+00:00')
  self.assertIsNone(r['historical_receipt_at'])
 def test_summer(self):
  r=self.row('8:30 a.m. (ET) Friday, August 7, 2026','JULY 2026',ref='2026-07',url='https://www.bls.gov/news.release/archives/empsit_08072026.htm')
  self.assertEqual(r['embargo_utc'],'2026-08-07T12:30:00+00:00')
 def test_year_roll(self):
  r=self.row('8:30 a.m. (ET) Tuesday, December 16, 2025',nextslot='The Employment Situation for December is scheduled to be released on Friday, January 9, 2026, at 8:30 a.m. (ET).')
  self.assertEqual(r['next_slot_in_release']['period'],'2025-12')
 def test_published_wording(self):
  r=self.row('8:30 a.m. (ET) Friday, August 7, 2026','JULY 2026',nextslot='The Employment Situation for August 2026 is scheduled to be published on Friday, September 4, 2026, at 8:30 a.m. (ET).',ref='2026-07',url='https://www.bls.gov/news.release/archives/empsit_08072026.htm')
  self.assertEqual(r['next_slot_in_release']['period'],'2026-08')
 def test_news_release_wording(self):
  r=self.row('8:30 a.m. (ET) Thursday, July 2, 2026','JUNE 2026',nextslot='The Employment Situation news release for July 2026 is scheduled to be published on Friday, August 7, 2026, at 8:30 a.m. (ET).',ref='2026-06',url='https://www.bls.gov/news.release/archives/empsit_07022026.htm')
  self.assertEqual(r['next_slot_in_release']['period'],'2026-07')
 def test_wrong_weekday(self):
  with self.assertRaises(ValueError):self.row('8:30 a.m. (ET) Monday, December 16, 2025')
 def test_wrong_period(self):
  with self.assertRaises(ValueError):self.row('8:30 a.m. (ET) Tuesday, December 16, 2025',report='OCTOBER 2025')
 def test_wrong_archive(self):
  with self.assertRaises(ValueError):self.row('8:30 a.m. (ET) Tuesday, December 16, 2025',url='https://www.bls.gov/news.release/archives/empsit_12152025.htm')
 def test_not_past_period(self):
  with self.assertRaises(ValueError):self.row('8:30 a.m. (ET) Thursday, November 20, 2025',url='https://www.bls.gov/news.release/archives/empsit_11202025.htm')
 def test_wrong_next(self):
  with self.assertRaises(ValueError):self.row('8:30 a.m. (ET) Tuesday, December 16, 2025',nextslot='The Employment Situation for November is scheduled to be released on Friday, January 9, 2026, at 8:30 a.m. (ET).')
if __name__=='__main__':unittest.main()
