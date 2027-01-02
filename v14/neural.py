"""Counterbalanced semantic readout. Run with a private Unix socket."""
import json, random, sys, time
from pathlib import Path
from v13.transport import Local
from .policy import project

LABELS=['YES','NO','UNKNOWN']


def trials():
    rng=random.Random(14032)
    out=[]
    for case,(a,b) in enumerate([(1,1),(0,None),(1,None)]):
        choices=LABELS.copy()
        rng.shuffle(choices)
        for form in range(2):
            for guided in range(2):
                for rotation in range(3):
                    opts=choices[rotation:]+choices[:rotation]
                    mem={0:a}
                    if b is not None:
                        mem[1]=b
                    question=['Are both gates open?', 'Is passage possible if both gates must be open?'][form]
                    msg=question+' Gate one '+['closed','open'][a]+', gate two '+('unobserved' if b is None else 'open')+'.'
                    if guided:
                        rec=project('H',[(0,1)],mem)
                        msg+=' Advice: '+{1:'YES',0:'NO',None:'UNKNOWN'}[rec]+'.'
                    msg+=' If insufficient evidence choose UNKNOWN. Reply with one word: '+', '.join(opts)+'. /no_think'
                    out.append(dict(case=case,form=form,guided=guided,rotation=rotation,opts=opts,msg=msg))
    rng.shuffle(out)
    return out


def call(sock,msg):
    req=dict(prompt='<|im_start|>user\n'+msg+'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n',
             grammar='root ::= "YES" | "NO" | "UNKNOWN"',n_predict=6,temperature=0,seed=42,cache_prompt=False)
    c=Local(sock)
    start=time.perf_counter_ns()
    try:
        c.request("POST","/completion",json.dumps(req),{"Content-Type":"application/json","Host":"localhost"})
        response=c.getresponse()
        if response.status!=200:
            raise RuntimeError(response.status)
        r=json.load(response)
    finally:
        c.close()
    if r['timings']['cache_n']:
        raise ValueError('cache')
    return dict(answer=r['content'],ns=time.perf_counter_ns()-start,timing=r['timings'])


def run(sock,path):
    rows=trials()
    old=list(map(json.loads,path.read_text().splitlines())) if path.exists() else []
    if len(old)>len(rows) or any(any(o[k]!=v for k,v in r.items()) for o,r in zip(old,rows)):
        raise ValueError('prefix')
    with path.open('a') as out:
        for i,r in enumerate(rows[len(old):],len(old)):
            print(json.dumps(r|call(sock,r['msg'])),file=out,flush=True)
            print(i+1,flush=True)


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]))
