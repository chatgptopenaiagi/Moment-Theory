"""No extrapolation to human or commercial productivity."""
from .productivity import items, solve
from pathlib import Path
import json


def summarize(rows):
    assert [row['inputs'] for row in rows]==items(15500)
    for row in rows:
        c,i,b=row['inputs']
        assert row['timing']['cache_n']==0
        assert row['truth']==('LOSS' if c+i<b else 'OK')
        assert row['C']==solve(c,i,b) and row['E']==row['truth']
    times=[sum(r['ns'][i] for r in rows) for i in range(3)]
    result={'A':None,'B':None,'validation_ns':times[2],
            'model_tokens':sum(r['timing']['prompt_n']+r['timing']['predicted_n'] for r in rows)}
    for key,t in zip('CDE',[times[0],times[1],times[1]+times[2]]):
        correct=sum(r[key]==r['truth'] for r in rows)
        result[key]=dict(correct=correct,errors=len(rows)-correct,ns=t,
                         correct_per_second=correct*1e9/t)
    return result


if __name__=='__main__':
    rows=list(map(json.loads,Path(__file__).with_name('machine.jsonl').read_text().splitlines()))
    print(json.dumps(summarize(rows),indent=2))
