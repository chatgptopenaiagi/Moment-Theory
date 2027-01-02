"""Emit one self-contained raw record. Redirect only to a fresh file."""
import json,sys,platform
from dataclasses import asdict
from statistics import median,quantiles
from time import perf_counter_ns
from .calc import Case,cases,sensitivities,timeline,temporal,sheet,evaluator,D


def run():
    jobs=cases()
    results={}
    methods={'sheet':sheet,'temporal':temporal}
    for key,s in jobs.items():
        decision,value=evaluator(s)
        row=dict(inputs=asdict(s),reference=[decision,value])
        for name,method in methods.items():
            trials=[method(s),method(s)]
            if trials[0]!=trials[1]:
                raise ArithmeticError('unstable')
            pick,amount=trials[0]
            row[name]=dict(action=pick,amount=amount,correct=pick==decision,
                           error_eur=abs(amount-value) if value is not None and amount is not None else None)
        results[key]=row
    timings={name:[] for name in methods}
    for rep in range(102):
        for name in list(methods)[::(-1 if rep%2 else 1)]:
            method=methods[name]
            start=perf_counter_ns()
            for job in jobs.values():
                method(job)
            elapsed=perf_counter_ns()-start
            if rep:
                timings[name].append(elapsed)
    metrics={}
    for name,ns in timings.items():
        metrics[name]=dict(ns=ns,quartiles_ns=quantiles(ns,n=4,method='inclusive'),
                           correct=sum(row[name]['correct'] for row in results.values()),
                           within_budget=max(ns)<=10**9)
    win=metrics['temporal']['correct']>metrics['sheet']['correct']
    verdict='NO-GO'
    if win:
        verdict='GO' if metrics['temporal']['within_budget'] and results['stale']['temporal']['correct'] else 'CONDITIONAL GO'
    return dict(python=platform.python_version(),scenarios=sensitivities(),events=timeline(Case()),
                decisions=results,metrics=metrics,gate=verdict)


if __name__=='__main__':
    print(json.dumps(run(),default=str,indent=2))
