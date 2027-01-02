![Moment Theory](docs/assets/banner.svg)

# MOMENT THEORY · V15.0

Founder and Concept Originator — Mihai-Bogdan Simion

**When does a goal become accessible, to whom, and when does the evidence catch up?**

We study how time, resources and knowledge open or close paths to a goal. MIDE is the experimental laboratory of Moment Theory.

[English](README.md) · [Română](README.ro.md) · [Deutsch](README.de.md) · [Website](https://chatgptopenaiagi.github.io/Moment-Theory/index.html) · [PDF](v14/brief.pdf) · [V14.0](v14/README.md)

## V15 · Economic accessibility

A simple expiry journal matched MIDE on all 360 gate decisions and used the same 85 optional reads. The journal was faster with matched evidence. Explore hypothetical wealth trajectories, liquidity constraints and uncertainty offline. No financial advice.

Follow-up with incomplete information. MIDE and dynamic programming each certified 1496 of 1824 cases with 1386 reads. Open docs/lab/index.html in a downloaded copy.

[Economic Accessibility Lab](docs/lab/index.html) · [V15 · 1824](v15/frontier/README.md) · [V15 · PDF](v15/brief.pdf) · [V15](v15/README.md) · [MICRO · NO-GO](micro/README.md) · [V14 · Audit](gate14/README.md)

## V14 · Which budget matters?

With exactly ten reads per task, MIDE scored 198/720 against 147/720 for an expiry-aware journal. With 5 ms per task, Lite led MIDE 334 to 279. MIDE left 212 ticks unfinished. The ranking depends on the constraint.

Claude’s critique of V13 prompted a matched-use control. The old journal used 3 reads against 19 for MIDE. V14 tests 30 new tasks in 11 regimes. J is the evaluator’s truth reference. The chart compares correct assertions, with errors and abstentions both scoring zero.

[V14 · PDF](v14/brief.pdf) · [H14.1–6](v14/PROTOCOL.md) · [A–J](v14/METHOD.md) · [V13 → V14](v14/RECOVERY.md)

![Correct assertions / 720 · A–I · 10 / 5 ms](docs/assets/budget-en.svg)

## What survived the controls?

Mean differences per task with descriptive paired 95% bootstrap intervals. H14.1 expiry avoided 4.23 [3.90, 4.53] wrong carryovers. H14.2 MIDE gained 1.70 [1.33, 2.07] correct assertions over B. H14.3 against C on six conflict tasks was inconclusive, 0 [−0.50, 0.50]. H14.4 distinguishes four evidence states by construction.

H14.5 Qwen3-4B scored 11/18 with correct advice and 8/18 unaided. Both were stable in 5/6 triples. Just three semantic cases, a different model from V13 and no competing adviser. H14.6 saved 2.40 [1.67, 3.07] synthetic units per task. Human savings remain unknown.

At a cap of ten, A achieved 424 correct with 256 errors. H achieved 221 with four errors. Counting only hits can favor stale guesses. No general superiority follows. See the formal scope, eight Lean proof checks and counterexamples below.

[Results](v14/RESULTS.md) · [JSON](v14/summary.json) · [JSONL · 2970](v14/jobs.jsonl) · [JSONL · 36](v14/neural.jsonl) · [F · A · K](v14/MATH.md) · [Lean](v14/Windows.lean) · [Reproduction](v14/README.md) · [Literature](v14/PRIOR.md) · [License options](v14/LICENSING.md)

## Origins

> “Impossibility is a mathematical moment, bordered by space and time, inside the macro, micro and quantum realms.”

The founder’s philosophical hypothesis motivates a testable question. Does an opening coincide with its discovery? A vehicle at 40 km/h travels 8 km in 12 minutes. A 10 km goal requires 15 minutes at that speed, assuming independent battery duration.

[V9.0 · Mihai-Bogdan Simion](01-Origins/V9.0.ro.txt) · [Founder · Fondator · Gründer](AUTHORS.md)

## Mathematics of access and loss

For goal E and observer O, the access window contains all times when O can achieve E. Its boundary marks the temporal frontier. The threshold is the infimum.

$$W_A(E,O)=\{t\ge t_0:A(E,O,t)=1\},\qquad t^*=\inf W_A(E,O)$$

For (2, 5] the threshold 2 is never attained. A single instant can be accessible with zero duration. In the discrete example, evidence received at 5 belongs to the missed first episode. The second opening at 5 is confirmed at 6.

[F15–17](MATHEMATICAL_FOUNDATIONS.md) · [Python](06-Time-and-Space/onset.py) · [JSON](06-Time-and-Space/examples.json)

![Access, loss and delayed confirmation](docs/assets/windows-en.svg)

## Observer and model

Feasibility F, observer access A and utility U each have separate evidence. A reference path through x can exist while the observer lacks the last transition. In a fixed graph, a path proves access. A closed set containing the start and excluding every goal proves inaccessibility in that model.

![O stops at x while L permits E](docs/assets/frontier-en.svg)

## Knowledge revision

Track real feasibility tᵣ, access tₐ and current confirmation tₖ separately. Measure tₖ − tₐ only within one episode. At tick 2 a backup proof survives withdrawal. At 3 it expires. The verdict becomes STALE without establishing a physical change.

[Python](v13/revision.py) · [JSON](v13/examples.json)

![Live supports by tick, 0 → 2 → 1 → 0](docs/assets/revision-en.svg)

## V13 · Experimental laboratory

**V13 · 67/67 tests · 26 Lean declarations · 480 symbolic decisions · 160 neural responses**

Eight policies each faced ten six-step tasks. A correct assertion earns one point. Abstentions earn none. Separately, Qwen2.5-0.5B-Instruct received advice and randomized answer positions. Its choices never controlled the simulator.

[Protocol](v13/PROTOCOL.md) · [A–H](v13/policies.py) · [JSONL · 480](v13/symbolic.jsonl) · [JSONL · 160](v13/readout.jsonl)

![Symbolic and neural experiments](docs/assets/architecture-en.svg)

## Results · V13.0

MIDE and one-step minimax tied at 51/60 with 19 reads each. MIDE took more total machine time. The measurements cannot isolate a verification surcharge. The short timings include evaluator work.

![Correct decisions out of 60 by policy](docs/assets/pilot-en.svg)

Policy | Correct /60 | Reads | Reuse | ms
--- | ---: | ---: | ---: | ---:
A · Current only | 12 | 19 | 0 | 1.342
B · Journal | 41 | 3 | 8 | 1.092
C · ATMS-style | 50 | 19 | 0 | 1.440
D · Sequential | 50 | 19 | 0 | 1.687
E · Minimax | 51 | 19 | 0 | 1.810
F · MIDE | 51 | 19 | 0 | 2.847
G · No expiry | 41 | 3 | 8 | 2.394
H · No alternative | 45 | 19 | 0 | 2.688

Against journal B, which ignores expiry, F missed 0 versus 3 of 9 openings. Median observed delay was zero for both. Reuse of invalid conclusions and wasted attempts each fell from 8 to 0. Accuracy rose by 16.7 percentage points (paired 95% bootstrap interval 5.0–28.3 across ten jobs). C is a restricted ATMS-style policy. G and H remove expiry and the alternative route respectively.

Neural result · Every arm scored 5/20. The first letter appeared 152/160 times. Rotating the mapping changed 72/80 actions. Strong position bias limits interpretation. No neural advantage was observed.

[JSON](v13/scores.json) · [V13.0](v13/README.md)

## V13 · Evidence and limits

**IMPLEMENTED** — Temporal windows and evidence revision

**FORMALLY VERIFIED** — 26 Lean declarations across versions, including 11 in V13. Scope includes discrete onset and support alternatives.

**EXPERIMENTALLY SUPPORTED** — H1–H4 directionally against B in simulation only. H1 penalizes missed openings.

**EXPERIMENTALLY REJECTED** — H5 operational criterion. F used more reads and time than B.

**HYPOTHETICAL** — Universal or quantum interpretation

**UNKNOWN** — Full economic gain, energy, general superiority and originality

**NOT EXECUTED** — Autonomous neural control in this pilot

[Lean 4](11-Formal-Proofs/README.md) · [Lean · log](v13/lean-check.txt) · [Registry](SCIENTIFIC_STATUS.md) · [Counterexamples](COUNTEREXAMPLES.md)

## Research history

V9 is the earliest source preserved here. V10 introduced the Mathematical Impossibility Diagnostic Engine (MIDE). V11 tracks model revisions and costs. V12 separates confirmed and plausible paths. V13 ties evidence to episodes.

[V9](01-Origins/V9.0.ro.txt) · [V10](mide/RESULTS.md) · [V11](v11/README.md) · [V12](v12/RESULTS.md) · [V13](v13/README.md) · [V14](v14/README.md) · [V15](v15/README.md) · [Git](CHANGELOG.md)

![V9 → V13](docs/assets/history-en.svg)

## Reproduce and challenge

Run from the repository root with Python 3.11+. The validator checks stored results offline. See the guide for all 67 tests and Lean 4.14.0 with Mathlib. Next, test stronger comparators and measure the cost of maintaining evidence.

[V14 · reproduction](v14/README.md)

~~~sh
sha256sum -c v13/recovered.sha256
python3 -IS v13/validate.py
~~~

[Reproduction](REPRODUCIBILITY.md) · [Roadmap](RESEARCH_ROADMAP.md) · [Questions](OPEN_QUESTIONS.md)

## Publications and contributions

Cite Mihai-Bogdan Simion, Moment Theory V15.0, repository URL and exact commit. Submit a minimal counterexample with assumptions and reproducible steps. No license has been selected.

[PDF · V13](v13/brief.pdf) · [CITATION.cff](CITATION.cff) · [Contribute](CONTRIBUTING.md) · [Literature](v13/LITERATURE.md) · [Bibliography](BIBLIOGRAPHY.md)
