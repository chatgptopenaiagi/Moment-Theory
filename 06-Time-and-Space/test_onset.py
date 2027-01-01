from itertools import product
import json
from pathlib import Path
import unittest
from onset import Window, episodes, threshold, examples


class TestOnset(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual(threshold([Window(2,5,False)],0),dict(infimum="2",first=None))
        self.assertEqual(threshold([Window(2,5,False)],3)["first"],"3")
        self.assertEqual(threshold([Window(2,5,False),Window(2,2)],0)["first"],"2")
        self.assertEqual(threshold([Window(2,2,False)],0),threshold([],0))
        self.assertIsNone(threshold([Window(1,3,True,False)],3)["first"])

    def test_reentry(self):
        r=examples()["recurrence"]
        self.assertEqual([x["status"] for x in r["episodes"]],["missed","confirmed","pending"])
        self.assertEqual([x["lag"] for x in r["episodes"]],[None,1,None])
        self.assertEqual(r["invalid_for_current_access"],[[2,5]])

    def test_censoring(self):
        self.assertIsNone(episodes([True,True],[(0,1)])["episodes"][0]["lag"])
        with self.assertRaises(ValueError):
            episodes([False,None,True],[])
        with self.assertRaises(ValueError):
            episodes([False,True],[(1,0)])

    def test_exhaustive(self):
        for seq in product((False,True),repeat=8):
            rows=episodes(seq,[])["episodes"]
            covered=[i for r in rows for i in range(r["start"],r["end_exclusive"] or 8)]
            self.assertEqual(covered,[i for i,v in enumerate(seq) if v])

    def test_snapshot(self):
        self.assertEqual(examples(),json.loads(Path(__file__).with_name("examples.json").read_text()))

    def test_relative_boundary(self):
        from onset import boundary
        self.assertEqual(boundary([Window(0,2),Window(2,4),Window(7,7)],0),[4,7])
        self.assertEqual(boundary([Window(0,2,True,False),Window(2,4,False)],0),[2,4])
        self.assertEqual(boundary([],0),[])
