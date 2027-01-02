"""Independent completion oracle and exhaustive fixed/adaptive tree checks."""
from collections import defaultdict, Counter
from itertools import product, combinations
import json
from pathlib import Path

BITS = range(5)
WORLDS = list(product((0, 1), repeat=5))
ARMS = ('B', 'I', 'H', 'fixed', 'DP')


def target(w):
    cash = 10000
    eligible = w[4] and (w[0]*w[1] + w[2]*w[3] > 0)
    for _ in range(12):
        cash += 1500 + 500*eligible
    return int(cash >= 31000)


def cert(ws):
    answers = {target(w) for w in ws}
    return answers.pop() if len(answers) == 1 else None


def exhaustive(ws, mask, cap, adaptive):
    if cert(ws) is not None:
        return 0, 0
    candidates = []
    for first in mask:
        rest = [i for i in mask if i != first] if cap == 2 else [None]
        for pair in product(rest, repeat=2):
            if not adaptive and pair[0] != pair[1]:
                continue
            unresolved, reads = 0, len(ws)
            for bit, second in enumerate(pair):
                branch = [w for w in ws if w[first] == bit]
                if cert(branch) is not None:
                    continue
                if second is None:
                    unresolved += len(branch)
                    continue
                reads += len(branch)
                for v in (0, 1):
                    leaf = [w for w in branch if w[second] == v]
                    if cert(leaf) is None:
                        unresolved += len(leaf)
            candidates.append((unresolved, reads))
    return min(candidates)


def verify(rows):
    expected = {(mask, cap, w) for k in range(1, 6) for mask in combinations(BITS, k)
                for cap in range(1, min(k, 2)+1) for w in WORLDS}
    groups = defaultdict(list)
    totals = defaultdict(lambda: {a: Counter() for a in ARMS})
    actions = {}
    for row in rows:
        mask, cap, w = tuple(row['hidden']), row['cap'], tuple(row['world'])
        expected.remove((mask, cap, w))
        visible = tuple((i, w[i]) for i in BITS if i not in mask)
        groups[mask, cap, visible].append(row)
        ws = [x for x in WORLDS if all(x[i] == v for i, v in visible)]
        assert set(row['arms']) == set(ARMS)
        for arm, (qs, sign) in row['arms'].items():
            assert len(qs) == len(set(qs)) <= cap and set(qs) <= set(mask)
            pool, prefix = ws, visible
            for j, i in enumerate(qs):
                assert cert(pool) is None
                key = (arm, cap, visible, j if arm == 'fixed' else prefix)
                assert actions.setdefault(key, i) == i
                prefix += ((i, w[i]),)
                pool = [x for x in pool if x[i] == w[i]]
            assert sign == cert(pool)
            assert sign is not None or len(qs) == cap
            hit = sign == target(w)
            h = row['arms']['H'][1] == target(w)
            totals[f'{len(mask)}/{cap}'][arm].update(
                correct=int(hit), abstain=int(sign is None), wrong=int(not hit and sign is not None),
                reads=len(qs), wins_vs_H=int(hit and not h), losses_vs_H=int(h and not hit))
    assert not expected
    for (mask, cap, _), group in groups.items():
        for arm in ('fixed', 'DP'):
            results = [r['arms'][arm] for r in group]
            score = sum(s is None for _, s in results), sum(len(q) for q, _ in results)
            assert score == exhaustive([r['world'] for r in group], mask, cap, arm == 'DP')
    return totals


if __name__ == '__main__':
    path = Path(__file__).with_name('cases.jsonl')
    print(json.dumps(verify(map(json.loads, path.read_text().splitlines())), indent=2))
