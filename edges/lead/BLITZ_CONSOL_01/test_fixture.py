from fixture import *
from dataclasses import replace
import unittest
def toy():
    a=[]
    def add(o,h,l,c):
        end=(len(a)+1)*STEP
        a.append(Bar(end,o,h,l,c,end))
    add(120,120.1,119.9,120)
    for i in range(96): add(120,120.1,119.9,120)
    for i in range(24):
        o=120-i*.4; c=o-.4; add(o,o+.12,c-.12,c)
    c=a[-1].c
    for i in range(6): add(c,c+.1,c-.1,c)
    add(c,c+.02,c-.15,c-.12)
    add(c-.12,c-.10,c-.4,c-.31)
    o=a[-1].c; add(o,o+.05,o-.4,o-.3) # entry bar red
    o=a[-1].c; add(o,o+.15,o-.05,o+.10) # green: exit at following open
    for i in range(7):
        o=a[-1].c; add(o,o+.05,o-.2,o-.15)
    return a
class Checks(unittest.TestCase):
    t=128
    def setUp(self):
        self.a=toy(); self.now=self.a[self.t].end
    def d(self): return decision(self.a,self.t,self.now)
    def test_signal(self): self.assertEqual(self.d(),'paper_candidate')
    def test_history(self): self.assertEqual(decision(self.a,127,self.now),'missing_history')
    def test_not_final(self):
        self.a[128]=replace(self.a[128],final=False)
        self.assertEqual(self.d(),'unverified_history')
    def test_late(self):
        self.a[128]=replace(self.a[128],received=self.now+1)
        self.assertEqual(self.d(),'unverified_history')
    def test_gap(self):
        self.a[44]=replace(self.a[44],end=self.a[44].end+STEP,received=self.a[44].received+STEP)
        self.assertEqual(self.d(),'unverified_history')
    def test_bad_price(self):
        self.a[44]=replace(self.a[44],l=float('nan'))
        self.assertEqual(self.d(),'unverified_history')
    def test_no_regime(self):
        for i in range(97,121):
            b=self.a[i]; self.a[i]=replace(b,o=120,h=120.1,l=119.9,c=120)
        self.assertEqual(self.d(),'no_regime')
    def test_no_box(self):
        self.a[124]=replace(self.a[124],h=self.a[124].h+5)
        self.assertEqual(self.d(),'no_box')
    def test_doji(self):
        self.a[128]=replace(self.a[128],c=self.a[128].o)
        self.assertEqual(self.d(),'no_confirmation')
    def test_equal_box_low(self):
        x=self.a[127]; y=self.a[128]; low=min(b.l for b in self.a[121:127])
        self.a[127]=replace(x,c=x.o-.01)
        self.a[128]=replace(y,o=x.o-.01,h=x.o,c=low,l=low-.1)
        self.assertEqual(self.d(),'no_confirmation')
    def test_prefix_invariance(self):
        self.a[129]=replace(self.a[129],c=float('nan'))
        self.assertEqual(self.d(),'paper_candidate')
        self.assertEqual(markout(self.a,128,self.now)['status'],'unresolved_outcome')
    def test_entry_exit_and_cost(self):
        m=markout(self.a,128,self.now)
        self.assertEqual(m['entry_index'],129)
        self.assertEqual(m['green_exit']['exit_index'],131)
        self.assertEqual(m['time_exit']['exit_index'],137)
        self.assertAlmostEqual(m['green_exit']['gross_bp']-m['green_exit']['net_bp'],14)
        self.assertAlmostEqual(m['green_exit']['net_bp']-m['green_exit']['stress_bp'],14)
    def test_no_green(self):
        for i in range(129,137):
            b=self.a[i]; self.a[i]=replace(b,c=b.o)
        m=markout(self.a,128,self.now)
        self.assertEqual(m['green_exit'],m['time_exit'])
    def test_late_signal_mark(self):
        self.a[128]=replace(self.a[128],received=self.now+1)
        self.assertEqual(decision(self.a,128,self.now+1),'paper_candidate')
        self.assertEqual(markout(self.a,128,self.now+1)['status'],'unresolved_idealized_clock')
    def test_late_exit_mark(self):
        b=self.a[130]; self.a[130]=replace(b,received=b.end+1)
        self.assertEqual(markout(self.a,128,self.now)['status'],'unresolved_idealized_clock')
    def test_incomplete(self):
        self.assertEqual(markout(self.a[:133],128,self.now)['status'],'unresolved_outcome')
if __name__=='__main__': unittest.main()
