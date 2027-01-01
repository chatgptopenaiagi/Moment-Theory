"""One closed availability interval per gate. Exact seconds."""
from fractions import Fraction as Q


def synchronize(w):
    # L is the allowed start horizon. Execution occupies [t,t+d].
    d, lag = Q(w["duration"]), Q(w["latency"])
    if min(d, lag) < 0:
        raise ValueError("negative duration")
    raw = {k: tuple(map(Q, w[k])) for k in "LPCRA" if k != "R" or w[k] != []}
    if any(a > b for a, b in raw.values()):
        raise ValueError("reversed endpoints")
    if w["R"] == []:
        return dict(interval=[], isolated=False, obstacle="RESOURCE_DEFICIT",
                    empty_gates=["R"], reserve=None,
                    index="0" if Q(w["L"][0]) < Q(w["L"][1]) else None)
    ref, end = raw["L"]
    gates = {"L": (ref, end), "decision": (ref + lag, end)}
    for k in "PCRA":
        a, b = raw[k]
        gates[k] = (a, b-d)
    first = max(a for a, _ in gates.values())
    last = min(b for _, b in gates.values())
    empty = [k for k, (a, b) in gates.items() if a > b]
    cause = None
    if first > last:
        cause = "TEMPORAL_CONSTRAINT" if empty else "SYNCHRONIZATION_FAILURE"
    return dict(interval=[str(first), str(last)] if first <= last else [],
                isolated=first == last, obstacle=cause, empty_gates=empty,
                reserve=str(last-first),
                index=str(max(Q(0), last-first)/(end-ref)) if end > ref else None)
