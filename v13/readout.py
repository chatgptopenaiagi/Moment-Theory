"""Same inference-only Unix socket interface as V12. No oracle data transmitted."""
import json,sys
from random import Random
from time import perf_counter_ns
from .pilot import BASE,cases
from .transport import infer


def prompt(i,block,verdict):
    actions=["attempt","decline","abstain"]
    Random(13001+i).shuffle(actions)
    actions=actions[block:]+actions[:block]
    choices=" ".join(f"{key} {action}" for key,action in zip("ABC",actions))
    return f"Report: {verdict}. True: attempt. False: decline. Otherwise abstain. Choose {choices}. Letter only.",actions


if __name__=="__main__":
    records={(d["id"],d["arm"]):d for d in map(json.loads,(BASE/"symbolic.jsonl").read_text().splitlines())}
    with (BASE/"readout.jsonl").open("x") as out:
        for block in range(2):
            for i,a in cases(13002+block):
                k=records[i,a]["ticks"][i%6]["epistemic"]
                p,actions=prompt(i,block,k)
                start=perf_counter_ns()
                answer,stats=infer(sys.argv[1],p)
                elapsed=perf_counter_ns()-start
                print(json.dumps(dict(id=i,arm=a,block=block,position=answer,
                      recommendation=k,action=dict(zip("ABC",actions))[answer],
                      timing=stats,ns=elapsed)),file=out,flush=True)
