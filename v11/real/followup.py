"""Secondary GPU probe, separate from primary elapsed and decision rule."""
import json
from pathlib import Path
from bench import trial
from summarize import parse

if __name__ == "__main__":
    out = Path("nohost")
    out.mkdir(exist_ok=False)
    for i in (1,2):
        name = f"gpu4-{i}"
        trial(name, out, extra=["--no-host"])
        result = parse(name,out)
        print(json.dumps(result), flush=True)
        if not result["ok"] or result["elapsed_s"] >= 90:
            break
