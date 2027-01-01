import unittest
import json
from copy import deepcopy
from pathlib import Path
from .device import evidence
from .epistemic import diagnose,POSITIVE
from .check import check
from .selection import value
from .analysis import analyze


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.m=evidence()
        self.rows=self.m["observations"]

    def test_path(self):
        r=diagnose(self.m,20)
        self.assertEqual(r["verdict"],POSITIVE)
        self.assertTrue(check(self.m,r))
        r["certificate"]["walk"].pop()
        self.assertFalse(check(self.m,r))

    def test_gap(self):
        for status in ("ASSUMED","UNKNOWN"):
            self.rows[1]["status"]=status
            r=diagnose(self.m,20)
            self.assertEqual(r["verdict"],"UNKNOWN")
            self.assertEqual(len(r["investigate"]),1)

    def test_refutation(self):
        self.rows[1]["status"]="REFUTED"
        r=diagnose(self.m,20)
        self.assertEqual(r["verdict"],"INACCESSIBLE_IN_MODEL")
        self.assertIn("COVERAGE_UNJUSTIFIED",r["warnings"])
        self.assertTrue(check(self.m,r))
        r["certificate"]["closed"]=r["certificate"]["closed"][:1]
        self.assertFalse(check(self.m,r))

    def test_conflict(self):
        self.rows.append(dict(self.rows[0],status="REFUTED"))
        r=diagnose(self.m,20)
        self.assertEqual(r["verdict"],"UNKNOWN")
        self.assertIn("CONTRADICTION:0",r["warnings"])

    def test_mixed_conditions(self):
        self.rows[1]["conditions"]="Debian"
        self.assertEqual(diagnose(self.m,20)["verdict"],"UNKNOWN")

    def test_noncomposable(self):
        self.rows[0]["end"][1]="spent"
        self.assertEqual(diagnose(self.m,20)["verdict"],"INACCESSIBLE_IN_MODEL")

    def test_bad_hash(self):
        r=diagnose(self.m,20)
        self.rows[0]["sha256"]="bad"
        self.assertFalse(check(self.m,r))
        self.assertIn("BAD_ARTIFACT:0",diagnose(self.m,20)["warnings"])

    def test_budget(self):
        self.assertEqual(diagnose(self.m,0)["verdict"],"UNKNOWN")

    def test_all_status_combinations(self):
        from itertools import product
        for states in product(("REFUTED","ASSUMED","UNKNOWN","VERIFIED"),repeat=3):
            for row,status in zip(self.rows,states):
                row["status"]=status
            v="INACCESSIBLE_IN_MODEL" if "REFUTED" in states else (
              POSITIVE if set(states)=={"VERIFIED"} else "UNKNOWN")
            r=diagnose(self.m,20)
            self.assertEqual(r["verdict"],v)
            self.assertTrue(check(self.m,r))

    def test_prior(self):
        worlds=list(range(4))
        self.assertNotIn("expected_bits_per_cost",value(worlds,bool,1))
        self.assertGreater(value(worlds,lambda i:i<2,1,[.25]*4)["expected_bits_per_cost"],
                           value(worlds,bool,1,[.25]*4)["expected_bits_per_cost"])
        with self.assertRaises(ValueError):
            value(worlds,bool,0)

    def test_replay(self):
        for filename in ("runs","repeat"):
            self.assertEqual(analyze(f"v12/{filename}.jsonl"),json.loads(
                Path(f"v12/{filename}-summary.json").read_text())["benchmark"])

    def test_decision_counterexample(self):
        from .selection import decision_value
        d=lambda i:i==0
        def run(f):
            return decision_value(range(4),f,[.25]*4,d,1)
        a,b=run(lambda i:i<2),run(d)
        self.assertGreater(a["expected_bits_per_cost"],b["expected_bits_per_cost"])
        self.assertLess(a["change_probability"],b["change_probability"])
