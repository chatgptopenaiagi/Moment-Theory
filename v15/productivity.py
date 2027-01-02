"""Machine-only batch. No financial data or unrestricted model output."""
from random import Random
from time import perf_counter_ns as ns
from pathlib import Path
import json,sys
from v13.transport import Local


def items(seed):
    r=Random(seed)
    cases=[]
    for sign in [-1,1]*4:
        a,b=r.randint(100,900),r.randint(120,750)
        cases.append([a,b,a+b+sign*r.randint(1,80)])
    r.shuffle(cases)
    return cases


def infer(sock,question):
    body=dict(prompt='<|im_start|>user\n'+question+' /no_think<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n',
              grammar='root ::= "OK" | "LOSS"',n_predict=6,temperature=0,seed=42,cache_prompt=False)
    c=Local(sock)
    try:
        c.request('POST','/completion',json.dumps(body),{'Host':'localhost','Content-Type':'application/json'})
        reply=json.load(c.getresponse())
    finally:
        c.close()
    assert reply['timings']['cache_n']==0
    return reply['content'],reply['timings']


def solve(a,b,c):
    return 'OK' if a+b-c>=0 else 'LOSS'


def run(sock,path):
    old=list(map(json.loads,path.read_text().splitlines())) if path.exists() else []
    cases=items(15500)
    assert [x['inputs'] for x in old]==cases[:len(old)]
    with path.open('a') as output:
        for a,b,c in cases[len(old):]:
            prompt=f'Cash {a} EUR, receipt {b} EUR, expense {c} EUR. After both, nonnegative OK, negative LOSS. Label only.'
            t=ns()
            exact=solve(a,b,c)
            t1=ns()
            raw,tokens=infer(sock,prompt)
            t2=ns()
            check='LOSS' if c>a+b else 'OK'
            hybrid=raw if raw==check else check
            t3=ns()
            truth='OK' if b>=c-a else 'LOSS'
            print(json.dumps(dict(inputs=[a,b,c],prompt=prompt,C=exact,D=raw,E=hybrid,
                 truth=truth,ns=[t1-t,t2-t1,t3-t2],timing=tokens)),file=output,flush=True)


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]))
