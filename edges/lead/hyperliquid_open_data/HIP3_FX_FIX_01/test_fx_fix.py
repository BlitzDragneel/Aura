import unittest
from fx_fix import *
def p(t,px=100,sz=2,side='B',tid=1):return {'seconds':t,'px':px,'sz':sz,'side':side,'tid':tid}
class T(unittest.TestCase):
 def test_roster(self):
  r=roster();self.assertEqual(len(r),48);self.assertEqual(sum(x['holiday'] for x in r),2);self.assertEqual(r[0]['utc_hour'],11);self.assertEqual(r[-1]['utc_hour'],16);self.assertEqual(r[-1]['day'],'2026-11-26')
 def test_long(self):
  x=eval_slot([p(360),p(3000,101,side='A')],'xyz:EUR');self.assertEqual(x['side'],1);self.assertAlmostEqual(x['gross_bp'],100);self.assertGreater(x['growth_bp'],x['standard_bp'])
 def test_gbp_long(self):self.assertEqual(eval_slot([], 'xyz:GBP')['side'],1)
 def test_jpy_short(self):
  x=eval_slot([p(360,side='A'),p(3000,99,side='B')],'xyz:JPY');self.assertEqual(x['side'],-1);self.assertAlmostEqual(x['gross_bp'],100)
 def test_early(self):self.assertEqual(eval_slot([p(359.999)],'xyz:EUR')['status'],'nonentry')
 def test_late(self):self.assertEqual(eval_slot([p(660)],'xyz:EUR')['status'],'nonentry')
 def test_size(self):self.assertEqual(eval_slot([p(360,sz=.99)],'xyz:EUR')['status'],'nonentry')
 def test_exit_qty(self):self.assertEqual(eval_slot([p(360),p(3000,110,sz=.95,side='A')],'xyz:EUR')['status'],'unresolved')
 def test_no_later_exit(self):self.assertEqual(eval_slot([p(360),p(3300,side='A')],'xyz:EUR')['status'],'unresolved')
 def test_adverse_tie(self):
  x=eval_slot([p(360,100,tid=1),p(360,101,tid=2),p(3000,101,side='A')],'xyz:EUR');self.assertAlmostEqual(x['gross_bp'],0)
 def test_fee(self):
  x=eval_slot([p(360),p(3000,side='A')],'xyz:EUR');self.assertAlmostEqual(x['standard_bp'],-22);self.assertAlmostEqual(x['growth_bp'],-5.8);self.assertAlmostEqual(x['stress_bp'],-30)
 def test_no_partial(self):
  with self.assertRaises(AssertionError):aggregate([])
 def test_all_nonentry(self):
  r=aggregate([dict(x,slots={c:status('holiday' if x['holiday'] else 'nonentry') for c in COINS}) for x in roster()]);self.assertEqual(r['complete_paired_days'],0);self.assertEqual(r['total_slots'],144);self.assertIsNone(r['post_paired_mean']['gross_bp']);self.assertFalse(r['pass_mechanism_only'])
 def test_pair_only(self):
  rows=[dict(x,slots={c:status('holiday' if x['holiday'] else 'nonentry') for c in COINS}) for x in roster()];v=status('scored',gross_bp=1,standard_bp=-21,growth_bp=-4.8,stress_bp=-29)
  rows[0]['slots']['xyz:EUR']=v;rows[1]['slots']['xyz:EUR']=v
  r=aggregate(rows);self.assertEqual(r['paired_by_coin']['xyz:EUR']['n'],1);self.assertEqual(r['complete_paired_days'],0)
if __name__=='__main__':unittest.main()
