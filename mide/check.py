"""Standalone verifier. Trusted input: finite model JSON. Never import the solver."""
import json
import sys
from fractions import Fraction
from pathlib import Path


def require(ok):
    if not ok:
        raise ValueError("certificate rejected")


def walk_or_cut(edges, root, goal, absent, verdict, proof):
    if verdict == "UNKNOWN":
        require(proof is None)
        return
    if verdict == "ACCESSIBLE":
        require(set(proof) == {"walk"} and type(proof["walk"]) is list)
        here = root
        for idx in proof["walk"]:
            require(type(idx) is int and 0 <= idx < len(edges))
            a, b, needs = edges[idx]
            require(a == here and not absent.intersection(needs))
            here = b
        require(here == goal)
    else:
        require(verdict == "INACCESSIBLE_IN_MODEL" and set(proof) == {"closed"})
        require(type(proof["closed"]) is list)
        inv = set(proof["closed"])
        require(root in inv and goal not in inv)
        for a, b, needs in edges:
            if a in inv and absent.isdisjoint(needs):
                require(b in inv)


def audit(m, r):
    require((m["id"], m["version"], m["goal"], m["source"], m["units"]) ==
            (r["experiment"], r["version"], r["goal"], r["source"], r["units"]))
    w = m["windows"]
    missing = set(m["missing"])
    try:
        length, lag = Fraction(w["duration"]), Fraction(w["latency"])
        ref, deadline = map(Fraction, w["L"])
        require(ref <= deadline and min(lag, length) >= 0)
        left, right = ref+lag, deadline
        for key in "PARC":
            if key == "R" and w[key] == []:
                left = right+1
                continue
            start, end = map(Fraction, w[key])
            require(start <= end)
            left, right = max(left, start), min(right, end-length)
    except (ValueError, ZeroDivisionError):
        valid = False
        require(r["timing"] is None)
    else:
        valid = m["data"] == "complete"
        if left > right:
            missing.add("slot")
        timing = r["timing"]
        require(timing["interval"] == ([] if left > right else [str(left), str(right)]))
        require(timing["reserve"] == (None if not w["R"] else str(right-left)) and timing["isolated"] is (left == right))
        require(timing["index"] == (str(max(0, right-left)/(deadline-ref))
                                    if deadline > ref else None))
    require(r["initial"] == dict(state=m["start"], windows=w, missing=sorted(missing)))
    walk_or_cut(m["edges"], m["start"], m["goal"], missing, r["verdict"], r["certificate"])
    catalog = m["actions"]
    require(r["interventions"] == catalog)
    # Independent enumeration by bit masks. Catalog prerequisites form a DAG.
    names = list(catalog)
    expected = set()
    for mask in range(1 << len(names)):
        group = frozenset(k for j, k in enumerate(names) if mask & (1 << j))
        if all(set(catalog[k]["requires"]) <= group for k in group):
            expected.add(group)
    wins, unresolved = [], []
    for row in r["candidates"]:
        seq = row["actions"]
        require(type(seq) is list and len(seq) == len(set(seq)))
        expected.remove(frozenset(seq))
        absent = missing.copy()
        for j, k in enumerate(seq):
            require(set(catalog[k]["requires"]) <= set(seq[:j]))
            absent -= set(catalog[k]["grants"])
        vector = [sum(catalog[k]["cost"][j] for k in seq) for j in range(len(m["units"]))]
        require(row["cost"] == vector and all(type(x) is int and x >= 0 for x in row["cost"]))
        v, cert = row["verdict"], row["certificate"]
        require(valid or v == "UNKNOWN")
        walk_or_cut(m["edges"], m["start"], m["goal"], absent, v, cert)
        if not seq:
            require((v, cert) == (r["verdict"], r["certificate"]))
            require(r["path"] == ([m["edges"][i] for i in cert["walk"]]
                                   if v == "ACCESSIBLE" else None))
        if v == "ACCESSIBLE":
            wins.append(row)
        if v == "UNKNOWN":
            unresolved.append(vector[0])
    require(not expected and r["complete"] is (not unresolved))
    if r["prior_certificate"] is not None:
        u, v = m["prior_move"]
        require([u, v, []] in m["edges"] and v == m["start"])
        walk_or_cut(m["edges"], u, m["goal"], missing, "ACCESSIBLE", r["prior_certificate"])
    prices = [s["cost"][0] for s in wins]
    lo = min(prices+unresolved, default="+infinity")
    hi = min(prices, default=None if unresolved else "+infinity")
    require(r["cost"] == dict(lower=lo, upper=hi, minimum=lo if lo == hi else None,
                              best_known=[s["actions"] for s in wins if s["cost"][0] == hi]))
    efficient = []
    for a in wins:
        if all(a["cost"] == b["cost"] or any(y > x for x, y in zip(a["cost"], b["cost"]))
               for b in wins):
            efficient.append(a["actions"])
    require(r["pareto"] == efficient)
    require(r["minimal_known"] == [a["actions"] for a in wins if all(
        not set(b["actions"]) < set(a["actions"]) for b in wins)])
    if "verification" in r:
        require(r["verification"] == ("VERIFIED_IN_MODEL" if r["complete"]
                                     else "PARTIAL_OR_INCONCLUSIVE"))
    # Independent forward fixed point for reported complete diagnoses.
    if r["diagnosis_complete"]:
        require(valid and r["verdict"] != "UNKNOWN")
        if r["verdict"] == "ACCESSIBLE":
            require(r["observer_gap"] == 0 and not r["obstacles"])
            require(r["minimal_relaxations"] == r["minimal_blockers"] == [])
        else:
            flags = sorted(missing)
            feasible, infeasible = [], []
            for bits in range(2**len(flags)):
                off = {k for j, k in enumerate(flags) if bits & (1 << j)}
                seen = {m["start"]}
                while True:
                    add = {v for u, v, need in m["edges"] if u in seen and off.isdisjoint(need)}
                    if add <= seen:
                        break
                    seen.update(add)
                if m["goal"] in seen:
                    feasible.append(missing-off)
                else:
                    infeasible.append(off)
            def minima(sets):
                return {frozenset(s) for s in sets if not any(t < s for t in sets)}
            require(set(map(frozenset, r["minimal_relaxations"])) == minima(feasible))
            require(set(map(frozenset, r["minimal_blockers"])) == minima(infeasible))
            require(r["observer_gap"] == int(bool(feasible)))
            classes = dict(m["types"])
            if not w["R"]:
                classes["slot"] = "RESOURCE_DEFICIT"
            elif "slot" in missing:
                short = lag > deadline-ref or any(
                    Fraction(w[k][1])-Fraction(w[k][0]) < length for k in "PARC")
                classes["slot"] = "TEMPORAL_CONSTRAINT" if short else "SYNCHRONIZATION_FAILURE"
            labels = {classes[k] for s in minima(infeasible) for k in s}
            if not feasible:
                labels.add("STRUCTURAL_CONSTRAINT")
            if r["prior_certificate"]:
                labels.add("IRREVERSIBLE_TRANSITION")
            require(labels == set(r["obstacles"]))
    else:
        require(r["observer_gap"] is None)
        if r["verdict"] == "UNKNOWN":
            cause = "MODEL_INCONSISTENCY" if r["timing"] is None else (
                "COMPUTATIONAL_LIMIT" if valid else "UNKNOWN_OBSTACLE")
            require(r["obstacles"] == [cause])
        else:
            require(r["verdict"] == "INACCESSIBLE_IN_MODEL" and
                    r["obstacles"] == ["UNKNOWN_OBSTACLE"])


def verify(model, report):
    try:
        audit(model, report)
        return True
    except (ValueError, KeyError, TypeError, IndexError, ArithmeticError, AttributeError):
        return False


if __name__ == "__main__":
    model, report = (json.loads(Path(p).read_text()) for p in sys.argv[1:])
    if not verify(model, report):
        sys.exit("REJECTED")
    print("CONSISTENT" if not report["complete"] else "VERIFIED IN MODEL")
