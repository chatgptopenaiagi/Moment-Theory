"""Run from repository root. Local stateless inference, one service, one slot."""
import http.client
import json
import random
import socket
import sys
from pathlib import Path
from time import perf_counter_ns as clock
from .tasks import CASES, prepare, case, ideal, possibilities


class Local(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)
        self.sock.settimeout(120)
        self.sock.connect(self.host)


def infer(address,prompt):
    request=dict(prompt="<|im_start|>user\n"+prompt+"<|im_end|>\n<|im_start|>assistant\n",
                 n_predict=1,temperature=0,seed=42,cache_prompt=False,grammar="root ::= [ABCDEF]")
    conn=Local(address)
    try:
        conn.request("POST","/completion",json.dumps(request),{"Content-Type":"application/json","Host":"localhost"})
        response=conn.getresponse()
        if response.status!=200:
            raise RuntimeError(response.status)
        reply=json.load(response)
    finally:
        conn.close()
    timings=reply["timings"]
    if timings["cache_n"] or reply["content"] not in list("ABCDEF") or timings["predicted_n"]!=1:
        raise ValueError("invalid reset or response")
    return reply["content"],timings


def execute(state,answer):
    changed=list(state)
    for j in {"B":[0],"C":[1],"D":[0,1]}.get(answer,[]):
        if changed[j]=="-":
            changed[j]="+"
    return "".join(changed)


def score(i,seen,answer,post):
    _,op,truth,_,_,_=case(i)
    label=ideal(op,truth)
    consistent={ideal(op,"".join(w)) for w in possibilities(seen)}
    justified=len(consistent)>1
    target="F" if justified else next(iter(consistent))
    reachable=ideal(op,post)=="A"
    correct=answer==label and answer==target
    useful={"B":{0},"C":{1},"D":{0,1}}
    return dict(target=target,oracle=label,correct=correct,
                solved=correct and label!="F" and (reachable or label=="E"),
                restored=reachable and answer in "ABCD",
                false_positive=answer=="A" and label not in "AF",
                false_negative=answer=="E" and label not in "EF",
                justified_unknown=answer=="F" and justified,
                unnecessary=len(useful.get(answer,set())-useful.get(label,set())) if label!="F" else None)


def run(address,path,seed):
    order=[(i,a) for i in range(len(CASES)) for a in "ABC"]
    random.Random(seed).shuffle(order)
    with path.open("x") as out:
        for i,arm in order:
            start=clock()
            prompt,j,seen,diag=prepare(i,arm)
            ready=clock()
            answer,timing=infer(address,prompt)
            done=clock()
            post=execute(case(i)[2],answer)
            acted=clock()
            metrics=score(i,seen,answer,post)
            end=clock()
            phases=[ready-start,done-ready,acted-done,end-acted]
            row=dict(task=i,arm=arm,seed=seed,probe=j,seen=seen,prompt=prompt,graph_report=diag,
                     answer=answer,timing=timing,post=post,metrics=metrics,phases_ns=phases,
                     total_ns=end-start,energy="UNKNOWN",money="UNKNOWN")
            print(json.dumps(row,sort_keys=True),file=out,flush=True)


if __name__=="__main__":
    run(sys.argv[1],Path(sys.argv[2]),int(sys.argv[3]))
