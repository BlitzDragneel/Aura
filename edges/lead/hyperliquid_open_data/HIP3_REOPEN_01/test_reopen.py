import unittest
from reopen import *
def prints(px,t,side=None,n=12,size=20):
 return [{'seconds':t+i/10,'px':px,'sz':size,'side':side or ('A' if i%2 else 'B'),'tid':int(t*100)+i} for i in range(n)]
class Test(unittest.TestCase):
 def test_roster(self):
  r=roster();self.assertEqual(len(r),64);self.assertEqual(sum(x['holiday'] for x in r),2);self.assertEqual(r[0]['utc_hour'],22);self.assertEqual(r[-1]['utc_hour'],0);self.assertEqual(r[-1]['utc_day'],'2026-11-18')
 def test_neutral(self):self.assertEqual(eval_slot(prints(100,1)+prints(100.1,301))['status'],'neutral')
 def test_thin(self):self.assertEqual(eval_slot(prints(100,1,n=9)+prints(100.4,301))['status'],'missing_signal')
 def test_one_sided(self):self.assertEqual(eval_slot(prints(100,1,'B')+prints(100.4,301))['status'],'missing_signal')
 def test_short(self):
  x=eval_slot(prints(100,1)+prints(100.5,301)+prints(100.4,481,'A')+prints(99.7,2101,'B'))
  self.assertEqual(x['side'],-1);self.assertGreater(x['net_bp'],0);self.assertLess(x['stress_bp'],x['net_bp'])
 def test_long(self):
  x=eval_slot(prints(100,1)+prints(99.5,301)+prints(99.5,481,'B')+prints(100,2101,'A'))
  self.assertEqual(x['side'],1);self.assertGreater(x['net_bp'],0)
 def test_missing_entry(self):self.assertEqual(eval_slot(prints(100,1)+prints(100.5,301)+prints(100.4,478,'A'))['status'],'nonentry')
 def test_missing_exit(self):self.assertEqual(eval_slot(prints(100,1)+prints(100.5,301)+prints(100.4,481,'A')+prints(100,2101,'A'))['status'],'unresolved')
 def test_qty(self):self.assertEqual(eval_slot(prints(100,1)+prints(100.5,301)+prints(100.4,481,'A')+prints(99.7,2101,'B',size=.1))['status'],'unresolved')
 def test_tie(self):
  a={'seconds':480,'px':100,'sz':20,'tid':1,'side':'B'};b=dict(a,px=101,tid=2)
  self.assertEqual(choose([a,b],1)['px'],101)
 def test_cost(self):
  x=eval_slot(prints(100,1)+prints(100.5,301)+prints(100.4,481,'A')+prints(100.4,2101,'B'))
  self.assertAlmostEqual(x['gross_bp'],0);self.assertAlmostEqual(x['net_bp'],-28)
 def test_invalid_identity(self):
  t=dt.datetime(2026,4,6,22,0);r={'coin':COINS[0],'crossed':True,'time':t,'block_time':t,'tid':1,'side':'A','px':100,'sz':1}
  with self.assertRaises(ValueError):prepare([r,r],'2026-04-06',22,COINS[0])
 def test_outside(self):
  t=dt.datetime(2026,4,6,21,59);r={'coin':COINS[0],'crossed':True,'time':t,'block_time':t,'tid':1,'side':'A','px':100,'sz':1}
  self.assertEqual(prepare([r],'2026-04-06',22,COINS[0]),([],1))
 def test_partial(self):
  with self.assertRaises(AssertionError):aggregate([])
 def test_all_neutral(self):
  x=aggregate([dict(r,slots={c:status('holiday' if r['holiday'] else 'neutral') for c in COINS}) for r in roster()])
  self.assertEqual(x['total_slots'],256);self.assertEqual(x['complete_paired_days'],31);self.assertFalse(x['pass_mechanism_only'])
if __name__=='__main__':unittest.main()
