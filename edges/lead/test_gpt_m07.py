import unittest
import numpy as np
from .gpt_m07 import setup, resolve


class TestSetup(unittest.TestCase):
    def setUp(self):
        self.bars=np.tile([100.,101.,99.,100.],(8,1))
        self.signal=dict(side=1,stop=98.)

    def test_cancel(self):
        self.bars[0,2]=98
        self.assertEqual(resolve(self.signal,self.bars)['status'],'cancel')

    def test_next_open(self):
        self.bars[1,0]=97
        self.assertEqual(resolve(self.signal,self.bars)['status'],'cancel')

    def test_both(self):
        self.bars[1]=[100,105,97,100]
        self.assertEqual(resolve(self.signal,self.bars)['exit'],98)

    def test_gap(self):
        self.bars[3]=[96,101,95,100]
        self.assertEqual(resolve(self.signal,self.bars)['exit'],96)

    def test_cost(self):
        out=resolve(self.signal,self.bars)
        self.assertAlmostEqual(out['r2'],-.01)
        self.assertEqual(out['reason'],'time')

    def test_short(self):
        self.bars[-1,2]=96
        out=resolve(dict(side=-1,stop=102.),self.bars)
        self.assertAlmostEqual(out['r5'],1.975)

    def test_context(self):
        p=np.tile([100.,101.,99.,100.],(96,1))
        p[-4]=[104,105,100,100]
        p[-1]=[100,104,99,103]
        self.assertTrue(setup(p)['confirmed'])
        p[-2,1]=103
        self.assertFalse(setup(p)['confirmed'])
