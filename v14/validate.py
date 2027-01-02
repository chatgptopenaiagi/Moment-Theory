"""Check policy transcript, independent classifications, budget and timing balance."""
import json,sys
from pathlib import Path
from .tasks import task
from .evaluator import schedule,evaluate


def verify(key,trial):
    seed,arm,mode=key
    assert tuple(trial[k] for k in ('seed','arm','mode'))==key
    rows=trial['rows']
    cases=list(task(seed))
    assert len(rows)<=24
    reads=units=elapsed=0
    prev=None
    for row,(bits,paths,_,_) in zip(rows,cases):
        y,p,q,v,ok,err,reuse,charge,*times=row
        assert y==max(min(bits[i] for i in path) for path in paths)
        assert p in (None,0,1)
        assert q is None or type(q)==int and 0<=q<5
        assert v==(None if q is None else bits[q])
        assert ok==int(p==y) and err==int(p==1-y)
        assert reuse==int(err and prev==(p,p))
        prev=y,p
        assert charge==1+2*(q is not None)+err*5+(p is None)
        assert len(times)==5 and min(times)>=0 and sum(times[:-1])==times[-1]
        reads+=q is not None
        units+=charge
        elapsed+=times[-1]
    if mode=='cost':
        assert units<=60 and (len(rows)==24 or units>52)
    elif mode=='time':
        assert elapsed<=5000000 and (len(rows)==24 or elapsed+trial['overrun_ns']>5000000)
    else:
        assert len(rows)==24
    if mode.isdigit():
        assert reads<=int(mode)
    if mode=='forced':
        assert reads==10 and all((row[2] is not None)==(t<10) for t,row in enumerate(rows))


def checked(path):
    if not __debug__:
        raise RuntimeError('assertions required')
    records=list(map(json.loads,path.read_text().splitlines()))
    for key,trial in zip(schedule(),records,strict=True):
        verify(key,trial)
        seed,arm,mode=key
        replay=evaluate(seed,arm,'24' if mode=='time' else mode)['rows']
        assert [r[:8] for r in trial['rows']]==[r[:8] for r in replay[:len(trial['rows'])]]
    return records


if __name__=='__main__':
    print(len(checked(Path(sys.argv[1]))),'jobs verified')
