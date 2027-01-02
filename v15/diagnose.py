"""Offline bridge to V14 agents. Input consists only of public statements."""
from v14.policy import Agent, choose, project

class Diagnostic:
    def __init__(self,arm):
        self.agent=Agent(arm)
        self.arm=arm

    def tick(self,t,offers,withdrawals,paths,probe):
        mem=self.agent.update(t,withdrawals,offers)
        q=choose(self.arm,paths,mem)
        if q is not None:
            value=probe(q)
            mem=self.agent.update(t,[],[(f'probe{q}',q,value,t+1,None)])
        return project(self.arm,paths,mem)
