"""Descriptive paired bootstrap and economic screens, independent of rendering."""
import json, random, statistics as st
from collections import Counter
from itertools import product
from pathlib import Path
from .validate import checked
from .evaluator import ARMS,MODES
from .neural import trials,LABELS
from .core import diagnose

BASE=Path(__file__).parent


def neural(path):
    records=list(map(json.loads,path.read_text().splitlines()))
    scores={}
    for expected,r in zip(trials(),records,strict=True):
        assert all(r[k]==v for k,v in expected.items())
        assert r['timing']['cache_n']==0
    for g in (0,1):
        rows=[r for r in records if r['guided']==g]
        ans={(r['case'],r['form'],r['rotation']):r['answer'] for r in rows}
        correct=sum(r['answer']==LABELS[r['case']] for r in rows)
        invalid=sum(r['answer'] not in LABELS for r in rows)
        positions=Counter(r['opts'].index(r['answer']) for r in rows if r['answer'] in LABELS)
        stable=sum(len({ans[c,f,k] for k in range(3)})==1 and ans[c,f,0] in LABELS
                   for c,f in product(range(3),range(2)))
        changes=sum(ans[c,0,k]!=ans[c,1,k] for c,k in product(range(3),repeat=2))
        scores[g]=dict(correct=correct,invalid=invalid,wrong=len(rows)-correct-invalid,
            stable=stable,positions=[positions[i] for i in range(3)],wording_changes=changes,
            median_ms=st.median(r['ns'] for r in rows)/1e6,seconds=sum(r['ns'] for r in rows)/1e9,
            tokens=sum(r['timing']['prompt_n']+r['timing']['predicted_n'] for r in rows))
    return scores


def totals(rec):
    rows=rec['rows']
    def col(i):
        return sum(r[i] for r in rows)
    return dict(correct=col(4),errors=col(5),reuse=col(6),abstain=len(rows)-col(4)-col(5),
                missing=24-len(rows),reads=sum(r[2]!=None for r in rows),units=col(7),
                algorithm_ns=col(8),access_ns=col(9),update_ns=col(10),validation_ns=col(11),
                ns=col(12),overrun_ns=rec['overrun_ns'])


def contrast(grouped,rng):
    values=sum(grouped,[])
    means=sorted(sum(sum(rng.choices(xs,k=len(xs))) for xs in grouped)/len(values) for _ in range(2000))
    lo,hi=means[49],means[1949]
    return dict(delta=st.mean(values),low=lo,high=hi,n=len(values),
                status='supported' if lo>0 else 'rejected' if hi<=0 else 'inconclusive')


def report(records,net):
    rng=random.Random(14031)
    data={(r['seed'],r['arm'],r['mode']):totals(r) for r in records}
    seeds=range(14000,14030)
    assert len(data)==len(records)==30*9*11
    h={}
    for no,a,b,m,k in [(1,'A','B','10','reuse'),(2,'H','B','forced','correct'),
                       (3,'H','C','10','correct'),(6,'B','H','10','units')]:
        xs=[[data[s,a,m][k]-data[s,b,m][k]-(1+10/30 if no==6 else 0)
             for s in seeds if s%5==f] for f in ([3] if no==3 else range(5))]
        h[no]=contrast(xs,rng)
    checks=[diagnose(*x) for x in [(True,False,'no'),(True,True,'unknown'),(True,False,'yes'),(True,None,'expired')]]
    h[4]=dict(status='supported' if checks==['observer barrier','unconfirmed','false confirmation','stale'] else 'rejected',cases=checks)
    gain=net[1]['correct']-net[0]['correct']
    h[5]=dict(status='rejected' if gain<=0 else 'supported' if net[1]['stable']>=5 else 'inconclusive',gain=gain)
    summary={}
    for m in MODES:
        summary[m]={}
        for a in ARMS:
            rows=[data[s,a,m] for s in seeds]
            summary[m][a]={k:sum(r[k] for r in rows) for k in rows[0]}
            summary[m][a]['median_ns']=st.median(r['ns'] for r in rows)
    # Do not reward premature termination with a cheap Pareto point.
    points=[(r['units'],r['correct'],a,m) for m in MODES if m not in ('time','cost')
            for a,r in summary[m].items()]
    front=[p for p in points if not any(q[0]<=p[0] and q[1]>=p[1] and q[:2]!=p[:2] for q in points)]
    target={a:min((p for p in points if p[2]==a and p[1]>=360),default=None) for a in ARMS}
    cumulative=-10
    history=[]
    for s in seeds:
        cumulative+=data[s,'B','10']['units']-data[s,'H','10']['units']-1
        history.append(cumulative)
    return dict(H=h,neural=net,totals=summary,pareto=sorted(front),target=target,gain_path=history)


if __name__=='__main__':
    result=report(checked(BASE/'jobs.jsonl'),neural(BASE/'neural.jsonl'))
    print(json.dumps(result,indent=2))
