import unittest,json
from itertools import product
from .revision import Registry,fixture,labels,POS,NEG,UNK,OLD,BOTH
from .policies import infer
from .pilot import run,cases
from .metrics import load,evaluate,neural,BASE
from .models import lag,gains,delay_bounds,stochastic,control
from .validate import validate


class Checks(unittest.TestCase):
    def test_revision(self):
        h=fixture()
        self.assertEqual([s["K"]["A"] for s in h],[UNK,POS,POS,OLD,POS,NEG,UNK,BOTH])
        self.assertTrue(h[2]["decision_enabled"])
        self.assertFalse(h[7]["decision_enabled"])
        self.assertEqual(h[7]["valid_certificates"],[])
        self.assertEqual(len(h[1]["supports"]["A"]),2)
        self.assertIn("decision",h[3]["lost"])
        self.assertNotIn("x",h[0]["supports"])

    def test_grounded_cycle(self):
        self.assertEqual(labels([("x","root")],[("x",["y"]),("y",["x"])])["y"],{frozenset(["root"])})

    def test_scope(self):
        r=Registry("1","o","here",[])
        self.assertEqual(r.update(0,[("s","A",3,"there")])["K"]["A"],UNK)
        with self.assertRaises(ValueError):
            r.update(0)

    def test_economics(self):
        self.assertEqual(list(gains(4,[(7,2,1),(7,2,0),(7,2,11)])),[0,5,-1])
        self.assertEqual(list(gains(4,[(7,2,None)])),[])

    def test_control(self):
        self.assertEqual(control(),[])
        self.assertEqual(stochastic(),["1/2","3/4","7/8"])

    def test_time(self):
        self.assertEqual(lag(1,3,5)["knowledge"],2)
        self.assertIsNone(lag(None,3,4))
        self.assertEqual(delay_bounds(2,5,6),[1,4])
        with self.assertRaises(ValueError):
            lag(1,4,3)

    def test_agreement(self):
        for vals in product((None,0,1),repeat=3):
            known={i:v for i,v in enumerate(vals) if v is not None}
            self.assertEqual(len({infer(known,a) for a in "ABCDEF"}),1)

    def test_replay(self):
        old=load("symbolic")
        for x,(i,a) in zip(old,cases()):
            new=run(i,a)
            for t,u in zip(x["ticks"],new["ticks"]):
                self.assertEqual(t["metrics"],u["metrics"])
                self.assertEqual(t["epistemic"],u["epistemic"])
        scores=evaluate(old)
        scores["neural"]=neural(load("readout"),old)
        self.assertEqual(scores,json.loads((BASE/"scores.json").read_text()))
        validate()

    def test_distinct_axes(self):
        from .models import assessment,pareto
        s=assessment(fixture()[1],"UNDETERMINED_IN_MODEL")
        self.assertEqual(s["V"]["A"],[None,POS])
        self.assertEqual(s["V"]["U"],[None,UNK])
        self.assertEqual(pareto({"B":[3,8],"F":[19,0],"G":[19,8]}),["B","F"])

    def test_conflict_is_not_authority(self):
        r=Registry("1","O","here",[("A",["p"]),("certificate",["A"]),("decision",["certificate"])])
        s=r.update(0,[("a","p",4,"here"),("b","!p",4,"here")])
        self.assertFalse(s["decision_enabled"])
        self.assertIn("p",s["conflicts"])
        self.assertTrue(r.update(1,withdraw=["b"])["decision_enabled"])
