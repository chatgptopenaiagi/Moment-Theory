"""Finite monotone diagnostic engine. Unit of search work: dequeued vertex."""
from collections import deque
from itertools import combinations
from .windows import synchronize

YES, NO, MAYBE = "ACCESSIBLE", "INACCESSIBLE_IN_MODEL", "UNKNOWN"


def subsets(keys):
    for n in range(len(keys)+1):
        yield from combinations(sorted(keys), n)


def search(m, blocked, stats, start=None):
    root = start or m["start"]
    todo, paths = deque([root]), {root: []}
    while todo:
        if stats["expanded"] >= m["budget"]:
            return MAYBE, None
        stats["expanded"] += 1
        u = todo.popleft()
        if u == m["goal"]:
            return YES, {"walk": paths[u]}
        for i, (a, b, needs) in enumerate(m["edges"]):
            if a == u and b not in paths and blocked.isdisjoint(needs):
                paths[b] = paths[u]+[i]
                todo.append(b)
        stats["peak_queue"] = max(stats["peak_queue"], len(todo))
    return NO, {"closed": sorted(paths)}


def bundles(actions):
    for group in subsets(actions):
        order = []
        while len(order) < len(group):
            next_action = next((k for k in group if k not in order and
                                set(actions[k]["requires"]) <= set(order)), None)
            if not next_action:
                break
            order.append(next_action)
        else:
            yield order


def frontier(rows):
    return [r["actions"] for r in rows if not any(
        s["cost"] != r["cost"] and all(x <= y for x, y in zip(s["cost"], r["cost"]))
        for s in rows)]


def analyze(m, reuse=True):
    stats = dict(expanded=0, peak_queue=0, budget=m["budget"])
    try:
        sync = synchronize(m["windows"])
    except (ValueError, ZeroDivisionError):
        sync = None
    valid = sync is not None and m["data"] == "complete"
    blocked = set(m["missing"])
    types = dict(m["types"])
    if sync and sync["obstacle"]:
        blocked.add("slot")
        types["slot"] = sync["obstacle"]
    # Same remaining guards imply exactly the same admissible graph.
    cache = {}
    stats["cache_hits"] = 0

    def solve(left):
        key = frozenset(left)
        if reuse and key in cache:
            stats["cache_hits"] += 1
            return cache[key]
        result = search(m, left, stats) if valid else (MAYBE, None)
        if result[0] != MAYBE:
            cache[key] = result
        return result

    rows = []
    for order in bundles(m["actions"]):
        left = blocked.copy()
        cost = [0]*len(m["units"])
        for k in order:
            action = m["actions"][k]
            left.difference_update(action["grants"])
            cost = [a+b for a, b in zip(cost, action["cost"], strict=True)]
        verdict, cert = solve(left)
        rows.append(dict(actions=order, cost=cost, verdict=verdict, certificate=cert))
    base = rows[0]
    winners = [r for r in rows if r["verdict"] == YES]
    pending = [r for r in rows if r["verdict"] == MAYBE]
    upper = min((r["cost"][0] for r in winners), default=None)
    lower = min((r["cost"][0] for r in winners+pending), default=None)
    exact = "+infinity" if lower is None else upper if upper == lower else None
    repairs, cuts, obstacles = [], [], []
    gap = previous = None
    diagnostic_complete = False
    if base["verdict"] == MAYBE:
        obstacles = ["MODEL_INCONSISTENCY" if sync is None else
                     "COMPUTATIONAL_LIMIT" if valid else "UNKNOWN_OBSTACLE"]
    elif base["verdict"] == YES:
        gap, diagnostic_complete = 0, True
    else:
        # Counterfactual relaxation of guards, distinct from purchasable changes.
        for group in subsets(blocked):
            if any(set(r) <= set(group) for r in repairs):
                continue
            result, _ = solve(blocked-set(group))
            if result == MAYBE:
                break
            if result == YES:
                repairs.append(list(group))
        else:
            diagnostic_complete = True
            gap = int(bool(repairs))
            for group in subsets(blocked):
                if all(set(group).intersection(r) for r in repairs) and not any(
                        set(c) <= set(group) for c in cuts):
                    cuts.append(list(group))
            obstacles = sorted({types[g] for cut in cuts for g in cut})
            if not repairs:
                obstacles = ["STRUCTURAL_CONSTRAINT"]
        if not diagnostic_complete:
            obstacles = ["UNKNOWN_OBSTACLE"]
        if "prior_move" in m:
            u, v = m["prior_move"]
            if v == m["start"] and [u, v, []] in m["edges"]:
                before, previous = search(m, blocked, stats, u)
                if before == YES:
                    obstacles.append("IRREVERSIBLE_TRANSITION")
    minimal = [r["actions"] for r in winners if not any(
        set(s["actions"]) < set(r["actions"]) for s in winners)]
    return dict(experiment=m["id"], version=m["version"], source=m["source"],
                initial=dict(state=m["start"], missing=sorted(blocked), windows=m["windows"]),
                goal=m["goal"], verdict=base["verdict"], certificate=base["certificate"],
                path=[m["edges"][i] for i in base["certificate"]["walk"]]
                if base["verdict"] == YES else None,
                obstacles=obstacles, minimal_blockers=cuts, minimal_relaxations=repairs,
                diagnosis_complete=diagnostic_complete, prior_certificate=previous,
                interventions=m["actions"], candidates=rows, units=m["units"],
                cost=dict(minimum=exact, lower="+infinity" if lower is None else lower,
                          upper="+infinity" if lower is None else upper,
                          best_known=[r["actions"] for r in winners if r["cost"][0] == upper]),
                pareto=frontier(winners), complete=not pending, minimal_known=minimal,
                timing=sync, observer_gap=gap, resources=stats,
                assumptions=["SIMULATED", "monotone permanent setup before horizon",
                             "single fixed-duration job", "closed intervals",
                             "finite catalog only", "no physical validation"])
