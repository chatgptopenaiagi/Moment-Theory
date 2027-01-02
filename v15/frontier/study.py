"""Finite equal-cap comparison. Run as python3 -m v15.frontier.study."""
from functools import cache
from itertools import combinations, permutations, product
import json

from v14.policy import choose, project
from v15.bench import ROUTES

BITS = range(5)
ARMS = ('B', 'I', 'H', 'fixed', 'DP')


def unknown(state):
    return [i for i in BITS if state[i] is None]


def reveal(state, i, value):
    assert state[i] is None
    return state[:i] + (value,) + state[i+1:]


@cache
def known(state):
    # Lower and upper bounds coincide exactly for this monotone gate.
    def bound(fill):
        return int(any(all(state[i] if state[i] is not None else fill
                           for i in route) for route in ROUTES))
    lo, hi = bound(0), bound(1)
    return lo if lo == hi else None


@cache
def tree(state, cap, order=None):
    """Minimize unresolved worlds, then total reads, then query index."""
    n = 2 ** len(unknown(state))
    if known(state) is not None:
        return 0, 0, None
    if not cap:
        return n, 0, None
    choices = unknown(state) if order is None else order[:1]
    scores = []
    for i in choices:
        left, right = (tree(reveal(state, i, v), cap-1,
                            None if order is None else order[1:]) for v in (0, 1))
        scores.append((left[0]+right[0], n+left[1]+right[1], i))
    return min(scores)


@cache
def fixed(state, cap):
    return min(permutations(unknown(state), cap),
               key=lambda seq: tree(state, cap, seq)[:2])


def episode(arm, state, cap, probe):
    order = fixed(state, cap) if arm == 'fixed' else None
    indices = []
    for remaining in range(cap, -1, -1):
        mem = {i: v for i, v in enumerate(state) if v is not None}
        verdict = known(state)
        # Matched information at every prefix, including the terminal state.
        for method in ('B', 'I', 'H'):
            assert project(method, ROUTES, mem) == verdict
        if verdict is not None or not remaining:
            return [indices, verdict]
        if arm == 'fixed':
            i = order[len(indices)]
        elif arm == 'DP':
            i = tree(state, remaining)[2]
        else:
            i = choose(arm, ROUTES, mem)
        assert i in unknown(state)
        indices.append(i)
        state = reveal(state, i, probe(i))


def cases():
    for count in range(1, 6):
        for cap in range(1, min(2, count)+1):
            for mask in combinations(BITS, count):
                for world in product((0, 1), repeat=5):
                    public = tuple(None if i in mask else v for i, v in enumerate(world))
                    arms = {a: episode(a, public, cap, world.__getitem__) for a in ARMS}
                    yield dict(world=world, hidden=mask, cap=cap, arms=arms)


if __name__ == '__main__':
    for row in cases():
        print(json.dumps(row, separators=(',', ':')))
