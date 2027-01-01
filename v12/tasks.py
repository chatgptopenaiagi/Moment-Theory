"""Synthetic experiments. Model sees gate names, not evaluator states."""
from itertools import product
from .selection import pick
from .epistemic import observation, diagnose, POSITIVE

# + passes, - repairable, ! fixed failure, ? no probe available.
# Every row defines a separate synthetic environment.
CASES = """library permission AND -+ 12
library permission AND +- 21
wheel interpreter AND -- 12
memory swap OR -+ 21
memory cache AND ++ 12
memory accelerator OR -- 12
version ABI AND !+ 12
version library AND +- 12
runtime version AND +! 21
compiler linker AND -- 21
tool fallback OR !- 12
binary runtime AND +? 21
manual plugin AND ?+ 12
metadata version OR ?- 21
slot latency AND -+ 21
window overlap AND !+ 12
clock deadline OR -! 21
mount input AND -- 12
dependency build AND ++ 21
driver runtime AND +- 21
assumedGPU CPU OR !+ 21
assumedAPI ABI AND -+ 12
assumedKey lock AND +! 21
driver hardware OR !! 12
permission policy AND !- 21
locked missing AND -! 12
unmodeled bridge OR ?! 12
extension tool AND ?+ 21
plugin alternative OR +? 21
source package OR -+ 12""".splitlines()


def ideal(kind, state):
    # Independent reference policy, never sent to the agent.
    if kind == "AND":
        if "!" in state:
            return "E"
        if "?" in state:
            return "F"
        return {"++":"A","-+":"B","+-":"C","--":"D"}[state]
    if "+" in state:
        return "A"
    if "?" in state:
        return "F"
    if "-" not in state:
        return "E"
    return "BC"[state.index("-")]


def case(i):
    a,b,op,truth,cost = CASES[i].split()
    # One gate has a visible measurement, the other is hidden. Every fifth
    # case has two unobserved gates. '?' is never revealed.
    shown = [None,None]
    visible = (i//2)%2
    if i%5 != 2 and truth[visible] != "?":
        shown[visible] = truth[visible]
    probes = [j for j in range(2) if truth[j]!="?"]
    return (a,b),op,truth,tuple(map(int,cost)),shown,probes


def possibilities(seen):
    return list(product(*[("+","-","!") if x is None else (x,) for x in seen]))


def probe(method,seen,probes,cost,rng=None):
    if not probes:
        return None
    if method == "random":
        return rng.choice(probes)
    if method == "cheapest":
        return min(probes,key=lambda j:cost[j])
    if method == "A":
        return probes[0]  # ordinary left-to-right first check
    if method == "B":
        return min(probes,key=lambda j:(seen[j] is not None,j))
    return pick(possibilities(seen),cost,probes)


def graph(i,op,seen):
    scope = f"synthetic-{i}"
    edges = [("s","m"),("m","g")] if op=="AND" else [("s","g"),("s","g")]
    rows = []
    for j,(a,b) in enumerate(edges):
        status = {"+":"VERIFIED","-":"REFUTED","!":"REFUTED",None:"UNKNOWN"}[seen[j]]
        def add(u,v,kind):
            rows.append(observation(u,v,kind,scope,source="fixture harness",day="2027-01-01",
                                    experiment=scope,artifact="v12/tasks.py"))
        if op=="OR":
            add(a,str(j),status)
            add(str(j),b,"VERIFIED")
        else:
            add(a,b,status)
    return dict(start=["s","ready"],goal=["g","ready"],revision=scope,
                scope=scope,coverage_justified=False,observations=rows)


def prepare(i,arm):
    names,op,truth,cost,seen,probes = case(i)
    j = probe(arm,seen,probes,cost)
    if j is not None:
        seen[j]=truth[j]
    diagnostics = None
    extra = ""
    if arm=="B":
        extra="Checklist: AND requires both, OR needs one. Check permanent failures, then unknowns. Fix only failed gates."
    if arm=="C":
        diagnostics=diagnose(graph(i,op,seen),20)
        status = {POSITIVE:"reachable","INACCESSIBLE_IN_MODEL":"blocked","UNKNOWN":"uncertain"}
        extra="MIDE current graph: "+status[diagnostics["verdict"]]+". Repair only proven failures."
    description = {"+":"OK","-":"fixable","!":"permanent failure",None:"unknown"}
    prompt=(f"Job needs {names[0]} {op} {names[1]}. First: {description[seen[0]]}. "
            f"Second: {description[seen[1]]}. {extra} Choose minimal response. "
            "A ready, B fix first, C fix second, D fix both, E impossible, F insufficient evidence. "
            "Prefer first on ties. Do not guess unknowns. Letter only.")
    return prompt, j, seen, diagnostics
