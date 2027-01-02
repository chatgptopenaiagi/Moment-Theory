import unittest
import json
from pathlib import Path
from .machine_report import summarize
from .productivity import solve,items


class Machine(unittest.TestCase):
    def test_threshold(self):
        self.assertEqual(solve(2,3,5),'OK')
        self.assertEqual(solve(2,3,6),'LOSS')

    def test_balance(self):
        self.assertEqual(sum(solve(*x)=='OK' for x in items(15500)),4)

    def test_reject_incomplete(self):
        with self.assertRaises(AssertionError):
            summarize([])

    def test_archived(self):
        d=Path(__file__).parent
        data=list(map(json.loads,(d/'machine.jsonl').read_text().splitlines()))
        self.assertEqual(summarize(data),json.loads((d/'machine.json').read_text()))
