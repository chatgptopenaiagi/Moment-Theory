import json
import unittest
from copy import deepcopy
from .lab import scenario, suite
from .engine import analyze, YES, NO, MAYBE
from .run import ROOT, produce
from .check import verify, walk_or_cut
from .windows import synchronize


class DiagnosticTests(unittest.TestCase):
    def test_replay(self):
        for m in suite():
            with self.subTest(m["id"]):
                name = m["id"]+".json"
                trusted = json.loads((ROOT/"models"/name).read_text())
                saved = json.loads((ROOT/"reports"/name).read_text())
                self.assertEqual(m, trusted)
                self.assertTrue(verify(trusted, saved))
                self.assertEqual(saved, produce(m))

    def test_expected(self):
        prices = [0, 8, 11, 2, 0, 2, 3, "+infinity", 1, 1, None, 0,
                  "+infinity", 3, 0, 3, 0, None, None, None]
        for i, cost in enumerate(prices, 1):
            r = analyze(scenario(i))
            self.assertEqual(r["cost"]["minimum"], cost)
            verdict = MAYBE if i in (11, 19, 20) else YES if cost == 0 else NO
            self.assertEqual(r["verdict"], verdict)

    def test_corrupt_walk(self):
        m = scenario(12)
        for bad in ([], [-1], [True], [0, 0], [999], None, ["0"]):
            r = analyze(m)
            r["certificate"]["walk"] = bad
            self.assertFalse(verify(m, r))
        self.assertTrue(produce(m)["forged_walk_rejected"])

    def test_false_cut(self):
        m = scenario(2)
        for cut in ([], ["Termux"], ["Termux", m["goal"]]):
            r = analyze(m)
            r["certificate"]["closed"] = cut
            self.assertFalse(verify(m, r))

    def test_all_cuts_three_vertices(self):
        for mask in range(512):
            edges = [[i, j, []] for i in range(3) for j in range(3)
                     if mask & (1 << (3*i+j))]
            accepts = False
            for cut in ([0], [0, 1]):
                try:
                    walk_or_cut(edges, 0, 2, set(), NO, {"closed": cut})
                    accepts = True
                except ValueError:
                    pass
            self.assertEqual(accepts, not (mask & 4 or (mask & 2 and mask & 32)))

    def test_zero_move(self):
        walk_or_cut([], "x", "x", set(), YES, {"walk": []})
        with self.assertRaises(ValueError):
            walk_or_cut([], "x", "x", set(), NO, {"closed": ["x"]})

    def test_cheating(self):
        m = scenario(6)
        for modify in (lambda r: r["candidates"].pop(), lambda r: r["pareto"].clear(),
                       lambda r: r["cost"].update(minimum=8),
                       lambda r: r["candidates"][1].update(cost=[0]*6),
                       lambda r: r["minimal_blockers"].clear(),
                       lambda r: r["timing"].update(index="1")):
            r = deepcopy(analyze(m))
            modify(r)
            self.assertFalse(verify(m, r))

    def test_unknown_never_infinite(self):
        for i in (11, 19, 20):
            m = scenario(i)
            r = analyze(m)
            self.assertIsNone(r["cost"]["upper"])
            r["cost"]["minimum"] = "+infinity"
            self.assertFalse(verify(m, r))

    def test_partial(self):
        r = analyze(scenario(18))
        self.assertEqual((r["cost"]["lower"], r["cost"]["upper"]), (2, 8))
        self.assertFalse(r["complete"])

    def test_duality(self):
        self.assertEqual(analyze(scenario(9))["minimal_blockers"], [["cpu", "gpu"]])
        self.assertEqual(analyze(scenario(9))["minimal_relaxations"], [["cpu"], ["gpu"]])
        self.assertEqual(len(analyze(scenario(3))["minimal_blockers"]), 3)

    def test_reuse_and_order(self):
        r = analyze(scenario(7))
        walk = r["candidates"][1]["certificate"]["walk"]
        self.assertEqual(sum("runtime" in scenario(7)["edges"][i][2] for i in walk), 2)
        m = scenario(14)
        r = analyze(m)
        self.assertEqual(r["cost"]["best_known"], [["mount", "install_arch"]])
        r["candidates"][2]["actions"].reverse()
        self.assertFalse(verify(m, r))

    def test_sync(self):
        a, b = [analyze(scenario(i))["timing"] for i in (4, 5)]
        self.assertEqual(a["index"], b["index"])
        self.assertEqual(a["interval"], [])
        self.assertEqual(b["interval"], ["5", "5"])
        self.assertIsNone(analyze(scenario(17))["timing"]["index"])
        w = scenario(1)["windows"]
        w["latency"] = "11"
        self.assertEqual(synchronize(w)["obstacle"], "TEMPORAL_CONSTRAINT")

    def test_cache(self):
        for m in suite():
            if m["id"].startswith("18"):
                continue
            a, b = analyze(m), analyze(m, False)
            x, y = a.pop("resources"), b.pop("resources")
            self.assertEqual(a, b)
            if m["id"].startswith("06"):
                self.assertLess(x["expanded"], y["expanded"])
                self.assertEqual(a["pareto"], [["expand"], ["tile"]])

    def test_resource_versus_phase(self):
        for i, expected in [(21, ["RESOURCE_DEFICIT"]), (22, ["TEMPORAL_CONSTRAINT"]),
                            (23, ["MEMORY_LIMIT", "RESOURCE_DEFICIT"])]:
            self.assertEqual(produce(scenario(i))["obstacles"], expected)

    def test_all_execution_masks(self):
        # Independently evaluate the uninterrupted branch formula.
        for mask in range(256):
            m = scenario(1)
            keys = ["cpu", "gpu", "arch_lib", "deb_lib", "arch_blender",
                    "deb_blender", "ram", "shared"]
            m["missing"] = [k for j, k in enumerate(keys) if mask & (1 << j)]
            expected = mask & 3 != 3 and (mask & 20 == 0 or mask & 40 == 0) and mask & 192 == 0
            self.assertEqual(produce(m)["verdict"], YES if expected else NO)

    def test_boolean_edge_spoof(self):
        m = scenario(1)
        r = json.loads(json.dumps(produce(m)))
        r["certificate"]["walk"][0] = False
        self.assertFalse(verify(m, r))

    def test_invalid_even_without_resources(self):
        m = scenario(21)
        m["windows"]["C"] = ["10", "9"]
        self.assertEqual(produce(m)["verdict"], MAYBE)
