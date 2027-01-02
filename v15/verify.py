from pathlib import Path
from .analysis import summarize
import json
base=Path(__file__).parent
s=json.loads((base/'summary.json').read_text())
assert s==summarize(list(map(json.loads,(base/'jobs.jsonl').read_text().splitlines())))
x=json.loads((base/'paths.json').read_text())
assert len(x['profiles'])==10
assert x['profiles']['stable']['paths'][0]['hit'] is None
assert any(p['hit'] for p in x['profiles']['stable']['paths'])
assert x['profiles']['stable']['windows'][0]!=x['profiles']['limited']['windows'][0]
assert len(x['monte']['rows'])==1000
assert sum(r['hit']!=None for r in x['monte']['rows'])==x['monte']['p']*1000
assert all(t['correct']==360 for t in s['matched'].values())
print('Raw tables and V15 contrasts verified')
