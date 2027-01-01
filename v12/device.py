from pathlib import Path
import json
from .epistemic import observation,diagnose
from .check import check


def evidence():
    scope="MIDE-REAL-001/gpu4-2/Android-ARM64/Termux-1.3.0/Mali-G57/4-of-37"
    rows=[]
    for u,v,path in [("start","offloaded","gpu4-2.log"),("offloaded","decoded","gpu4-2.log"),
                     ("decoded","output","gpu4-2.json")]:
        rows.append(observation(u,v,"VERIFIED",scope,day="2027-01-01",experiment="gpu4-2",
                                source="V11 local trial",artifact="v11/real/raw/"+path))
    return dict(start=["start","ready"],goal=["output","ready"],scope=scope,
                revision="V12-trace-1",coverage_justified=False,observations=rows)


if __name__=="__main__":
    m=evidence()
    r=diagnose(m,20)
    if not check(m,r):
        raise ValueError
    for name,x in [("trace",m),("certificate",r)]:
        Path(f"v12/{name}.json").write_text(json.dumps(x,indent=2)+"\n")
