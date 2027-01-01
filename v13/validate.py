"""Independent checks of trace truth, advice and timing. No policy imports."""
from pathlib import Path
from itertools import product
from random import Random
import json
ROOT=Path(__file__).parent


def check(condition):
    if not condition:
        raise ValueError("inconsistent trace")


def validate():
    rows=list(map(json.loads,(ROOT/"symbolic.jsonl").read_text().splitlines()))
    expected=list(product(range(10),"ABCDEFGH"))
    Random(13001).shuffle(expected)
    check(expected==[(r["id"],r["arm"]) for r in rows])
    file=json.loads((ROOT/"key.json").read_text())
    index={}
    for r in rows:
        i=r["id"]
        job,codes,signals,withdraw,offers=file[i]
        check(job==r["job"] and len(r["ticks"])==6)
        previously=False
        for t,tick in enumerate(r["ticks"]):
            check(tick["t"]==t)
            bits=f"{int(codes[t]):03b}"
            actual=bits[2]=="1" or bits.startswith("11")
            check(actual==tick["truth"])
            if t and actual and not r["ticks"][t-1]["truth"]:
                previously=False
            if tick["query"] is not None:
                j=tick["query"]
                check(str(j) in offers[t] and tick["reading"]==[j,int(bits[j])])
            check(tick["events"]=={str(j):[v,t+life] for at,j,v,life in signals if at==t})
            check(tick["withdrawn"]==[j for at,j in withdraw if at==t])
            decision=tick["epistemic"]
            positive=decision=="CONFIRMED_TRUE"
            negative=decision=="CONFIRMED_FALSE"
            previously |= positive and actual
            m=tick["metrics"]
            check(m["correct"]==(positive if actual else negative))
            check(m["fp"]==(positive and not actual) and m["fn"]==(negative and actual))
            check(m["reuse"]==(positive and not actual and previously))
            check(all(x>=0 for x in tick["phases_ns"]))
        index[i,r["arm"]]=r["ticks"][i%6]["epistemic"]
    seen=set()
    for row in map(json.loads,(ROOT/"readout.jsonl").read_text().splitlines()):
        i,a,b=row["id"],row["arm"],row["block"]
        check((i,a,b) not in seen and b in [0,1])
        seen.add((i,a,b))
        acts=["attempt","decline","abstain"]
        Random(i+13001).shuffle(acts)
        check(row["action"]==acts[("ABC".index(row["position"])+b)%3])
        check(index[i,a]==row["recommendation"])
        check(row["timing"]["cache_n"]==0 and row["timing"]["predicted_n"]==1)
    check(len(seen)==160)


if __name__=="__main__":
    validate()
    print("480 symbolic decisions and 160 readouts checked")
