"""Evaluator-only cases. A state is (primary, power, backup, link, capability)."""
from random import Random


def task(seed):
    r=Random(seed)
    family=seed%5
    phase=(seed//5)%6
    for t in range(24):
        x=(t+phase)%12
        bits=[int(r.random()<.65) for _ in range(4)]+[1]
        paths=[(0,1,4),(2,3,4)]
        if family==0:
            bits[:4]=[int(2<=x<8),int(x<6),int(x>=8),int(x!=10)]
        if family==1:
            bits[0]=int(x in (1,4,5,9))
            paths=[(0,4)]
        if family==2:
            bits[4]=int(x>=phase+1)
            bits[1]=int(x<8)
        if family==3:
            paths=[(0,1,3,4),(1,2,4),(0,2,4)]
        if family==4:
            paths=[[(2,4)],[(0,1,4),(3,4)],[(0,2,3,4)]][(t//4)%3]
        events=[]
        withdrawn=[]
        for i,v in enumerate(bits):
            if r.random() < (.23 if family!=2 else .1+.06*phase):
                events.append((f's{i}',i,v,t+1,None))
        if family==3:
            if t%4==0:
                events.extend([('root',1,bits[1],t+2,None),('copy',0,bits[0],t+4,'root'),
                               ('chain',2,bits[2],t+4,'copy'),('other',0,1-bits[0],t+2,None)])
            if t%4==1:
                withdrawn.append('root')
                events.append(('independent',2,bits[2],t+1,None))
            if t%4==3:
                withdrawn+=['copy','chain','other']
        if family==4 and t%4==0:
            withdrawn+=[f's{i}' for i in range(5)]
        yield tuple(bits),tuple(paths),tuple(events),tuple(withdrawn)
