"""Finite trace checks. None means unobserved, not false."""
def diagnose(f,a,k):
    if k=='expired':
        return 'stale'
    if k=='both':
        return 'conflict'
    if k=='yes' and a is False:
        return 'false confirmation'
    if f is True and a is False:
        return 'observer barrier'
    if a is True and k!='yes':
        return 'unconfirmed'
    return 'unknown' if a is None else 'other'


def windows(access,knowledge):
    if len(access)!=len(knowledge) or any(type(a)!=bool for a in access):
        raise ValueError('complete Boolean access required')
    result=[]
    for t,a in enumerate(access):
        if a and (t==0 or not access[t-1]):
            result.append(dict(start=t,end=None,delay=None))
        if not a and t and access[t-1]:
            result[-1]['end']=t
        if a and knowledge[t]=='yes' and result[-1]['delay'] is None:
            result[-1]['delay']=t-result[-1]['start']
    return result
