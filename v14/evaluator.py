"""Host owns state, time and accounting. No scores returned to strategies."""
import json,random,sys
from time import perf_counter_ns as clock
from pathlib import Path
from .tasks import task
from .policy import Agent,choose,project
from .truth import reference,score,cost

ARMS='ABCDEFGHI'
MODES=['0','1','3','5','10','19','adaptive','24','forced','cost','time']
FIELDS='truth pred query value correct error reuse units algorithm access update validation total'.split()


def schedule():
    trials=[(s,a,m) for s in range(14000,14030) for a in ARMS for m in MODES]
    random.Random(14030).shuffle(trials)
    return trials


def evaluate(seed,arm,mode):
    cases=list(task(seed))
    cap=int(mode) if mode.isdigit() else 10 if mode=='forced' else 24
    rows=[]
    reads=units=elapsed=0
    previous=None
    agent=Agent(arm)
    for t,(bits,paths,events,retract) in enumerate(cases):
        if mode=='cost' and units+8>60:
            break
        start=clock()
        mem=agent.update(t,retract,events)
        a=clock()
        q=choose(arm,paths,mem,mode=='adaptive') if reads<cap else None
        if mode=='forced' and t<10 and q is None:
            q=0
        b=clock()
        reading=bits[q] if q is not None else None
        c=clock()
        if q is not None:
            reads+=1
            mem=agent.update(t,[],[(f'probe{q}',q,reading,t+1,None)])
        d=clock()
        pred=project(arm,paths,mem)
        e=clock()
        truth=reference(bits,paths)
        metrics=score(truth,pred,previous)
        price=cost(pred,truth,q)
        end=clock()
        elapsed+=end-start
        if mode=='time' and elapsed>5000000:
            return dict(seed=seed,arm=arm,mode=mode,rows=rows,overrun_ns=end-start,discarded_query=q)
        rows.append([truth,pred,q,reading,*metrics,price,b-a+e-d,c-b,a-start+d-c,end-e,end-start])
        previous=(truth,pred)
        units+=price
    return dict(seed=seed,arm=arm,mode=mode,rows=rows,overrun_ns=0,discarded_query=None)


def main(path):
    plan=schedule()
    old=list(map(json.loads,path.read_text().splitlines())) if path.exists() else []
    if len(old)>len(plan):
        raise ValueError('extra trials')
    from .validate import verify
    for key,row in zip(plan,old):
        verify(key,row)
    with path.open('a') as out:
        for key in plan[len(old):]:
            row=evaluate(*key)
            verify(key,row)
            print(json.dumps(row,separators=(',',':')),file=out,flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]))
