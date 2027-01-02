"""Public route projections. No task IDs, scoring, generators or file access."""
from itertools import product

BITS = range(5)
WORLDS = tuple(product((0,1), repeat=5))


def direct(routes, mem):
    if any(all(mem.get(i)==1 for i in path) for path in routes):
        return 1
    if all(any(mem.get(i)==0 for i in path) for path in routes):
        return 0
    return None


def minimal(sets):
    unique = set(map(frozenset, sets))
    return [x for x in unique if not any(y < x for y in unique)]


def supports(routes, mem):
    yes = minimal(p for p in routes if all(mem.get(i)==1 for i in p))
    blockers = [[i for i in p if mem.get(i)==0] for p in routes]
    no = minimal(product(*blockers))
    return yes, no


def worlds(mem):
    return [w for w in WORLDS if all(w[i]==v for i,v in mem.items())]


def project(arm, routes, mem):
    if arm in 'EGH':
        pos, neg = supports(routes, mem)
        return 1 if pos else 0 if neg else None
    if arm in 'DF':
        results = {int(any(all(w[i] for i in p) for p in routes)) for w in worlds(mem)}
        return results.pop() if len(results)==1 else None
    return direct(routes, mem)


def choose(arm, routes, mem, adaptive=False):
    if direct(routes, mem) is not None:
        return None
    live = [p for p in routes if all(mem.get(i)!=0 for i in p)]
    free = [i for i in BITS if i not in mem]
    if adaptive:
        free = [i for i in free if any(direct(routes,mem | {i:v}) is not None for v in (0,1))]
    if not free:
        return None

    def score(i):
        if arm in 'AB':
            return i
        if arm=='C':
            return min((sum(j not in mem for j in p) for p in live if i in p),default=99)
        if arm=='I':
            return -sum(i in p for p in live)
        if arm=='D':
            ws=worlds(mem)
            return max(sum(w[i]==v for w in ws) for v in (0,1))
        if arm=='E':
            return -sum(i in s for s in minimal(set(p)-mem.keys() for p in live))
        branches=[]
        for v in (0,1):
            m=mem | {i:v}
            # Number of pairs of possible worlds disagreeing on reachability.
            ws=worlds(m)
            n=sum(any(all(w[j] for j in p) for p in routes) for w in ws)
            branches.append(n*(len(ws)-n))
        return max(branches) if arm=='F' else sum(branches)
    return min(free,key=score)


class Agent:
    def __init__(self, arm):
        self.arm=arm
        self.log={}

    def update(self,t,retract,events):
        for key in retract:
            self.log.pop(key,None)
        for key,i,v,end,parent in events:
            self.log.pop(key,None)
            self.log[key]=(i,v,end,parent)
        # Dependencies here are one parent chain ending in a sensor root.
        def active(key,seen):
            if key in seen or key not in self.log:
                return False
            _,_,end,parent=self.log[key]
            return (self.arm in 'AG' or t<end) and (parent is None or active(parent,seen|{key}))
        groups={}
        for key,(i,v,_,_) in self.log.items():
            if active(key,set()):
                groups.setdefault(i,[]).append((key,v))
        mem={}
        for i,rows in groups.items():
            if self.arm in 'ABC':
                mem[i]=rows[-1][1]
            elif rows[-1][0].startswith('probe') and self.log[rows[-1][0]][2]==t+1:
                mem[i]=rows[-1][1]
            elif len({v for _,v in rows})==1:
                mem[i]=rows[0][1]
        return mem
