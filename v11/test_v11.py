import unittest
import json
from copy import deepcopy
from .evolution import BASE, fixtures, diagnose, changes, device
from .verify import verify
from .economics import break_even, compare, cumulative, PHASES
from .real.summarize import summarize


class Tests(unittest.TestCase):
    def test_bound(self):
        for m in fixtures():
            record = diagnose(m)
            self.assertTrue(verify(m,record))
            for key in ["version","C","T","O","evidence","R","budget"]:
                changed = deepcopy(m)
                changed[key] = None
                self.assertFalse(verify(changed,record))

    def test_six_cases(self):
        self.assertEqual([diagnose(m)["verdict"] for m in fixtures()],
                         ["UNKNOWN","ACCESSIBLE","INACCESSIBLE_IN_MODEL",
                          "ACCESSIBLE","INACCESSIBLE_IN_MODEL","UNKNOWN","UNKNOWN","UNKNOWN"])

    def test_incomplete(self):
        m = fixtures()[0]
        r = diagnose(m)
        self.assertIsNone(r["certificate"])
        r.update(verdict="INACCESSIBLE_IN_MODEL",certificate={"closed":["start"]})
        self.assertFalse(verify(m,r))
        n = deepcopy(m)
        n["T"] = []
        n["budget"] = 0
        self.assertEqual(diagnose(n)["verdict"], "UNKNOWN")

    def test_candidate(self):
        m = fixtures()[5]
        r = diagnose(m)
        r.update(verdict="ACCESSIBLE", certificate={"walk":[1]})
        self.assertFalse(verify(m,r))

    def test_delta(self):
        a,b = fixtures()[3:5]
        self.assertEqual(changes(a,b)["T"]["removed"],[a["T"][1]])
        self.assertFalse(verify(b,diagnose(a)))

    def test_monotone(self):
        m = fixtures()[1]
        for mask in range(512):
            vertices = m["X"]
            edges = [[a,b,[]] for i,a in enumerate(vertices) for j,b in enumerate(vertices)
                     if mask & (1 << (3*i+j))]
            if diagnose(dict(m,T=edges))["verdict"] == "ACCESSIBLE":
                for v in vertices:
                    plus = edges+[["start",v,[]]]
                    self.assertEqual(diagnose(dict(m,T=plus))["verdict"], "ACCESSIBLE")

    def test_economics(self):
        self.assertEqual(break_even(72,1,"1/4"),(96,97))
        self.assertEqual(break_even(1,1,1),(None,None))
        self.assertEqual(break_even(0,1,1),(1,None))
        self.assertEqual(cumulative(2,[(5,1),(1,8)]),[2,-5])
        x = dict.fromkeys(PHASES,1)
        x.update(accepted=True,independent=True,goal="a",criterion="b",unit="credits")
        self.assertEqual(compare(x,dict(x,model=2)),dict(G_T="-1",G_E="UNKNOWN",G_C="UNKNOWN"))
        for y in (dict(x,goal="d"),dict(x,independent=False),dict(x,accepted=False)):
            with self.assertRaises(ValueError):
                compare(x,y)

    def test_frozen(self):
        for name,models in [("device",device()),("synthetic",fixtures())]:
            records = json.loads((BASE/f"{name}-records.json").read_text())
            self.assertEqual(records,[diagnose(m) for m in models])
        self.assertEqual(summarize(),json.loads((BASE/"real/summary.json").read_text()))

    def test_interpretation(self):
        from .assess import classify
        labels = classify("synthetic")
        self.assertEqual(labels["S1"],"EXISTING_ROUTE_DISCOVERED")
        self.assertEqual(labels["S2"],"PRIOR_ACCESS_RETRACTED")
        self.assertEqual(labels["S3"],"CONFIGURATION_REPAIR")
        self.assertEqual(labels["S5"],"UNVALIDATED_MECHANISM")
        self.assertEqual(labels["S7"],"INSUFFICIENT_EVIDENCE")
        self.assertEqual(classify("device")["V4"],"PREVIOUSLY_UNREPRESENTED_ROUTE")

    def test_clock(self):
        from .real.clock import timing
        t = timing()
        self.assertAlmostEqual(sum(t["seconds"].values()),t["wall_to_series_end"])
        self.assertTrue(all(t[k]=="UNKNOWN" for k in ("G_T","G_E","G_C")))

    def test_real_evidence(self):
        from .real.review import review
        self.assertEqual(review(),json.loads((BASE/"real/review.json").read_text()))

    def test_repair_vs_cut(self):
        m = fixtures()[2]
        before = diagnose(m)
        self.assertEqual(before["verdict"],"INACCESSIBLE_IN_MODEL")
        new = fixtures()[3]
        before.update(model=new,version=new["version"])
        self.assertFalse(verify(new,before))

    def test_zero_budget_and_nonempty_cut(self):
        m = dict(fixtures()[0],budget=0)
        self.assertEqual(diagnose(m)["verdict"],"UNKNOWN")
        m.update(budget=100, C=["key"])
        self.assertEqual(diagnose(m)["certificate"]["closed"],["middle","start"])
