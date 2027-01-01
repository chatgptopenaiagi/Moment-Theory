# MOMENT THEORY ♾
**Mathematical Theory of Conditional Possibility, Accessibility and Observer Limitations**

Founder and Concept Originator — Mihai-Bogdan Simion

Private research prototype 0.1.0 · [Română](docs/ro.md) · [Deutsch](docs/de.md) · [Original V9.0](01-Origins/V9.0.ro.txt)

Which target is unreachable, for whom, under which conditions and until when? For a 10 km trip at 40 km/h with 12 minutes of power, the shortfall is 2 km. Holding speed fixed, three extra minutes suffice. The model assumes independent parameters. [C5](COUNTEREXAMPLES.md) challenges that assumption.

Start with [foundations](MATHEMATICAL_FOUNDATIONS.md), [claim status](SCIENTIFIC_STATUS.md), [graph proof](03-Mathematics/README.md), [experiments](13-Experiments/README.md) and [open questions](OPEN_QUESTIONS.md). See [authorship](AUTHORS.md) and [literature](BIBLIOGRAPHY.md) for provenance.

## Reproduce from the repository root

Python 3.10+ standard library and Lean 4.14.0. Python and Lean run independently.

```sh
python3 -m unittest discover -s 10-Simulations -v
python3 10-Simulations/moment.py | diff -u 13-Experiments/results.json -
lean 11-Formal-Proofs/Moment.lean
```

An empty diff means the output matches. Lean prints axiom dependencies. Keep all material private pending explicit founder authorization.

## V10.0 · Experimental extension
[MIDE](mide/README.md) diagnoses conditional impossibility on a simulated 20-state graph. [Reports](mide/RESULTS.md) distinguish witnesses, invariant certificates and abstention. The V9.0 source and prototype remain independent of the extension. Run `python3 -m unittest mide.test_mide` from this directory. No REGENESIS integration or verified Blender deployment is implied.

## V11.0 · Model Evolution and Diagnostic Economics
[Experiment and reproducibility guide](v11/README.md) · [Română](v11/ro.md) · [English](v11/en.md) · [Deutsch](v11/de.md). Device evidence, synthetic revisions and economic projections have separate scopes. Historical V10 checkpoint is tagged v10.0-mide.
