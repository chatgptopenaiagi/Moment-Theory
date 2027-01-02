from statistics import mean,median
from random import Random
from .bench import schedule,trial,ARMS
from pathlib import Path
import json


def summarize(rows):
    cells={}
    for key,record in zip(schedule(),rows,strict=True):
        assert tuple(record[k] for k in ('seed','arm','forced'))==key
        expected=json.loads(json.dumps(trial(*key)['rows']))
        job=record['rows']
        for a,b in zip(job,expected,strict=True):
            assert all(a[k]==v for k,v in b.items() if not k.endswith('_ns'))
            w=a['bits']
            ok=w[4] and ((w[0] and w[1]) or (w[2] and w[3]))
            c,p,increase,target=a['terms']
            assert a['truth']==int(c+12*(p+increase*ok)>=target)
            assert not key[-1] or a['q']==a['miss']
            assert 0<=a['query_ns']<=a['wall_ns'] and a['validation_ns']>=0
        cells[key]=dict(correct=sum(a['correct'] for a in job),reads=sum(a['q']!=None for a in job),
            carry=sum(a['carry'] for a in job),abstain=sum(a['pred']==None for a in job),
            fp=sum(a['pred']==1 and not a['truth'] for a in job),
            fn=sum(a['pred']==0 and a['truth'] for a in job),
            accept=sum(a['pred']==a['truth']==1 for a in job),
            reject=sum(a['pred']==a['truth']==0 for a in job),
            **{k:sum(a[k] for a in job) for k in ('query_ns','validation_ns','wall_ns')})
    result={}
    seeds=range(15600,15630)
    for forced in (True,False):
        summary={}
        for arm in ARMS:
            items=[cells[s,arm,forced] for s in seeds]
            summary[arm]={k:sum(i[k] for i in items) for k in items[0]}
            summary[arm]['median_ns']=median(i['wall_ns'] for i in items)
        result['matched' if forced else 'optional']=summary
    rng=Random(15631)
    for label,a,b,m,k in [('H3','A','B',False,'carry'),('H4','H','B',True,'correct'),('H6','H','fixed',False,'correct')]:
        ds=[cells[s,a,m][k]-cells[s,b,m][k] for s in seeds]
        vals=sorted(mean(rng.choices(ds,k=len(ds))) for _ in range(2000))
        result[label]=[mean(ds),vals[49],vals[1949]]
    return result


if __name__=='__main__':
    print(json.dumps(summarize(list(map(json.loads,Path(__file__).with_name('jobs.jsonl').read_text().splitlines()))),indent=2))
