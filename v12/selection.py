"""Experiment selection with finite hypotheses. No probability defaults."""
from math import log2, isclose


def value(worlds, test, cost, weights=None):
    if not worlds or cost <= 0:
        raise ValueError("positive cost and nonempty hypotheses required")
    groups = {}
    for i,w in enumerate(worlds):
        groups.setdefault(test(w),[]).append(i)
    worst = max(map(len,groups.values()))
    result = {"guaranteed_eliminations_per_cost":(len(worlds)-worst)/cost}
    if weights is not None:
        if len(weights)!=len(worlds) or min(weights)<0 or not isclose(sum(weights),1):
            raise ValueError("explicit normalized prior required")
        mass = [sum(weights[i] for i in g) for g in groups.values()]
        result["expected_bits_per_cost"] = -sum(p*log2(p) for p in mass if p)/cost
        result["expected_eliminations_per_cost"] = sum(
            p*(len(worlds)-len(g)) for p,g in zip(mass,groups.values()))/cost
    return result


def pick(worlds, costs, available):
    scores = {i:value(worlds,lambda w:w[i],costs[i])["guaranteed_eliminations_per_cost"]
              for i in available}
    return min(scores,key=lambda i:(-scores[i],costs[i],i)) if scores else None
