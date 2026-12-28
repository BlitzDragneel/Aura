import unittest,math
from decimal import Decimal
from hl_l2_01 import Book
from hl_premium_01 import *
D='20240105'; H=0; T=base_ns(D,H)+10*60*NS
def b(t,bid=99.99,ask=100.01,sz=2,delay=0):return Book(T+t*NS,T+(t+delay)*NS,bid,ask,sz,sz,Decimal(0))
def run(vals,books):
    ctx=dict(zip(['2024-01-05T00:06:00Z','2024-01-05T00:07:00Z'],vals))
    return slot(ctx,books,[x.event for x in books],T,10)
class Test(unittest.TestCase):
 def test_roster(self):
    r=roster();self.assertEqual(len(r),70);self.assertEqual(r[:3],[('20240105',0),('20240119',8),('20240205',16)]);self.assertEqual(r[-1][0],'20261119')
 def test_missing(self):self.assertEqual(run([None,21],[])['status'],'missing_context')
 def test_neutral(self):self.assertEqual(run([20,19.9],[])['status'],'neutral')
 def test_short(self):
    x=run([20,23],[b(15),b(915,98.99,99.01)]);self.assertEqual(x['side'],-1);self.assertEqual(x['status'],'scored');self.assertGreater(x['net_bp'],0);self.assertLess(x['stress_bp'],x['net_bp'])
 def test_long(self):
    x=run([-25,-20],[b(15),b(915,100.99,101.01)]);self.assertEqual(x['side'],1);self.assertGreater(x['net_bp'],0)
 def test_flat_cost(self):
    x=run([20,23],[b(15),b(915)]);self.assertLess(x['net_bp'],-13);self.assertAlmostEqual(x['random_bp'],x['net_bp'],places=6)
 def test_no_early_entry(self):
    x=run([20,23],[b(14),b(46),b(920)]);self.assertEqual(x['status'],'nonentry')
 def test_last_entry(self):self.assertEqual(run([20,23],[b(45),b(945)])['status'],'scored')
 def test_depth_no_substitution(self):self.assertEqual(run([20,23],[b(15,sz=.5),b(16),b(915)])['status'],'nonentry')
 def test_exit_no_substitution(self):self.assertEqual(run([20,23],[b(15),b(915,sz=.5),b(916)])['status'],'unresolved')
 def test_late_exit(self):self.assertEqual(run([20,23],[b(15),b(946)])['status'],'unresolved')
 def test_source_clock(self):self.assertEqual(run([20,23],[b(15,delay=11),b(915)])['status'],'nonentry')
 def test_context_future_and_duplicate(self):
    def row(t,mark):return ','.join([t,'BTC','0','1','99','9','0','100',str(mark),'100','99','101'])
    raw=(',' .join(FIELDS)+'\n'+'\n'.join([row('2024-01-05T00:06:00Z',101),row('2024-01-05T00:07:00Z',101),row('2024-01-05T00:07:00Z',101),row('2024-01-05T00:10:00Z',99)])).encode()
    x=context(raw,D,H)['BTC'];self.assertIsNone(x['2024-01-05T00:07:00Z']);self.assertNotIn('2024-01-05T00:10:00Z',x)
 def test_complete_neutral(self):
    rows=[{'day':d,'hour':h,'coins':[{'coin':c,'slots':[status(m,'neutral') for m in MINUTES]} for c in COINS]} for d,h in roster()]
    r=aggregate(rows);self.assertEqual(r['overall']['n_slots'],280);self.assertEqual(r['complete_days'],70);self.assertEqual(r['active_complete_days'],0);self.assertFalse(r['pass'])
 def test_partial(self):
    with self.assertRaises(ValueError):aggregate([])
if __name__=='__main__':unittest.main()
