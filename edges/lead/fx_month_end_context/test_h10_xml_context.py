import unittest
from h10_xml_context import *
def fixture(value='1.25',status='A'):
 parts=[]
 for name,(currency,sid) in MAP.items():
  parts.append(f'<s:Series SERIES_NAME="{sid}" CURRENCY="{currency}" FX="{currency}" FREQ="9" UNIT_MULT="1"><s:Obs TIME_PERIOD="2009-01-02" OBS_STATUS="{status}" OBS_VALUE="{value}"/><s:Obs TIME_PERIOD="2009-01-05" OBS_STATUS="ND"/></s:Series>')
 return ('<root xmlns:s="urn:test">' + ''.join(parts) + '</root>').encode()
class T(unittest.TestCase):
 def test_valid(self):
  r,meta,p=read_xml(fixture());self.assertEqual(set(r),set(MAP));self.assertEqual(r['EURUSD'][date(2009,1,2)],Decimal('1.25'));self.assertIsNone(r['EURUSD'][date(2009,1,5)])
 def test_nd_sentinel(self):
  r,_,_=read_xml(fixture(value='-9999',status='ND'));self.assertIsNone(r['USDJPY'][date(2009,1,2)])
 def test_nd_value(self):
  with self.assertRaises(ValueError):read_xml(fixture(status='ND'))
 def test_bad_freq(self):
  with self.assertRaises(ValueError):read_xml(fixture().replace(b'FREQ="9"',b'FREQ="129"'))
 def test_bad_unit_multiplier(self):
  with self.assertRaises(ValueError):read_xml(fixture().replace(b'UNIT_MULT="1"',b'UNIT_MULT="100"'))
if __name__=='__main__':unittest.main()
