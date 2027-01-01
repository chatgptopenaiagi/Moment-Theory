"""Audit prerequisites for the predeclared speed comparison."""
import json
from pathlib import Path
from .summarize import ROOT, summarize

def review():
    summary = summarize()
    result = {}
    outputs = []
    for arm in ("cpu", "gpu4"):
        rows = summary[arm]["runs"]
        texts = []
        for row in rows:
            log = (ROOT/"raw"/(row["run"]+".log")).read_text()
            meta = json.loads((ROOT/"raw"/(row["run"]+".json")).read_text())
            if row["ok"] and ("11 tokens (" not in log or "31 runs " not in log):
                raise ValueError("unequal token counts")
            texts.append(meta["text"])
        outputs.extend(texts)
        result[arm] = dict(completed=sum(r["ok"] for r in rows),
                           distinct_outputs=len(set(texts)))
    complete = all(result[a]["completed"] == 3 for a in ("cpu","gpu4"))
    result["identical_outputs"] = len(set(outputs)) == 1
    if complete:
        cpu,gpu = (summary[a]["min_median_max"]["generation_tps"][1] for a in ("cpu","gpu4"))
        result["gpu_speed_advantage"] = gpu > cpu
        result["ratio_gpu_over_cpu"] = gpu/cpu
    return result

if __name__ == "__main__":
    print(json.dumps(review(),indent=2))
