"""Exact disjoint accounting in seconds. Unmeasured quantities remain unknown."""
from fractions import Fraction as Q
from itertools import accumulate

PHASES = ("model", "collection", "diagnosis", "optimization", "intervention",
          "verification", "recovery", "update")


def total(phases):
    if any(phases.get(k) is None for k in PHASES):
        return None
    times = [Q(phases[k]) for k in PHASES]
    if min(times) < 0:
        raise ValueError("negative time")
    return sum(times)


def compare(a, b):
    keys = ("goal", "criterion", "unit")
    if not all(a.get(k) and a[k] == b.get(k) for k in keys) or not (
            a.get("accepted") and b.get("accepted") and a.get("independent") and b.get("independent")):
        raise ValueError("unmatched outcomes or contaminated comparison")
    def gain(x, y):
        return "UNKNOWN" if None in (x,y) else str(Q(x)-Q(y))
    return dict(G_T=gain(total(a), total(b)), G_E=gain(a.get("joules"), b.get("joules")),
                G_C=gain(a.get("cost"), b.get("cost")))


def break_even(setup, traditional, recurring):
    setup, traditional, recurring = map(Q, (setup, traditional, recurring))
    if min(setup, traditional, recurring) < 0:
        raise ValueError("negative time")
    delta = traditional-recurring
    if delta <= 0:
        return (1 if setup == delta == 0 else None, None)
    return max(1, -(-setup//delta)), setup//delta+1


def cumulative(setup, pairs):
    return list(accumulate((Q(a)-Q(b) for a,b in pairs), initial=-Q(setup)))[1:]
