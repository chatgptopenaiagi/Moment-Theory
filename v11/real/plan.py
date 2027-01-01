"""Ordinal planning assumptions only. No physical resource estimates."""
import json
from time import perf_counter_ns
from pathlib import Path
base = Path(__file__).parent / "raw"

def plan():
    # local work, duration class, storage class, configuration risk
    return [
        ("inspect existing devices", "EXPLORATION", [0,0,0,0], []),
        ("represent dynamic plugin", "MODEL_EXPANSION", [1,1,0,0], ["package record"]),
        ("temporary matching plugin", "TRANSFORMATION", [1,1,1,1], ["version", "loader", "compute"]),
        ("source build", "TRANSFORMATION", [3,3,3,2], ["headers", "compiler", "shaders", "loader"]),
        ("test offload", "EXPLORATION", [1,2,2,1], ["registered GPU", "weights"]),
        ("repeat paired runs", "EXPLORATION", [2,3,2,1], ["successful offload"])]

if __name__ == "__main__":
    t = perf_counter_ns()
    log = (base/"inventory.txt").read_text()
    vk = (base/"vulkan.txt").read_text()
    pkg = (base/"dependencies.txt").read_text()
    facts = {"missing_registered_gpu": "(none)" in log,
             "compute": "QUEUE_COMPUTE_BIT" in vk, "loader": "Mali-G57" in vk,
             "version": pkg.count("Version: 1.3.0") >= 2}
    split = perf_counter_ns()
    choices = plan()[2:4]
    efficient = [a[0] for a in choices if not any(
        b[2] != a[2] and all(x <= y for x,y in zip(b[2],a[2])) for b in choices)]
    print(json.dumps(dict(facts=facts, interventions=plan(), pareto=efficient,
                          recommendation=efficient if all(facts.values()) else [],
                          diagnostic_ns=split-t, optimization_ns=perf_counter_ns()-split), indent=2))
