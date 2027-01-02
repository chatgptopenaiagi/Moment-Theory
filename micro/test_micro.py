from unittest import TestCase
from .calc import *


class Arithmetic(TestCase):
    def test_end_month(self):
        self.assertEqual(balance(1,D(100),D(20),D('1.1')),130)

    def test_flat(self):
        self.assertEqual(balance(8,D(100),D(10),D(1)),180)

    def test_first(self):
        self.assertEqual(scenario(c=TARGET)['month'],0)
        self.assertIsNone(scenario(c=D(0),p=D(0))['month'])

    def test_duration(self):
        s=replace(Case(),rate=D(0),duration=3,length=2)
        self.assertEqual([extra(s,t,1,False) for t in (0,1,5,6,7,8)],
                         [0,-2400,-2400,-1900,-1400,-1400])

    def test_synthetic_other(self):
        for n in (3,16,64,229):
            s=replace(Case(),prob=D('0.33'),rate=D('0.03'),horizon=n)
            for method in (temporal,sheet):
                self.assertLess(abs(method(s)[1]-evaluator(s)[1]),D('1e-30'))

    def test_boundary(self):
        for method in (temporal,sheet,evaluator):
            s=replace(Case(),access=2,expiry=2)
            self.assertEqual(method(s),('DEFER',None))
