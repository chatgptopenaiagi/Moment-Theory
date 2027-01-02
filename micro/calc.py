"""Deterministic arithmetic in EUR. End-of-month deposits."""
from decimal import Decimal as D, getcontext
from dataclasses import dataclass, replace

getcontext().prec=48
TARGET=D(1000000)
INITIAL=D(10000)
P=D(1500)


def factor(rate):
    return (1+D(rate))**(D(1)/12)


def balance(n,c,p,q):
    return c+n*p if q==1 else c*q**n+p*(q**n-1)/(q-1)


def scenario(c=INITIAL,p=P,rate='0.05',inflation='0',indexed=True,tax='0',fee='0'):
    growth=factor(rate)
    prices=factor(inflation)
    net=(growth-max(0,growth-1)*D(tax))*factor(-D(fee))
    def value(t):
        if indexed:
            return balance(t,c,p,net/prices)
        return balance(t,c,p,net)/prices**t
    hit=next((t for t in range(1201) if value(t)>=TARGET),None)
    # Independent nominal ledger. Deflate only for comparison.
    amount=c
    index=D(1)
    first=None
    for t in range(1201):
        if amount>=TARGET*index:
            first=t
            break
        index*=prices
        gain=amount*(growth-1)
        amount=(amount+gain-max(0,gain)*D(tax))*factor(-D(fee))
        amount+=p*index if indexed else p
    if first!=hit or hit is not None and abs(value(hit)-amount/index)>D('0.00001'):
        raise ArithmeticError((first,hit))
    return dict(month=hit,previous=value(hit-1) if hit else None,
                reached=value(hit) if hit is not None else None,
                horizons={n:value(n) for n in (240,300,360)})


def sensitivities():
    return {k:scenario(**opts) for k,opts in {
        'base':{},'capital':dict(c=D(20000)),'saving':dict(p=D(2000)),
        'zero':dict(rate='0'),'return':dict(rate='0.07'),
        'real':dict(inflation='0.02'),'fixed':dict(inflation='0.02',indexed=False),
        'tax':dict(tax='0.20'),'fee':dict(fee='0.01')}.items()}


@dataclass(frozen=True)
class Case:
    c:D=INITIAL
    income:D=D(3000)
    savings:D=P
    rate:D=D('0.05')
    fee:D=D(2400)
    hours:int=120
    hourly:D=D(15)
    duration:int=6
    length:int=120
    rise:D=D(600)
    recurring:D=D(100)
    prob:D=D('0.65')
    horizon:int=360
    access:int=1
    expiry:int=2


def cases():
    return {k:replace(Case(),**opts) for k,opts in {
        'base':{},'failure':dict(prob=D(0)),'success':dict(prob=D(1)),
        'low':dict(prob=D('0.05')),'cost':dict(fee=D(9000)),
        'short':dict(length=6),'no_surplus':dict(rise=D(100)),
        'upkeep':dict(recurring=D(300)),'training':dict(duration=12),
        'horizon':dict(horizon=12),'stale':dict(expiry=1),
        'renewed':dict(prob=D('0.10'))}.items()}


def extra(s,n,success,human):
    if n<s.access:
        return D(0)
    q=factor(s.rate)
    start=s.access+s.duration+2
    count=max(0,min(s.length,n-start+1))
    gain=balance(count,D(0),s.rise-s.recurring,q)*q**max(0,n-start-count+1)
    cost=s.fee+(s.hours*s.hourly if human else 0)
    return success*gain-cost*q**(n-s.access)


def temporal(s):
    if not 0<=s.access<s.expiry:
        return 'DEFER',None
    good=extra(s,s.horizon,1,True)
    bad=extra(s,s.horizon,0,True)
    expected=s.prob*good+(1-s.prob)*bad
    return ('TRAIN' if expected>D('0.01') else 'KEEP'),expected


def sheet(s):
    """Ordinary spreadsheet: evolve balances and foregone time separately."""
    if s.expiry<=s.access or s.access<0:
        return 'DEFER',None
    q=factor(s.rate)
    baseline=good=bad=s.c
    human=D(0)
    for t in range(1,s.horizon+1):
        charge=s.fee if t==s.access else 0
        month=t-s.access-s.duration-1
        increase=s.rise-s.recurring if 1<=month<=s.length else 0
        baseline=baseline*q+s.savings
        good=good*q+s.savings-charge+increase
        bad=bad*q+s.savings-charge
        human=human*q+(s.hours*s.hourly if t==s.access else 0)
    net=good*s.prob+bad*(1-s.prob)-baseline-human
    return ('TRAIN' if net>D('0.01') else 'KEEP'),net


def evaluator(s):
    """Discount expected incremental cash flows to time zero, no route logic."""
    if not (0<=s.access and s.access<s.expiry):
        return 'DEFER',None
    discount=(1+s.rate)**(-D(1)/D(12))
    pv=-(s.hours*s.hourly+s.fee)*discount**s.access
    for k in range(s.length):
        when=s.access+s.duration+2+k
        if when<=s.horizon:
            pv+=s.prob*(s.rise-s.recurring)*discount**when
    return ('TRAIN' if pv>D('0.01')*discount**s.horizon else 'KEEP'),pv/discount**s.horizon


def timeline(s):
    q=factor(s.rate)
    out={}
    for label,ok in [('success',1),('failure',0)]:
        cash=full=hit=None
        for t in range(s.access,1201):
            change=extra(s,t,ok,False)
            if cash is None and change>=0:
                cash=t
            if full is None and extra(s,t,ok,True)>=0:
                full=t
            if balance(t,s.c,s.savings,q)+change>=TARGET:
                hit=t
                break
        out[label]=dict(opportunity=0,access=s.access,skill=s.access+s.duration,
            income=s.access+s.duration+2 if ok else None,cash_recovery=cash,
            economic_recovery=full,target=hit)
    return out
