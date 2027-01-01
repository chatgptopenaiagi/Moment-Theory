"""Policies receive public events only. Each query is a bit index."""
from itertools import product
from .revision import labels,verdict,POS,NEG,UNK,BOTH,OLD,MODEL

RULES=[("A",["p","q"]),("A",["r"]),("!A",["!p","!r"]),("!A",["!q","!r"])]
WORLDS=list(product((0,1),repeat=3))


def compatible(memory):
    return [w for w in WORLDS if all(w[i]==v for i,v in memory.items())]


def agrees(w):
    return bool((w[0] and w[1]) or w[2])


def infer(mem,arm):
    if arm in "DE":
        truth={agrees(w) for w in compatible(mem)}
        return POS if truth=={True} else NEG if truth=={False} else UNK
    facts=[(("" if v else "!")+"pqr"[i],str(i)) for i,v in mem.items()]
    if arm=="C":
        # One assumption per observed literal, nogoods = complementary pairs.
        # For this acyclic fragment all minimal labels fit in the 8 subsets.
        envs={"A":[], "!A":[]}
        terms=set(k for k,_ in facts)
        for head,body in RULES:
            e=set(body)
            if e<=terms and not any("!"+a in e for a in e):
                if not any(s<=e for s in envs[head]):
                    envs[head]=[s for s in envs[head] if not e<s]+[e]
        return verdict(envs,"A")
    if arm in "AB":
        a,b,c=(mem.get(i) for i in range(3))
        return POS if c==1 or a==b==1 else NEG if c==0 and 0 in (a,b) else UNK
    return verdict(labels(facts,[rule for rule in RULES if arm!="H" or rule[1]!=["r"]]),"A")


class Agent:
    def __init__(self,arm):
        self.arm=arm
        self.log={}
        self.previous=UNK

    def revise(self,t,events,retract):
        if self.arm=="A":
            self.log.clear()
        for i in retract:
            self.log.pop(i,None)
        self.log.update(events)
        self.mem={i:v for i,(v,end) in self.log.items() if self.arm in "BG" or t<end}
        self.t=t

    def choose(self,options):
        arm=self.arm
        if infer(self.mem,arm)!=UNK:
            return None
        free=[i for i in options if i not in self.mem]
        if not free:
            return None
        if arm in "ABC":
            return free[0]
        worlds=compatible(self.mem)
        def uncertainty(ws):
            return int(len(set(map(agrees,ws)))>1)
        def score(i):
            branches=[[w for w in worlds if w[i]==v] for v in (0,1)]
            if arm=="D":
                return -min(map(len,branches))
            if arm=="E":
                return max(map(uncertainty,branches))
            return sum(map(uncertainty,branches))
        return min(free,key=score)

    def answer(self,read):
        if read is not None:
            i,v=read
            self.mem[i]=v
            self.log[i]=(v,self.t+1)
        k=infer(self.mem,self.arm)
        if k==UNK and self.previous in (POS,NEG,OLD) and any(end<=self.t for _,end in self.log.values()):
            k=OLD
        self.previous=k
        return k,MODEL.get(k,"UNDETERMINED_IN_MODEL")
