"""Generate paired model and report files from deterministic fixtures."""
import json
from copy import deepcopy
from pathlib import Path
from .lab import suite
from .engine import analyze
from .check import verify

ROOT = Path(__file__).parent


def dump(obj):
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False)+"\n"


def produce(m):
    r = analyze(m)
    if not verify(m, r):
        raise ValueError(m["id"])
    r["verification"] = "VERIFIED_IN_MODEL" if r["complete"] else "PARTIAL_OR_INCONCLUSIVE"
    if m["id"].startswith("12-"):
        forged = deepcopy(r)
        forged["certificate"]["walk"][-1] = 0
        r["forged_walk_rejected"] = not verify(m, forged)
    return r


def generate():
    lines = ["# MIDE · Experimente simulate", "",
             "Cost în credite. ∅ la indice înseamnă nedefinit. Rezervă în secunde.",
             "Un raport parțial prezintă frontiera soluțiilor cunoscute.", "",
             "| Caz | Verdict | Cost [limite] | Rezervă | S | Decalaj |",
             "|---|---|---|---|---|---|"]
    details = []
    for m in suite():
        r = produce(m)
        name = m["id"]
        for folder, obj in [("models", m), ("reports", r)]:
            (ROOT/folder/(name+".json")).write_text(dump(obj))
        t, c = r["timing"] or {}, r["cost"]
        def show(x):
            return "∅" if x is None else str(x)
        cost = show(c["minimum"]) if c["minimum"] is not None else (
            f'[{c["lower"]}, {show(c["upper"])}]')
        lines.append(f'| [{name}](reports/{name}.json) | {r["verdict"]} | {cost} | '
                     f'{show(t.get("reserve"))} | {show(t.get("index"))} | {show(r["observer_gap"])} |')
        best = next((a for a in r["candidates"] if a["actions"] in c["best_known"]), None)
        path = [m["start"]]+[m["edges"][i][1] for i in best["certificate"]["walk"]] if best else []
        details.extend(["", f"## {name}", "",
                        f'[Model {m["version"]}](models/{name}.json) · {r["verification"]}',
                        "", f'Obstacole detectate {r["obstacles"]}. Blocaje minimale {r["minimal_blockers"]}.',
                        "", f'Intervenții optime cunoscute {c["best_known"]}. Pareto {r["pareto"]}.',
                        "", " → ".join(path) or "Fără traseu certificat.",
                        "", f'Buget consumat {r["resources"]["expanded"]}/{m["budget"]} expandări.'])
    (ROOT/"RESULTS.md").write_text("\n".join(lines+details)+"\n")


if __name__ == "__main__":
    generate()
