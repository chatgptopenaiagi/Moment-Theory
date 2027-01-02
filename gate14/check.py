"""Retrospective audit. No new model calls. Run as python -m gate14.check."""
import json
from pathlib import Path
import sys
from v14 import policy
from v14.tasks import task
from v14.evaluator import ARMS

ROOT=Path(__file__).resolve().parents[1]


def journal(history,t):
    # Reconstruct B from the sequence, resolving parents by fixed point.
    latest={}
    for drop,events in history:
        for k in drop:
            latest.pop(k,None)
        for k,*event in events:
            latest.pop(k,None)
            latest[k]=event
    live=set()
    for _ in latest:
        live.update(k for k,(_,_,expiry,parent) in latest.items()
                    if expiry>t and (parent is None or parent in live))
    return {i:v for k,(i,v,_,_) in latest.items() if k in live}


def direct(paths,m):
    unknown=False
    for path in paths:
        values={m.get(i) for i in path}
        if values=={1}:
            return 1
        unknown |= 0 not in values
    return None if unknown else 0


def check(arm,records):
    lines=set()
    def trace(frame,event,arg):
        if frame.f_globals is policy.__dict__:
            if event=='line':
                lines.add(frame.f_lineno)
            return trace
    stale=0
    for rec in records:
        agent=policy.Agent(arm)
        cleaned=policy.Agent({'A':'B','G':'H'}.get(arm,arm))
        hist=[]
        for t,(row,case) in enumerate(zip(rec['rows'],task(rec['seed']),strict=True)):
            bits,paths,events,drop=case
            _,pred,q,v=row[:4]
            assert (q is not None)==(t<10)
            probe=[] if q is None else [(f'probe{q}',q,v,t+1,None)]
            hist.append((drop,events))
            if arm=='B':
                prior=journal(hist,t)
                first=next((i for i in range(5) if i not in prior),0)
                assert q==((first if direct(paths,prior) is None else 0) if t<10 else None)
                hist.append(([],probe))
                assert direct(paths,journal(hist,t))==pred
            sys.settrace(trace)
            try:
                mem=agent.update(t,drop,events)
                if t<10:
                    assert (policy.choose(arm,paths,mem) or 0)==q
                    mem=agent.update(t,[],probe)
                assert policy.project(arm,paths,mem)==pred
            finally:
                sys.settrace(None)
            ref=cleaned.update(t,drop,events)
            if probe:
                ref=cleaned.update(t,[],probe)
            stale+=pred is not None and policy.project(cleaned.arm,paths,ref)!=pred
    return stale,len(lines)


def main():
    print('arm,correct,wrong,reads,algorithm_ms,update_ms,total_ms,units,carry,expiry_sensitive,lines')
    records=list(map(json.loads,(ROOT/'v14/jobs.jsonl').read_text().splitlines()))
    for a in ARMS:
        subset=sorted((x for x in records if x['mode']=='forced' and x['arm']==a),key=lambda x:x['seed'])
        assert [r['seed'] for r in subset]==list(range(14000,14030))
        rows=[x for r in subset for x in r['rows']]
        sums=lambda i:sum(x[i] for x in rows)
        ms=lambda i:round(sums(i)/1e6,4)
        assert len(rows)==720 and all(x[7]==1+2*(x[2]!=None)+5*x[5]+(x[1] is None) for x in rows)
        print(a,sums(4),sums(5),sum(x[2]!=None for x in rows),ms(8),ms(10),ms(12),
              sums(7),sums(6),*check(a,subset),sep=',')


if __name__=='__main__':
    main()
