"""Pure Python verifier, using only the independent V10 certificate kernel."""
import json
from pathlib import Path
import sys
if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mide.check import walk_or_cut, require


def canonical(x):
    return json.dumps(x, sort_keys=True, allow_nan=False, separators=(",",":"))


def verify(model, record):
    try:
        require(canonical(model) == canonical(record["model"]))
        require(model["version"] == record["version"])
        v = record["verdict"]
        require(model["validation"] in ("SIMULATED", "OBSERVED", "CANDIDATE"))
        if model["validation"] == "CANDIDATE" or model["issue"]:
            require(v == "UNKNOWN")
        require(record["metadata"] == model["metadata"])
        walk_or_cut(model["T"], model["start"], model["goal"], set(model["C"]),
                    v, record["certificate"])
        return True
    except (ValueError, KeyError, TypeError, IndexError):
        return False


if __name__ == "__main__":
    trusted, reports = (json.loads(Path(p).read_text()) for p in sys.argv[1:])
    if not trusted or len(trusted) != len(reports) or any(
            not verify(m,r) for m,r in zip(trusted,reports)):
        sys.exit("REJECTED")
    print("Bound claims checked. UNKNOWN makes no reachability claim.")
