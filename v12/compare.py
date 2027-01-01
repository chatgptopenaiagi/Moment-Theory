import json
from pathlib import Path
from collections import Counter
from .analysis import analyze,selection


def main():
    orders=[]
    for name in ("runs","repeat"):
        p=Path("v12")/(name+".jsonl")
        d=analyze(p)
        decisions={(r["task"],r["arm"]):r["answer"] for r in map(json.loads,p.read_text().splitlines())}
        orders.append(decisions)
        summary=dict(benchmark=d,selector=selection(),letters={
            a:dict(Counter(x for (i,b),x in decisions.items() if b==a)) for a in "ABC"})
        (Path("v12")/(name+"-summary.json")).write_text(json.dumps(summary,indent=2)+"\n")
    print({a:sum(orders[0][i,a]==orders[1][i,a] for i in range(30)) for a in "ABC"})

if __name__=="__main__":
    main()
