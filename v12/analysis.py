"""Score only complete randomized blocks. Unit for resampling: job."""
import json
from pathlib import Path
from statistics import mean,median
from random import Random
from .bench import score,execute
from .tasks import CASES, case, prepare, probe, possibilities, ideal
from .check import check
from .tasks import graph


def dist(vals):
    return [min(vals),median(vals),mean(vals),max(vals)] if vals else None


def interval(x):
    if not x:
        return None
    rng=Random(121)
    boot=sorted(sum(rng.choices(x,k=len(x)))/len(x) for _ in range(5000))
    return [mean(x),boot[124],boot[4874]]


def analyze(path):
    data=[json.loads(l) for l in Path(path).read_text().splitlines()]
    order=[(i,a) for i in range(30) for a in "ABC"]
    Random(data[0]["seed"]).shuffle(order)
    if order!=[(d["task"],d["arm"]) for d in data]:
        raise ValueError("order or coverage")
    results={}
    for d in data:
        i,a=d["task"],d["arm"]
        p,j,s,g=prepare(i,a)
        st=execute(case(i)[2],d["answer"])
        if not (p==d["prompt"] and j==d["probe"] and s==d["seen"] and g==d["graph_report"]
                and st==d["post"] and d["metrics"]==score(i,s,d["answer"],st)
                and d["timing"]["cache_n"]==0 and d["timing"]["predicted_n"]==1
                and sum(d["phases_ns"])==d["total_ns"] and d["answer"] in list("ABCDEF")):
            raise ValueError((i,a))
        if a=="C" and not check(graph(i,case(i)[1],s),g):
            raise ValueError("certificate")
    arms={a:sorted([d for d in data if d["arm"]==a],key=lambda d:d["task"]) for a in "ABC"}
    for a,rows in arms.items():
        fields=["correct","solved","restored","false_positive","false_negative",
                "justified_unknown","unnecessary"]
        results[a]={k:sum(d["metrics"][k] or 0 for d in rows) for k in fields}
        results[a].update(tokens=sum(d["timing"]["prompt_n"]+1 for d in rows),
            distribution_s=dist([d["total_ns"]/1e9 for d in rows]),
            phase_totals_s=[sum(d["phases_ns"][i] for d in rows)/1e9 for i in range(4)],
            unknown=sum(d["answer"]=="F" for d in rows),
            determinate=sum(d["metrics"]["oracle"]!="F" for d in rows))
    for a,b in ("AC","BC","AB"):
        pairs=list(zip(arms[a],arms[b]))
        diffs=[(x["total_ns"]-y["total_ns"])/1e9 for x,y in pairs
               if x["metrics"]["solved"] and y["metrics"]["solved"]]
        results[a+"-"+b]=dict(matched_n=len(diffs),conditional_GT_s=interval(diffs),
            correct_rate_difference=interval([int(x["metrics"]["correct"])-int(y["metrics"]["correct"])
                                              for x,y in pairs]))
    return results


def selection():
    out={}
    for method in ("random","cheapest","A","B","C"):
        counts=[]
        rng=Random(12001)
        for i in range(len(CASES)):
            _,op,truth,cost,seen,probes=case(i)
            worlds=possibilities(seen)
            j=probe(method,seen,probes,cost,rng)
            if j is not None:
                seen[j]=truth[j]
            after=possibilities(seen)
            labels={ideal(op,"".join(w)) for w in after}
            counts.append([len(worlds)-len(after),cost[j] if j is not None else 0,len(labels)==1])
        out[method]=[sum(x) for x in zip(*counts)]
    return out


if __name__=="__main__":
    print(json.dumps({"benchmark":analyze("v12/runs.jsonl"),"selector":selection()},indent=2))
