"""Retrospective classification of *evidence*, not additional verdicts."""
from .verify import verify
from .evolution import BASE
import json


def assessment(old, previous, new, current):
    if not (verify(old,previous) and verify(new,current)):
        raise ValueError("unbound record")
    before, after = previous["verdict"], current["verdict"]
    same_rules = all(old[k] == new[k] for k in ("start","goal","X","T","C","R","O"))
    if after == "UNKNOWN":
        if "MODEL_EXPANSION_CANDIDATE" in current["metadata"]:
            return "UNVALIDATED_MECHANISM"
        return "INSUFFICIENT_EVIDENCE"
    if before == "UNKNOWN" and after == "ACCESSIBLE" and same_rules:
        return "EXISTING_ROUTE_DISCOVERED"
    if before == "ACCESSIBLE" and after == "INACCESSIBLE_IN_MODEL":
        return "PRIOR_ACCESS_RETRACTED"
    if after == "ACCESSIBLE" and before == "INACCESSIBLE_IN_MODEL":
        if new["level"] == "TRANSFORMATION" and old["T"] == new["T"]:
            return "CONFIGURATION_REPAIR"
        if any(edge not in old["T"] for edge in new["T"]):
            return "PREVIOUSLY_UNREPRESENTED_ROUTE"
    return "CLOSED_IN_MODEL" if after == "INACCESSIBLE_IN_MODEL" else "WITNESS_IN_MODEL"


def classify(name):
    def load(k):
        return json.loads((BASE/f"{name}-{k}.json").read_text())
    models, records = load("models"), load("records")
    if len(models) != len(records):
        raise ValueError("missing snapshot")
    return {models[i]["version"]:assessment(models[i-1], records[i-1], models[i], records[i])
            for i in range(1,len(models))}


if __name__ == "__main__":
    print(json.dumps({name:classify(name) for name in ("synthetic","device")},indent=2))
