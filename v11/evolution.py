"""Versioned finite relation projections. V10 generator and checker remain separate."""
import json
from pathlib import Path
from mide.engine import search
from .verify import verify

BASE = Path(__file__).parent
LEVELS = ("EXPLORATION", "TRANSFORMATION", "MODEL_EXPANSION")


def snapshot(version, edges, *, goal="goal", blocked=(), budget=100, validation="SIMULATED",
             metadata=(), assumption="all listed rules are enabled unless blocked", evidence="fixture",
             issue="", level="EXPLORATION", cost=None, resources=()):
    if level not in LEVELS or (validation == "OBSERVED" and
                              not (BASE/"real"/"raw"/evidence).is_file()):
        raise ValueError("invalid level or absent evidence")
    states = sorted({"start",goal} | {s for u,v,_ in edges for s in (u,v)})
    return dict(version=version, X=states, A=[f"{u}->{v}" for u,v,_ in edges],
                T=edges, R=list(resources), C=list(blocked), O="sees listed graph",
                start="start", goal=goal, validation=validation, metadata=list(metadata),
                assumption=assumption, evidence=evidence, issue=issue, level=level,
                extension_cost=cost, budget=budget)


def diagnose(model):
    stats = dict(expanded=0, peak_queue=1)
    if model["issue"] or model["validation"] == "CANDIDATE":
        verdict, cert = "UNKNOWN", None
    else:
        verdict, cert = search({**model, "edges":model["T"]}, set(model["C"]), stats)
    record = dict(model=model, version=model["version"], verdict=verdict,
                  certificate=cert, metadata=model["metadata"], work=stats)
    if not verify(model, record):
        raise ValueError("invalid evidence")
    return record


def changes(old,new):
    delta = {}
    for k in ("X","A","T","C","R"):
        delta[k] = dict(added=[x for x in new[k] if x not in old[k]],
                        removed=[x for x in old[k] if x not in new[k]])
    for k in ("O","assumption","budget","validation"):
        if old[k] != new[k]:
            delta[k] = [old[k],new[k]]
    return delta


def fixtures():
    route = [["start","middle",[]],["middle","goal",["key"]]]
    return [
        snapshot("S0",route,budget=1, metadata=["RESOURCE_LIMIT_REACHED"]),
        snapshot("S1",route),
        snapshot("S2",route,blocked=["key"],level="MODEL_EXPANSION",
                 assumption="corrected: key absent", evidence="synthetic inventory correction"),
        snapshot("S3",route,level="TRANSFORMATION",cost={"credits":3},resources=["key"]),
        snapshot("S4",route[:1],level="MODEL_EXPANSION",assumption="withdraw invalid edge"),
        snapshot("S5",route[:1]+[["start","goal",[]]],validation="CANDIDATE",
                 metadata=["MODEL_EXPANSION_CANDIDATE","EXPERIMENT_REQUIRED"],level="MODEL_EXPANSION"),
        snapshot("S6",[],issue="contradiction",metadata=["MODEL_INCONSISTENT"]),
        snapshot("S7",[],issue="missing observation",metadata=["MODEL_INCOMPLETE","INFORMATION_REQUIRED"])]


def save(name, models):
    if len(set(m["version"] for m in models)) != len(models):
        raise ValueError("duplicate revision")
    records = [diagnose(m) for m in models]
    history = []
    for i, m in enumerate(models):
        history.append(dict(parent=models[i-1]["version"] if i else None,
                            version=m["version"], delta=changes(models[i-1],m) if i else {},
                            evidence=m["evidence"], cost=m["extension_cost"], level=m["level"],
                            verdict=records[i]["verdict"], previous=records[i-1]["verdict"] if i else None))
    for key, value in (("models",models),("records",records),("history",history)):
        (BASE/f"{name}-{key}.json").write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")


def device():
    cpu = [["start","weights",[]]]
    path = cpu + [["weights","package",[]],["package","registered",["android_path"]]]
    def real(v, edges, evidence, rule, level="EXPLORATION", **kw):
        return snapshot(v, edges, goal="gpu_tokens", evidence=evidence, assumption=rule,
                        validation="OBSERVED",level=level, **kw)
    revisions = [
        real("V0",cpu,"inventory.txt","installed backends only",
             metadata=["MODEL_INCOMPLETE","INFORMATION_REQUIRED"]),
        snapshot("V1",path,goal="gpu_tokens",validation="CANDIDATE",
                 evidence="dependencies.txt",level="MODEL_EXPANSION",
                 assumption="package alone might register GPU",metadata=[
                     "MODEL_EXPANSION_CANDIDATE","EXPERIMENT_REQUIRED"]),
        real("V2",path,"discovery.txt","Arch /tmp rejected by loader","MODEL_EXPANSION",
             blocked=["android_path"],resources=["plugin"],cost={"download_bytes":2191828}),
        real("V3",path,"recovery.txt","Termux temporary path permits registration",
             "TRANSFORMATION",resources=["plugin","Android-readable path"],
             metadata=["EXPERIMENT_REQUIRED","MODEL_INCOMPLETE"])]
    from .real.summarize import parse
    trial = parse("gpu4-2")
    if trial["ok"]:
        revisions.append(real("V4",path+[["registered","gpu_tokens",[]]],"gpu4-2.log",
                              "four offloaded layers with completed generation","MODEL_EXPANSION",
                              resources=revisions[-1]["R"],cost={"trial_seconds":trial["elapsed_s"]}))
    else:
        revisions.append(snapshot("V4",path,goal="gpu_tokens",validation="CANDIDATE",
                         issue="inference unconfirmed",evidence="gpu4-2.log",
                         metadata=["EXPERIMENT_REQUIRED"]))
    return revisions


if __name__ == "__main__":
    save("synthetic", fixtures())
    save("device", device())
