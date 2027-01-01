"""Frozen scoring. Windows never cross episode boundaries."""
from statistics import mean, median, pstdev
from random import Random
from collections import Counter
import json
from .pilot import BASE, cases
from .revision import POS,NEG


def describe(seq):
    a=[x for x in seq if x is not None]
    return dict(n=len(a),missing=len(seq)-len(a),values=seq,
                min_med_max_sd=[min(a),median(a),max(a),pstdev(a)] if a else None)


def summarize(row):
    ticks=row["ticks"]
    out={k:sum(t["metrics"][k] for t in ticks) for k in ticks[0]["metrics"]}
    out["actual_positive"]=sum(t["truth"] for t in ticks)
    detection,confirmation,invalidation,penalty=[],[],[],[]
    for i in range(1,len(ticks)):
        state=ticks[i]["truth"]
        if state==ticks[i-1]["truth"]:
            continue
        end=next((j for j in range(i+1,len(ticks)) if ticks[j]["truth"]!=state),len(ticks))
        lag=next((j-i for j in range(i,end) if ticks[j]["metrics"]["correct"]),None)
        detection.append(lag)
        if state:
            confirmation.append(lag)
            penalty.append(end-i if lag is None else lag)
        elif ticks[i-1]["epistemic"]==POS:
            invalidation.append(next((j-i for j in range(i,end) if ticks[j]["epistemic"]!=POS),None))
    out.update(confirmation=confirmation,detection=detection,invalidation=invalidation,penalty=penalty,
               misses=confirmation.count(None),wall_ns=row["wall_ns"],setup_ns=row["setup_ns"],
               revision_ns=sum(t["phases_ns"][0] for t in ticks))
    return out


def boot(pairs):
    rng=Random(1313)
    def effect(v):
        n=sum(b for a,b in v)
        return sum(a for a,b in v)/n if n else None
    vals=[effect(rng.choices(pairs,k=len(pairs))) for _ in range(4000)]
    good=sorted(x for x in vals if x is not None)
    return [effect(pairs),good[int(.025*len(good))],good[int(.975*len(good))],len(vals)-len(good)]


def evaluate(rows):
    if [(x["id"],x["arm"]) for x in rows]!=cases():
        raise ValueError("incomplete or reordered trials")
    arms={}
    summary={}
    for a in "ABCDEFGH":
        group=[summarize(r) for r in sorted(rows,key=lambda x:x["id"]) if r["arm"]==a]
        arms[a]=group
        table={}
        for k in group[0]:
            vs=[r[k] for r in group]
            table[k]=describe(sum(vs,[])) if isinstance(vs[0],list) else sum(vs)
        table["job_wall"]=describe([r["wall_ns"] for r in group])
        table["accuracy"]=table["correct"]/60
        table["fpr"]=table["fp"]/(60-table["actual_positive"])
        table["fnr"]=table["fn"]/table["actual_positive"]
        table["justified_fraction"]=table["justified"]/table["abstain"] if table["abstain"] else None
        summary[a]=table
    pairs=list(zip(arms["F"],arms["B"]))
    ci={k:boot([(f[k]-b[k],6) for f,b in pairs]) for k in ("reuse","fp","correct")}
    ci["penalty"]=boot([(sum(f["penalty"])-sum(b["penalty"]),len(f["penalty"])) for f,b in pairs])
    return {"arms":summary,"paired_F_minus_B":ci}


def neural(rows,records):
    index={(x["id"],x["arm"]):x for x in records}
    expected=[(i,a,b) for b in range(2) for i,a in cases(13002+b)]
    if [(r["id"],r["arm"],r["block"]) for r in rows]!=expected:
        raise ValueError("missing readouts")
    summary={}
    for a in "ABCDEFGH":
        selected=[r for r in rows if r["arm"]==a]
        agree=correct=tokens=0
        actions={}
        for r in selected:
            i=r["id"]
            t=index[i,a]["ticks"][i%6]
            if r["recommendation"]!=t["epistemic"] or r["timing"]["cache_n"]!=0:
                raise ValueError("readout input mismatch")
            act=r["action"]
            actions[i,r["block"]]=act
            agree+=act=={POS:"attempt",NEG:"decline"}.get(t["epistemic"],"abstain")
            correct+=act==("attempt" if t["truth"] else "decline")
            tokens+=r["timing"]["prompt_n"]+r["timing"]["predicted_n"]
        summary[a]=dict(agree=agree,correct=correct,tokens=tokens,
                        positions=dict(Counter(r["position"] for r in selected)),
                        wall_ns=describe([r["ns"] for r in selected]),
                        changed=sum(actions[i,0]!=actions[i,1] for i in range(10)))
    return summary


def load(name):
    return list(map(json.loads,(BASE/(name+".jsonl")).read_text().splitlines()))


if __name__=="__main__":
    records=load("symbolic")
    output=evaluate(records)
    output["neural"]=neural(load("readout"),records)
    (BASE/"scores.json").write_text(json.dumps(output,indent=2)+"\n")
