"""Evaluator. Only emitted events, offered indices and paid readings reach the agent."""
from random import Random
from time import perf_counter_ns as clock
from pathlib import Path
import json
from .policies import Agent,POS,NEG
from itertools import product

# Bits p,q,r carry values 4,2,1. Each signed reading has a half-open lifetime.
# Observations encoded as (tick, index, bit, lifetime), retract as (tick,index).
JOBS=[
 ("permission","226622",[(0,1,1,6),(0,2,0,6),(0,0,0,2),(2,0,1,2)],[],["","","","","0","0"]),
 ("package","446664",[(0,0,1,6),(0,2,0,6),(0,1,0,2),(3,1,1,2)],[],["","","1","","","1"]),
 ("library","662266",[(0,1,1,6),(0,2,0,6),(0,0,1,2),(4,0,1,2)],[],["","","","0","",""]),
 ("backend","001110",[(0,0,0,6),(0,2,0,2),(3,2,1,2)],[],["","","12","","","2"]),
 ("resources","262626",[(0,1,1,6),(0,2,0,6),(0,0,0,1)],[],["","0","0","0","0","0"]),
 ("expiry","666622",[(0,0,1,2),(0,1,1,6),(0,2,0,6)],[],["","","","0","","0"]),
 ("refuted_assumption","662222",[(0,1,1,6),(0,2,0,6),(0,0,1,6),(3,0,0,3)],[(2,0)],["","","0","","",""]),
 ("alternative","467331",[(0,0,1,3),(0,1,0,1),(0,2,0,2),(1,1,1,4),(2,2,1,4)],[(3,0)],["","","","","",""]),
 ("temporary","006000",[(0,2,0,6),(0,0,0,2),(2,0,1,1),(3,0,0,3)],[],["","","1","","",""]),
 ("budget","000000",[(0,0,0,6)],[],["1","","1","","1",""])]
BASE=Path(__file__).parent


def oracle(code):
    return int(code) in {1,3,5,6,7}


def unresolved(mem):
    possible={oracle(p*4+q*2+r) for p,q,r in product((0,1),repeat=3)
              if all((p,q,r)[i]==v for i,v in mem.items())}
    return len(possible)>1


def run(index,arm):
    name,codes,signals,rev,offers=JOBS[index]
    t0=clock()
    agent=Agent(arm)
    setup=clock()-t0
    ticks=[]
    valid={}
    had=False
    for t,code in enumerate(codes):
        truth=oracle(code)
        bits=list(map(int,f"{int(code):03b}"))
        events={i:(v,t+life) for at,i,v,life in signals if at==t}
        removed=[i for at,i in rev if at==t]
        for i in removed:
            valid.pop(i,None)
        valid.update(events)
        available=list(map(int,offers[t]))
        live={i:v for i,(v,end) in valid.items() if t<end}
        begin=clock()
        agent.revise(t,events,removed)
        updated=clock()
        query=agent.choose(available)
        if query is not None and query not in available:
            raise ValueError("unavailable read")
        reading=None if query is None else (query,bits[query])
        k,model=agent.answer(reading)
        decided=clock()
        attempt=k==POS
        success=attempt and truth
        acted=clock()
        extra=reading is not None and not unresolved(live)
        if reading is not None:
            live[query]=reading[1]
        if truth and (not t or not oracle(codes[t-1])):
            had=False
        had=had or success
        abstain=k not in (POS,NEG)
        metrics=dict(correct=success or (k==NEG and not truth),fp=attempt and not truth,
                     fn=k==NEG and truth,reuse=attempt and not truth and had,
                     unnecessary_read=extra,justified=abstain and unresolved(live),
                     abstain=abstain,attempt=attempt,read=reading is not None)
        end=clock()
        ticks.append(dict(t=t,truth=truth,epistemic=k,model=model,query=query,events=events,
                          withdrawn=removed,reading=reading,metrics=metrics,
                          phases_ns=[updated-begin,decided-updated,acted-decided,end-acted]))
    return dict(job=name,id=index,arm=arm,ticks=ticks,setup_ns=setup,
                wall_ns=clock()-t0,energy="UNKNOWN",tokens=0)


def cases(seed=13001):
    pairs=list(product(range(len(JOBS)),"ABCDEFGH"))
    Random(seed).shuffle(pairs)
    return pairs


if __name__=="__main__":
    with (BASE/"symbolic.jsonl").open("x") as f:
        for i,a in cases():
            print(json.dumps(run(i,a)),file=f)
