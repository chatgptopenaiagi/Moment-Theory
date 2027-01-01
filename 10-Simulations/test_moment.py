import json
import unittest
from fractions import Fraction
from pathlib import Path
import moment as m


class Checks(unittest.TestCase):
    def test_memory_bound(self):
        for n in range(1, 4):
            for k in range(1, 4):
                self.assertEqual(m.recall(n, k), Fraction(min(n, k), n))

    def test_dependencies(self):
        rules = {'key': {'door'}, 'door': {'key'}}
        self.assertEqual(m.unlock(rules), [])
        self.assertEqual(m.unlock(rules, ['key']), ['door', 'key'])

    def test_windows(self):
        self.assertEqual(m.starts([(0, 2), (5, 6)], 2), [0])
        self.assertEqual(m.starts([(1, 1)], 0), [1])
        with self.assertRaises(ValueError):
            m.starts([], -1)

    def test_all_three_node_graphs(self):
        for mask in range(512):
            g = {i: {j for j in range(3) if mask >> (3*i+j) & 1}
                 for i in range(3)}
            for i in g:
                r = m.reachable(g, i)
                two = set().union(*(g[j] for j in g[i]))
                self.assertEqual(r, {i} | g[i] | two)
                for j in g[i]:
                    self.assertLessEqual(m.reachable(g, j), r)

    def test_execution(self):
        self.assertEqual(m.execute((0, 1), (0,)), Fraction(1, 2))
        self.assertEqual(m.execute((0, 0), (0, 1)), Fraction(1, 2))
        self.assertEqual(m.execute((1, 0), (0, 1)), 1)

    def test_bridge(self):
        self.assertNotIn('B1', m.dual(False))
        self.assertIn('B1', m.dual(True))

    def test_latency(self):
        for h in range(10):
            for d in range(10):
                self.assertEqual(m.timely(h, d), 0 in m.starts([(0, h)], d))

    def test_vehicle(self):
        self.assertEqual(m.run()['vehicle_km'], ['8', '10', '10'])

    def test_snapshot(self):
        path = Path(__file__).resolve().parents[1] / '13-Experiments/results.json'
        self.assertEqual(m.run(), json.loads(path.read_text()))
