"""Oracle J. No policy imports."""
def reference(bits,paths):
    available={i for i,value in enumerate(bits) if value}
    return int(any(set(p)<=available for p in paths))


def score(truth,pred,previous):
    return (int(pred==truth),int(pred is not None and pred!=truth),
            int(previous==(1-truth,pred) and pred==1-truth))


def cost(pred,truth,query):
    return 1+2*int(query is not None)+(1 if pred is None else 5*int(pred!=truth))
