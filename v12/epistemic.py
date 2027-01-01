"""Closed, finite evidence projections. Modes are part of a vertex."""
from hashlib import sha256
from pathlib import Path
from mide.engine import search, YES, NO

POSITIVE = "ACCESSIBLE_IN_VERIFIED_MODEL"
STATUSES = {"VERIFIED","REFUTED","UNKNOWN","ASSUMED"}


def observation(u, v, status, scope, *, source, day, experiment, artifact,
                initial="ready", final="ready", contradictions=()):
    if status not in STATUSES:
        raise ValueError(status)
    return dict(start=[u,initial],end=[v,final],status=status,conditions=scope,
                source=source,date=day,experiment=experiment,evidence=artifact,
                sha256=sha256(Path(artifact).read_bytes()).hexdigest(),
                contradictions=list(contradictions))


def project(model):
    facts, warnings = {}, []
    if not model["coverage_justified"]:
        warnings.append("COVERAGE_UNJUSTIFIED")
    for idx, row in enumerate(model["observations"]):
        key = tuple(row["start"]), tuple(row["end"])
        values = facts.setdefault(key,set())
        if row["status"] not in STATUSES:
            raise ValueError("invalid evidence status")
        if row["conditions"] != model["scope"]:
            warnings.append(f"OUT_OF_SCOPE:{idx}")
            continue
        try:
            valid = sha256(Path(row["evidence"]).read_bytes()).hexdigest()==row["sha256"]
        except OSError:
            valid = False
        if not valid:
            warnings.append(f"BAD_ARTIFACT:{idx}")
            continue
        values.add(row["status"])
        if row["contradictions"]:
            values.update(["VERIFIED","REFUTED"])
    lower, upper = [], []
    for i, ((u,v),values) in enumerate(facts.items()):
        if {"VERIFIED","REFUTED"} <= values:
            warnings.append(f"CONTRADICTION:{i}")
        elif "REFUTED" in values:
            continue
        elif "VERIFIED" in values:
            lower.append([list(u),list(v)])
        upper.append([list(u),list(v)])
    return lower, upper, warnings


def diagnose(model, budget):
    lower,upper,warnings = project(model)
    stats = dict(peak_queue=1,expanded=0)
    result = dict(verdict="UNKNOWN", warnings=warnings, certificate=None,
                  investigate=[], revision=model["revision"], scope=model["scope"],
                  budget=budget,work=stats)
    for name,graph in [("lower",lower),("upper",upper)]:
        edges = [(tuple(a),tuple(b),[]) for a,b in graph]
        m = dict(start=tuple(model["start"]),goal=tuple(model["goal"]),edges=edges,budget=budget)
        v,c = search(m,set(),stats)
        if not c:
            result["warnings"].append("RESOURCE_LIMIT_REACHED")
            break
        if name == "lower" and v == YES:
            result.update(verdict=POSITIVE,certificate=dict(graph=name,walk=c["walk"]))
            break
        if name == "upper":
            if v == NO:
                result.update(verdict=NO,certificate=dict(graph=name,closed=list(map(list,c["closed"]))))
            else:
                result["investigate"] = [graph[i] for i in c["walk"] if graph[i] not in lower]
    return result
