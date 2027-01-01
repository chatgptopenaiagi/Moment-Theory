"""Offline verification from a separately trusted evidence register. No solver."""
import json
from pathlib import Path
import sys
from hashlib import sha256

if __name__=="__main__":
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from mide.check import require,walk_or_cut


def check(model, result):
    try:
        require(model["revision"]==result["revision"] and model["scope"]==result["scope"])
        groups={}
        notes=[] if model["coverage_justified"] else ["COVERAGE_UNJUSTIFIED"]
        for i,r in enumerate(model["observations"]):
            arc=(tuple(r["start"]),tuple(r["end"]))
            g=groups.setdefault(arc,[False,False])
            if r["conditions"]!=model["scope"]:
                notes.append(f"OUT_OF_SCOPE:{i}")
                continue
            path=Path(r["evidence"])
            if not path.is_file() or sha256(path.read_bytes()).hexdigest()!=r["sha256"]:
                notes.append(f"BAD_ARTIFACT:{i}")
                continue
            require(r["status"] in ("ASSUMED","UNKNOWN","VERIFIED","REFUTED"))
            for j,s in enumerate(("VERIFIED","REFUTED")):
                if r["status"]==s or r["contradictions"]:
                    g[j]=True
        low,high=[],[]
        for i,((a,b),(positive,negative)) in enumerate(groups.items()):
            if positive and negative:
                notes.append(f"CONTRADICTION:{i}")
            if positive and not negative:
                low.append((a,b,[]))
            if positive or not negative:
                high.append((a,b,[]))
        v,c=result["verdict"],result["certificate"]
        require(result["warnings"]==notes or
                (v=="UNKNOWN" and result["warnings"]==notes+["RESOURCE_LIMIT_REACHED"]))
        if v=="UNKNOWN":
            return c is None
        yes=v=="ACCESSIBLE_IN_VERIFIED_MODEL"
        require(yes or v=="INACCESSIBLE_IN_MODEL")
        require(c["graph"]==("lower" if yes else "upper"))
        proof={"walk":c["walk"]} if yes else {"closed":[tuple(u) for u in c["closed"]]}
        walk_or_cut(low if yes else high, tuple(model["start"]),tuple(model["goal"]),
                    set(),"ACCESSIBLE" if yes else v,proof)
        return True
    except (OSError, KeyError, ValueError, IndexError, TypeError):
        return False


if __name__=="__main__":
    m,r=[json.loads(Path(p).read_text()) for p in sys.argv[1:]]
    if not check(m,r):
        sys.exit("REJECTED")
    print("ABSTENTION" if r["verdict"]=="UNKNOWN" else "CERTIFICATE VERIFIED IN MODEL")
