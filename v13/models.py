"""Exact synthetic examples, no device calibration or quantum experiment."""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from .revision import fixture


def lag(r,a,k):
    """Caller supplies one aligned episode. Never subtract missing timestamps."""
    if any(t is None for t in (r,a,k)):
        return None
    if not r<=a<=k:
        raise ValueError("unsound present confirmation or unmatched episodes")
    return dict(access=a-r,knowledge=k-a,total=k-r)


def delay_bounds(last_negative,first_positive,confirmation):
    if not last_negative<first_positive<=confirmation:
        raise ValueError
    return [confirmation-first_positive,confirmation-last_negative]  # half-open


def gains(setup,series):
    """One resource unit per call. No implicit conversion."""
    g=-Q(setup)
    for traditional,diagnosis,revision in series:
        if None in (traditional,diagnosis,revision):
            return
        g+=Q(traditional)-Q(diagnosis)-Q(revision)
        yield g


def control():
    # Reach 2 by step 3 with two units of fuel, control u in {0,1}.
    # At step 2 a forced loss of one unit of position occurs.
    paths=[]
    for inputs in product((0,1), repeat=3):
        x,fuel=0,2
        for t,u in enumerate(inputs,1):
            if u>fuel:
                break
            fuel-=u
            x=max(0,x+u-int(t==2))
            if x>=2:
                paths.append(inputs)
                break
    return paths


def stochastic():
    # Stipulated independent fair trials. Missing the first 3 has probability 1/8.
    return [str(sum(Q(1,2)**j for j in range(1,n+1))) for n in range(1,4)]


def results():
    return dict(revision=fixture(),transport_starts=[t for t in range(11) if 2<=t and t+3<=8],
        control=control(),probability_hit_by_n=stochastic(),example_lags=lag(1,3,5),
        bounds=delay_bounds(2,5,6),credit_gains=[str(x) for x in gains(4,[(7,2,1),(7,2,0),(7,2,11)])])

if __name__=="__main__":
    Path("v13/examples.json").write_text(json.dumps(results(),indent=2)+"\n")


def assessment(snapshot, model, real=None):
    """Evaluator-only join. The observer never receives the hidden physical column."""
    return dict(tick=snapshot["tick"], model=model, reported=snapshot["K"],
                V={k:[None if real is None else real[k], snapshot["K"][k]]
                   for k in ("F","A","U")})


def pareto(rows):
    if any(None in costs for costs in rows.values()):
        raise ValueError("incomplete objectives")
    return [k for k,x in rows.items() if not any(
        x!=y and all(a<=b for a,b in zip(y,x,strict=True)) for y in rows.values())]
