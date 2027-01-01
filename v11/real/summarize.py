"""Read frozen evidence, never synthesize missing rates."""
from pathlib import Path
from statistics import median
import json
import re

ROOT = Path(__file__).parent

def parse(name, root=ROOT/"raw"):
    data = json.loads((root/(name+".json")).read_text())
    log = (root/(name+".log")).read_text()
    def match(pattern):
        found = re.search(pattern, log)
        return float(found[1]) if found else None
    def peak(k):
        return max((s[k] for _,s in data["samples_kib"] if k in s), default=None)
    def rate(label):
        return match(label+r" time =.*?([0-9.]+) tokens per second")
    offload = match(r"offloaded (\d+)/37")
    output = rate("common_perf_print: +eval")
    ok = bool(data["returncode"] == 0 and output and data["text"].strip())
    if name.startswith("gpu"):
        ok = bool(ok and offload == 4 and "Vulkan0 compute buffer" in log
                  and "Vulkan0 model buffer" in log and "Vulkan0 KV buffer" in log)
    else:
        ok = ok and not offload
    return dict(run=name, ok=ok, elapsed_s=data["elapsed"], first_stdout_s=data["first_stdout_s"],
                reported_load_ms=match(r"load time = +([0-9.]+) ms"),
                prompt_tps=rate("prompt eval"), generation_tps=output,
                peak_RSS_KiB=peak("VmRSS"),peak_swap_KiB=peak("VmSwap"),
                device_model_MiB=match(r"Vulkan0 model buffer size = +([0-9.]+)"),
                layers=offload, temperature="UNKNOWN", energy="UNKNOWN",
                actual_device_peak="UNKNOWN")

def summarize():
    stats = {"pilot":parse("cpu-1")}
    cmds = []
    for arm in ["cpu", "gpu4"]:
        runs = [parse(f"{arm}-{i}") for i in [2,3,4]]
        for row in runs:
            cmd = json.loads((ROOT/"raw"/(row["run"]+".json")).read_text())["cmd"]
            cmd[cmd.index("-ngl")+1] = "ARM"
            cmds.append(cmd)
        metrics = {}
        if all(r["ok"] for r in runs):
            for k in ("generation_tps","prompt_tps","reported_load_ms","elapsed_s",
                      "first_stdout_s","peak_RSS_KiB","peak_swap_KiB"):
                vals = [r[k] for r in runs]
                if None not in vals:
                    metrics[k] = [min(vals), median(vals), max(vals)]
        stats[arm] = dict(runs=runs, min_median_max=metrics)
    if any(x != cmds[0] for x in cmds):
        raise ValueError("unmatched commands")
    return stats

if __name__ == "__main__":
    print(json.dumps(summarize(),indent=2))
