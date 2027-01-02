from .bench import *
import unittest
class Tests(unittest.TestCase):
    def test_common(self):
        for seed in range(3):
            for a in ARMS:
                for r in trial(seed,a,True)['rows']:
                    self.assertEqual(r['q'],r['miss'])
                    self.assertEqual(r['pred'],r['truth'])

    def test_static(self):
        r=trial(1,'fixed',False)['rows']
        self.assertTrue(all(x['q']==0 for x in r))

    def test_schedule(self):
        self.assertEqual(len(set(schedule())),660)
