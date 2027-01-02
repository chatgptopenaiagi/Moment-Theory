"""Generate the offline comparison table from validated counts."""
import json
from pathlib import Path

counts = json.loads(Path(__file__).with_name('counts.json').read_text())
print('const comparisons = ' + json.dumps({
    key: {arm: [r['correct'], r['abstain'], r['reads']] for arm, r in row.items()}
    for key, row in counts.items()
}, indent=None).replace('}, "', '},\n  "'))
