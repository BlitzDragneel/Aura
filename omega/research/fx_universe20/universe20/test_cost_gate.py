import unittest,numpy as np
from cost_gate_replay import gate_index,sizing,simulate,intended,SEC,base
class CostGate(unittest.TestCase):
 def test_reject_no_search(self):
  t=np.array([3,4,5])*SEC;b=np.array([100.,100,100]);a=np.array([102.,100.01,100.01])
  self.assertEqual(gate_index(t,b,a,0,1,.01,0,True),(None,'rejected'))
 def test_wait_one_second(self):
  t=np.array([3,3,4,5])*SEC;b=np.full(len(t),100.);a=b+.01
  self.assertEqual(gate_index(t,b,a,0,1,.01,0,True),(2,'accepted'))
  self.assertEqual(gate_index(t,b,a,0,1,.01,0,False),(0,'accepted'))
 def test_delay_expires(self):
  t=np.array([60,62])*SEC;b=np.full(2,100.);a=b+.01
  self.assertEqual(gate_index(t,b,a,0,-1,.01,0,True),(None,'missed'))
 def test_cost_threshold(self):
  t=np.array([3,4])*SEC;b=np.full(2,100.);a=b+.09
  self.assertEqual(gate_index(t,b,a,0,-1,.01,.01,True),(None,'rejected'))
 def test_cap_and_margin(self):
  for sym in ['EURUSD','USDJPY']:
   for lev in [1,5,10,25]:
    u,m=sizing(sym,10000,lev,100,2,99.99,100,.01,True)
    self.assertLessEqual(m,10000/3+1e-9)
    self.assertLessEqual(u*(2+.01+.02)/(99.99 if sym=='USDJPY' else 1),100+1e-9)
 def test_gaps_can_exceed_cap(self):
  t=np.array([0,5])*SEC;b=np.array([99.99,90.]);a=b+.01
  tr=[dict(i=0,j=1,side=1,entry=100.,risk=1.,reason='stop')]
  r=simulate('EURUSD',t,b,a,tr,5,0,True)
  self.assertLess(r['return_pct'],-1)
  self.assertLessEqual(r['nominal_risk_max'],1+1e-9)
if __name__=='__main__':unittest.main()
