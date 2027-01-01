"""Finite positive Horn support with explicit signed literals, alternatives and expiry."""
from copy import deepcopy
from itertools import product

POS,NEG,UNK,BOTH,OLD="CONFIRMED_TRUE","CONFIRMED_FALSE","UNKNOWN","CONFLICTING_EVIDENCE","STALE"
MODEL={POS:"ACCESSIBLE_IN_MODEL",NEG:"INACCESSIBLE_IN_MODEL"}


def labels(facts,rules):
    """Least grounded support, retaining inclusion-minimal sets of evidence IDs."""
    out={}
    def put(k,s):
        pool=out.setdefault(k,set())
        if any(x<=s for x in pool):
            return False
        pool.difference_update([x for x in pool if s<x])
        pool.add(s)
        return True
    for k,e in facts:
        put(k,frozenset([e]))
    while True:
        changed=False
        for goal,body in rules:
            if not body:
                raise ValueError("empty justification")
            for args in product(*(out.get(x,()) for x in body)):
                changed |= put(goal,frozenset().union(*args))
        if not changed:
            return out


def verdict(support,k):
    a,b=bool(support.get(k)),bool(support.get("!"+k))
    return BOTH if a and b else POS if a else NEG if b else UNK


class Registry:
    def __init__(self,revision,observer,scope,rules):
        self.key=(revision,observer,scope)
        self.rules=deepcopy(rules)
        self.rows={}
        self.history=[]

    def update(self,t,add=(),withdraw=()):
        if self.history and t<=self.history[-1]["tick"]:
            raise ValueError("append in increasing tick order")
        rows=deepcopy(self.rows)
        for uid in withdraw:
            rows[uid]["revoked"]=t
        for uid,literal,until,scope in add:
            if uid in rows or until<=t:
                raise ValueError("nonunique evidence or invalid validity")
            rows[uid]=dict(literal=literal,from_tick=t,until=until,scope=scope,revoked=None)
        live=[(r["literal"],i) for i,r in rows.items()
              if r["revoked"] is None and t<r["until"] and r["scope"]==self.key[2]]
        raw=labels(live,self.rules)
        conflicts=sorted(k for k in raw if not k.startswith("!") and "!"+k in raw)
        # Keep both direct signs visible but quarantine conflicting premises.
        grounded=labels(live,[(head,body) for head,body in self.rules
                              if not any(x.lstrip("!") in conflicts for x in body)])
        before=self.history[-1]["supports"] if self.history else {}
        supports={k:sorted(sorted(s) for s in v) for k,v in grounded.items()}
        props={}
        for k in ("F","A","U"):
            status=verdict(grounded,k)
            expired=any(rows[x]["until"]<=t and rows[x]["revoked"] is None
                        for key in (k,"!"+k) for ids in before.get(key,[]) for x in ids)
            if status==UNK and (expired or (self.history and self.history[-1]["K"][k]==OLD)):
                status=OLD
            props[k]=status
        snap=dict(conflicts=conflicts,revision=self.key[0],observer=self.key[1],scope=self.key[2],tick=t,
                  assumptions=self.rules,observations=rows,supports=supports,K=props,
                  invalidation="expiry, withdrawal or scope change",
                  changed=sorted(k for k in set(before)|set(supports) if before.get(k)!=supports.get(k)),
                  lost=sorted(set(before)-set(supports)),
                  investigate=[k for k,v in props.items() if v in (UNK,OLD,BOTH)])
        # Signed support is retained for explanation. Never authorize action
        # from conflicting support, even if a conditional proof exists.
        snap["decision_enabled"]=props["A"]==POS and "decision" in grounded
        snap["valid_certificates"]=["certificate"] if props["A"]==POS and "certificate" in grounded else []
        self.rows=rows
        self.history.append(deepcopy(snap))
        return deepcopy(snap)


def fixture():
    reg=Registry("R13.1","operator","lab",[
        ("route",["permission","package"]),("route",["backup"]),
        ("A",["route"]),("certificate",["A"]),("decision",["certificate"]),
        ("x",["y"]),("y",["x"])])
    reg.update(0,[("obs","permission",9,"lab"),("f","F",9,"lab")])
    reg.update(1,[("h","package",5,"lab"),("b","backup",3,"lab")])
    reg.update(2,withdraw=["h"])
    reg.update(3)
    reg.update(4,[("a","A",9,"lab")])
    reg.update(5,[("n","!A",9,"lab")],["a"])
    reg.update(6,withdraw=["n"])
    reg.update(7,[("p","A",9,"lab"),("m","!A",9,"lab")])
    return reg.history
