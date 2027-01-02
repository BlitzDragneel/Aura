import unittest, numpy as np,pandas as pd
import suite
class SuiteCausality(unittest.TestCase):
 def test_full_future_prefix_matches(self):
  r=np.random.default_rng(314);n=700
  t0=int(pd.Timestamp('2025-05-01T00:00:00Z').value);t=t0+suite.H*np.arange(1,n+1,dtype=np.int64)
  c=100+np.cumsum(r.normal(0,.12,n));o=np.r_[100,c[:-1]]
  h=np.maximum(o,c)+r.uniform(.02,.15,n);l=np.minimum(o,c)-r.uniform(.02,.15,n)
  hr={'t':t,'open':o,'close':c,'hi':h,'lo':l,'n':r.integers(120,1000,n)}
  f={'t':t0+(suite.H//12)*np.arange(1,n*12+1,dtype=np.int64)}
  p=592;cut=int(t[p-1]);start=int(t[336]);end=int(t[-1])+1
  a=suite.signal(hr,f,start,end)
  b=suite.signal({k:v[:p] for k,v in hr.items()},{'t':f['t'][:p*12]},start,cut+1)
  self.assertEqual({k:[x for x in v if x[0]<=cut] for k,v in a.items()},b)
  self.assertEqual(len(a),20)
 def test_twenty_unique(self):self.assertEqual(len(set(suite.FAMILIES)),20)
if __name__=='__main__':unittest.main()
