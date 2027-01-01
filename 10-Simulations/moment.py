"""Finite Mission 001 models. All clocks use inclusive integer ticks."""
import json
from fractions import Fraction
from itertools import product


def reachable(edges, start):
    seen, todo = {start}, [start]
    while todo:
        for node in edges.get(todo.pop(), ()):
            if node not in seen:
                seen.add(node)
                todo.append(node)
    return seen


def recall(n, states):
    """Uniform symbol, deterministic encoder then decoder, no second look."""
    if n < 1 or states < 1:
        raise ValueError
    scores = (sum(dec[enc[i]] == i for i in range(n))
              for enc in product(range(states), repeat=n)
              for dec in product(range(n), repeat=states))
    return Fraction(max(scores), n)


def unlock(rules, initial=()):
    """Monotone prerequisites. Each action adds one permanent token."""
    have = set(initial)
    while True:
        more = {k for k, required in rules.items() if have >= required} - have
        if not more:
            return sorted(have)
        have.update(more)


def starts(windows, duration):
    if duration < 0:
        raise ValueError
    return sorted({t for a, b in windows for t in range(a, b-duration+1)})


def execute(signal, actions):
    """Hidden fair bit. Enumerate maps from observed bit to executable action."""
    return max(Fraction(sum(policy[signal[i]] == i for i in (0, 1)), 2)
               for policy in product(actions, repeat=2))


def dual(bridge):
    edges = {'A0': ['A1'], 'B0': ['B1']}
    if bridge:
        edges['A1'] = ['B0']
    return sorted(reachable(edges, 'A0'))


def timely(horizon, latency):
    if min(horizon, latency) < 0:
        raise ValueError
    return -horizon + latency <= 0


def run():
    edges = {'s': ['goal', 'trap'], 'trap': ['trap']}
    rules = {'door': {'key'}, 'exit': {'door'}}
    return {
        '1_recall': [str(recall(3, m)) for m in (1, 2, 3)],
        '2_tokens': [unlock(rules, seed) for seed in ([], ['key'])],
        '3_starts': starts([(1, 4), (7, 9)], 2),
        '4_lost': sorted(reachable(edges, 's') - reachable(edges, 'trap')),
        '5_success': [[str(execute(sig, acts)) for acts in [(0,), (0, 1)]]
                      for sig in [(0, 0), (0, 1)]],
        '6_regenesis_proxy': [dual(b) for b in (False, True)],
        '7_timely': [timely(h, 3) for h in (2, 3, 4)],
        'vehicle_km': [str(Fraction(v*m, 60)) for v, m in
                       [(40, 12), (50, 12), (40, 15)]]}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
