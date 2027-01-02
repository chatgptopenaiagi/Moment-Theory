import unittest as u
import ast,inspect
from . import policy
from .core import diagnose,windows
from .evaluator import evaluate,schedule,MODES,ARMS
from .neural import trials,LABELS
from .validate import verify
from .tasks import task


class Checks(u.TestCase):
    def test_schedule(self):
        plan=schedule()
        self.assertEqual(set(plan),{(s,a,m) for s in range(14000,14030) for a in ARMS for m in MODES})
        self.assertEqual(len(plan),len(set(plan)))
        self.assertEqual(plan,schedule())

    def test_interface(self):
        nodes=list(ast.walk(ast.parse(inspect.getsource(policy))))
        self.assertFalse(any(isinstance(x,ast.Import) for x in nodes))
        self.assertEqual([x.module for x in nodes if isinstance(x,ast.ImportFrom)],['itertools'])
        self.assertFalse({'open','eval','exec','__import__'} & {n.id for n in nodes if isinstance(n,ast.Name)})
        self.assertEqual(list(inspect.signature(policy.Agent.update).parameters),['self','t','retract','events'])

    def test_projection(self):
        for p in [[(0,4)],[(0,1,4),(2,3,4)]]:
            for v in policy.product((None,0,1),repeat=5):
                m={i:x for i,x in enumerate(v) if x is not None}
                self.assertEqual(len({policy.project(a,p,m) for a in ARMS}),1)

    def test_caps_and_reset(self):
        for a in ARMS:
            for m in MODES:
                key=(3,a,m)
                r=evaluate(*key)
                verify(key,r)
                if m!='time':
                    self.assertEqual([x[:8] for x in r['rows']],[x[:8] for x in evaluate(*key)['rows']])

    def test_tamper(self):
        key=(4,'B','0')
        r=evaluate(*key)
        with self.assertRaises(AssertionError):
            verify((5,'B','0'),r)
        r['rows'][0][4]^=1
        with self.assertRaises(AssertionError):
            verify(key,r)
        with self.assertRaises(AssertionError):
            verify(key,evaluate(4,'B','forced')|{'mode':'0'})

    def test_position(self):
        self.assertEqual(len(trials()),36)
        for g in (0,1):
            for i in range(3):
                self.assertEqual(sum(r['opts'][i]==LABELS[r['case']] for r in trials() if r['guided']==g),6)

    def test_categories(self):
        cases=[(True,False,'no'),(True,True,'unknown'),(True,False,'yes'),(True,None,'expired')]
        self.assertEqual([diagnose(*x) for x in cases],['observer barrier','unconfirmed','false confirmation','stale'])
        self.assertEqual(diagnose(True,True,'both'),'conflict')

    def test_episodes(self):
        self.assertEqual(windows([],[]),[])
        self.assertEqual([r['delay'] for r in windows([True,False,True,True],['no','yes','unknown','yes'])],[None,1])
        with self.assertRaises(ValueError):
            windows([None],['yes'])

    def test_chain(self):
        a=policy.Agent('H')
        a.update(0,[],[('root',1,1,2,None),('child',2,1,4,'root'),('alt',2,1,3,None)])
        self.assertEqual(a.update(1,['root'],[]),{2:1})
        self.assertEqual(a.update(3,[],[]),{})

    def test_graph_disagreement(self):
        import json
        from pathlib import Path
        import xml.etree.ElementTree as tree
        root=Path(__file__).resolve().parents[1]
        summary=json.loads((root/'v14/summary.json').read_text())
        expected=[summary['totals'][mode][arm]['correct'] for arm in ARMS for mode in ('forced','time')]
        for lang in ['en','ro','de']:
            svg=tree.parse(root/f'docs/assets/budget-{lang}.svg')
            bars=[2*float(b.get('width')) for b in svg.findall(".//{*}rect[@height='14']")]
            self.assertEqual(bars,expected)
            bars[0]+=1
            self.assertNotEqual(bars,expected)

    def test_duplicate_and_rotation(self):
        import json
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from .analyze import neural
        with TemporaryDirectory() as temp:
            path=Path(temp)/'fake.jsonl'
            rows=[row|dict(timing=dict(cache_n=0,prompt_n=1,predicted_n=1),ns=1,answer=row['opts'][0])
                  for row in trials()]
            path.write_text(''.join(json.dumps(r)+'\n' for r in rows))
            self.assertEqual(neural(path)[1]['positions'],[18,0,0])
            self.assertEqual(neural(path)[1]['correct'],6)
            rows[1]=rows[0]
            path.write_text(''.join(json.dumps(r)+'\n' for r in rows))
            with self.assertRaises(AssertionError):
                neural(path)
