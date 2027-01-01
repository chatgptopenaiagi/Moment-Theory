"""Research fixtures. Full discrete truth is evaluator-only. No inferred physical times."""
from fractions import Fraction as Q
from dataclasses import dataclass
import json


@dataclass(frozen=True)
class Window:
    left: Q
    right: Q
    include_left: bool = True
    include_right: bool = True

    def __post_init__(self):
        if self.right < self.left:
            raise ValueError("reversed endpoints")

    def contains(self, t):
        return ((self.left < t or self.include_left and self.left == t)
                and (t < self.right or self.include_right and self.right == t))


def threshold(windows, start):
    """Finite union of bounded intervals, with exact endpoints. No inference before start."""
    candidates = []
    for w in windows:
        a = max(w.left, start)
        if a < w.right or w.contains(a):
            candidates.append(a)
    if not candidates:
        return {"infimum": "+infinity", "first": None}
    bound = min(candidates)
    return {"infimum": str(bound), "first": str(bound) if any(
        w.contains(bound) for w in windows) else None}


def episodes(access, proofs):
    """Totals over a full synthetic tick trace, final horizon right-censored.

    Each proof names the uninterrupted episode's initial tick and its receipt tick.
    The caller must independently check the evidence before submission.
    """
    if any(type(x) is not bool for x in access):
        raise ValueError("requires complete boolean trace")
    if any(not 0 <= receipt < len(access) or not 0 <= origin <= receipt
           for origin, receipt in proofs):
        raise ValueError("invalid observation order or horizon")
    rows = []
    for tick, active in enumerate(access):
        if active and (not tick or not access[tick-1]):
            rows.append(dict(start=tick, initial=tick==0, end_exclusive=None, confirmation=None))
        if not active and tick and access[tick-1]:
            rows[-1]["end_exclusive"] = tick
    index = {row["start"]:row for row in rows}
    rejected = []
    for origin, receipt in sorted(proofs,key=lambda p:p[1]):
        row = index.get(origin)
        if row is None or (row["end_exclusive"] is not None and receipt >= row["end_exclusive"]):
            rejected.append([origin,receipt])
        elif row["confirmation"] is None:
            row["confirmation"] = receipt
    for row in rows:
        seen = row["confirmation"]
        row["lag"] = None if seen is None or row["initial"] else seen-row["start"]
        row["status"] = ("confirmed" if seen is not None else
                         "missed" if row["end_exclusive"] is not None else "pending")
    return {"episodes":rows,"invalid_for_current_access":rejected}


def examples():
    return dict(open=threshold([Window(2,5,False)],0),
                isolated=threshold([Window(Q(1,3),Q(1,3))],0),
                empty=threshold([],0),
                recurrence=episodes([False,False,True,True,False,True,True,False,True],
                                    [(2,5),(5,6)]))


if __name__ == "__main__":
    print(json.dumps(examples(),indent=2))


def boundary(windows, start):
    """Relative frontier on [start, infinity) for a finite interval union."""
    candidates=sorted({start}|{x for w in windows for x in (w.left,w.right) if x>=start})
    result=[]
    for i,x in enumerate(candidates):
        probes=[x,(Q(x)+candidates[i+1])/2 if i+1<len(candidates) else x+1]
        if i:
            probes.append((Q(x)+candidates[i-1])/2)
        if len({any(w.contains(p) for w in windows) for p in probes})>1:
            result.append(x)
    return result
