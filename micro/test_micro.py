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

    def test_archive(self):
        import json
        from pathlib import Path
        from dataclasses import asdict
        raw=json.loads(Path(__file__).with_name('raw.json').read_text())
        as_json=lambda obj: json.loads(json.dumps(obj,default=str))
        self.assertEqual(raw['scenarios'],as_json(sensitivities()))
        self.assertEqual(raw['events'],timeline(Case()))
        self.assertEqual(set(raw['decisions']),set(cases()))
        for k,s in cases().items():
            row=raw['decisions'][k]
            self.assertEqual(as_json(asdict(s)),row['inputs'])
            self.assertEqual(as_json(evaluator(s)),row['reference'])
            for label,method in [('sheet',sheet),('temporal',temporal)]:
                decision,amount=method(s)
                self.assertEqual(as_json(amount),row[label]['amount'])
                self.assertEqual(decision,row[label]['action'])
                self.assertEqual(decision,row['reference'][0])
                if amount is not None:
                    self.assertLess(abs(amount-D(row['reference'][1])),D('0.01'))
        self.assertEqual(raw['gate'],'NO-GO')

    def test_thresholds(self):
        data=sensitivities()
        for k in data:
            row=data[k]
            self.assertLess(row['previous'],TARGET)
            self.assertGreaterEqual(row['reached'],TARGET)
        self.assertEqual([data[k]['month'] for k in ('base','saving','return','real')],[317,269,271,391])
