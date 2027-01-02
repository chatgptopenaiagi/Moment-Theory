"""Finite economic transition screen. Host keeps unrevealed bits and results."""
import json
from itertools import product
from random import Random
from time import perf_counter_ns as clock
from .diagnose import Diagnostic

ROUTES=((0,1,4),(2,3,4))
ARMS=('cash','mc','scenario','graph','dp','pareto','B','H','I','A','fixed')


def stream(seed):
    r=Random(seed)
    j=seed%10
    cash=[0,1000,10000,10000,10000,10000,10000,100000,10000,10000][j]
    saving=[1500,50,1500,850,1500,1500,1500,1500,1500,1500][j]
    for t in range(12):
        gates=(int(cash>=r.choice([500,12000,50000])),int((4 if j==8 else 120)>=r.choice([2,16,80,140])),
               int(j in (4,5,9) or r.random()<.3),int(r.random()<(.8 if j==6 else .5)),r.randrange(2))
        miss=r.randrange(5)
        # At zero interest the threshold lies strictly between the two flows.
        terms=(cash,saving,500,cash+12*saving+3000)
        yield gates,miss,terms
        cash+=saving


def classify(arm,x,terms,random):
    c,p,b,target=terms
    enabled=lambda w: bool(w[4] and (w[0] and w[1] or w[2] and w[3]))
    if arm=='cash':
        for _ in range(12):
            c+=p+b*enabled(x)
        return int(c>=target)
    if arm in ('scenario','mc'):
        choices=[(x[i],) if i in x else (0,1) for i in range(5)]
        samples=product(*choices) if arm=='scenario' else (
            tuple(random.choice(q) for q in choices) for _ in range(32))
        scores=[c+12*(p+b*enabled(w))>=target for w in samples]
        return int(sum(scores)*2>=len(scores))
    if arm=='graph':
        adj={'S':[i for i in (0,2) if x[i]],0:[1] if x[1] else [],
             2:[3] if x[3] else [],1:[4] if x[4] else [],3:[4] if x[4] else []}
        todo=['S']
        while todo:
            v=todo.pop()
            if v==4:
                return int(c+12*(p+b)>=target)
            todo.extend(adj[v])
        return int(c+12*p>=target)
    if arm=='dp':
        # Backward reachable gate values on the layered DAG.
        best={4:b*x[4]}
        for k in (1,3,0,2):
            best[k]=x[k]*best[4 if k%2 else k+1]
        return int(c+12*(p+max(best[0],best[2]))>=target)
    if arm=='pareto':
        # Maximize wealth and minimize route effort.
        pts=[(c+12*p,0)]+[(c+12*(p+b),j+1) for j,path in enumerate(ROUTES) if all(x[i] for i in path)]
        front=[a for a in pts if not any(w>=a[0] and e<=a[1] and (w,e)!=a for w,e in pts)]
        return int(any(w>=target for w,_ in front))
    if arm=='fixed':
        vals={enabled(w) for w in product(*[(x[i],) if i in x else (0,1) for i in range(5)])}
        return int(vals.pop()) if len(vals)==1 else None
    raise ValueError(arm)


def trial(seed,arm,forced):
    agent=Diagnostic(arm) if len(arm)==1 else None
    random=Random(seed+20000)
    result=[]
    prev=None
    for t,(bits,miss,terms) in enumerate(stream(seed)):
        offered=[('s'+str(i),i,v,t+1,None) for i,v in enumerate(bits) if i!=miss]
        reads=[]
        def probe(i):
            start=clock()
            assert not reads and 0<=i<5
            v=bits[i]
            reads.append((i,clock()-start))
            return v
        start=clock()
        if forced:
            offered.append(('s'+str(miss),miss,probe(miss),t+1,None))
        if agent:
            pred=agent.tick(t,offered,[],ROUTES,probe)
        else:
            public={i:v for _,i,v,_,_ in offered}
            if not forced:
                q=0 if arm=='fixed' else miss
                public[q]=probe(q)
            pred=classify(arm,public,terms,random)
        end=clock()
        oracle=int(max(min(bits[i] for i in path) for path in ROUTES))
        row=dict(t=t,terms=terms,bits=bits,miss=miss,q=reads[0][0] if reads else None,
                 pred=pred,truth=oracle,correct=int(pred==oracle),
                 carry=int(prev==(1,1) and oracle==0 and pred==1),
                 query_ns=reads[0][1] if reads else 0,wall_ns=end-start)
        row['validation_ns']=clock()-end
        result.append(row)
        prev=oracle,pred
    return dict(seed=seed,arm=arm,forced=forced,rows=result)


def schedule():
    r=Random(15630)
    for s in range(15600,15630):
        order=list(product(ARMS,(False,True)))
        r.shuffle(order)
        for a,f in order:
            yield s,a,f


if __name__=='__main__':
    for key in schedule():
        print(json.dumps(trial(*key),separators=(',',':')),flush=True)
