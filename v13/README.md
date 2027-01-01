# V13.0 · Temporal Accessibility, Epistemic Transitions & Knowledge Revision

Founder and Concept Originator — Mihai-Bogdan Simion

[Foundations F15–17](../MATHEMATICAL_FOUNDATIONS.md) · [Academic brief](brief.pdf) · [Literature](LITERATURE.md) · [Română](ro.md) · [Deutsch](de.md) · [Protocol](PROTOCOL.md)

The mission attributes this intuition to the founder: “Impossibility is a mathematical moment, bordered by space and time, inside the macro, micro and quantum realms.” We treat it as a research hypothesis. A boundary describes changes of membership. It need not describe every inaccessible instant. No principle here promises eventual access.

## Architecture and evidence

- [Onset](../06-Time-and-Space/onset.py) treats bounded interval unions with exact rational endpoints and complete Boolean tick traces. Intervals from observations require assumptions. Missing information is rejected rather than converted to false. A receipt is attached to a specified episode. A new episode cannot validate an old proof automatically.
- [Revision](revision.py) recomputes finite signed Horn consequences from live, scoped observations. Within the current scope, evidence IDs identify assumptions as well as observations. Rules are alternatives; each body is conjunctive. Inclusion-minimal support sets are retained by least fixed point. A cycle cannot justify itself. The raw conflict pass suppresses downstream uses of contested premises. This conservative policy can suppress valid conclusions when conflicts are themselves derived. It does not implement unrestricted nonmonotonic logic. Each snapshot retains revoked input, alternatives, conditions, changed and lost supports, and propositions requiring investigation. Decision eligibility requires uncontested access. This demo uses logical certificate dependencies. V10–V12 check executable path certificates separately.
- [Evidence history](examples.json) records A as UNKNOWN, CONFIRMED_TRUE, CONFIRMED_TRUE, STALE, CONFIRMED_TRUE, CONFIRMED_FALSE, UNKNOWN, CONFLICTING_EVIDENCE. Withdrawing the package assumption at tick 2 leaves the backup support. Its expiration at tick 3 removes the last proof. The direct negative at tick 5 coincides with withdrawing the positive. A negative withdrawal at 6 leaves no evidence. This trace does not assert any physical change.
- [Models](models.py) keeps unobserved truth as null. The model prediction, evidence registry and evaluator-only V matrix are distinct. A transport slot [2,8] permits duration-three starts 2 through 5. A three-step controller with two units of fuel and mandatory loss at step two cannot reach position two. Enumeration tests all eight input sequences. The independent fair trials are a stipulated probability model.
- [Pilot](pilot.py) maps projection results to ACCESSIBLE_IN_MODEL, INACCESSIBLE_IN_MODEL or UNDETERMINED_IN_MODEL. The benchmark verdict is about the evidence projection, never a physical exclusion. [Policies](policies.py) and the broader dependency registry share the same finite support calculation, not identical data structures. A–H differ in memory and probe rules. The full conflict engine is tested separately. V12 selection remains available. F prefers probes leaving fewer ambiguous branches, without assigning outcome probabilities. E minimizes worst remaining ambiguity. Equal scores use the first offered index.

## Exploratory outcome

The predeclared comparator was B. Each arm had ten six-tick jobs with 27 accessible and 33 inaccessible ticks. Each had nine new accessibility episodes and nine losses after the initial tick. Zero delay means confirmation within the same simulated tick, not instantaneous computation.

|Arm|Correct /60|False + /33|False − /27|Reuse|Reads|Attempts|Justified / abstained|Misses /9|Penalized delay|Total ms|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|A current only|12|0|0|0|19|6|10/48|6|1.333|1.342|
|B journal|41|8|5|8|3|30|6/6|3|0.556|1.092|
|C restricted ATMS-style|50|0|0|0|19|25|10/10|0|0.111|1.440|
|D sequential elimination|50|0|0|0|19|25|10/10|0|0.111|1.687|
|E one-step minimax|51|0|0|0|19|26|9/9|0|0|1.810|
|F MIDE|51|0|0|0|19|26|9/9|0|0|2.847|
|G F without expiry|41|8|5|8|3|30|6/6|3|0.556|2.394|
|H F without alternative positive route|45|0|0|0|19|20|9/15|1|0.333|2.688|

No policy read after the evaluator already had a decisive live proof. The denominator for justified abstention uses all abstentions. Correct ticks require an actual matching assertion. An abstention can be prudent yet unresolved. The restricted journal ignores expiry by construction. C computes minimal supports on one Boolean formula with one active sign per bit. D and E enumerate eight possible worlds, without probabilistic belief updates. These policies cannot establish results for all ATMS, diagnosis or uncertainty planning implementations.

H1–H4 meet the directional criteria against B only on this simulator. H1 uses delay plus missed-window penalty. Both observed-lag medians are zero, but B missed three openings. B detected 10/18 changes, F 18/18. B withdrew 2/7 previously asserted positives during the corresponding loss episodes and F 9/9. Both withdrawal medians among observed withdrawals were zero. H2 reuse fell from 8 to 0. H3 unnecessary attempts fell from 8 to 0. H4 rose from 41 to 51 correct ticks. H5 fails the operational screen because F used more reads and machine time. Full H5 is unknown. Timing includes common evaluator work, setup, simulated intervention and validation; wall time is too short for stable hardware conclusions. Revision cost and setup are nested, never added twice. No energy meter or complete human labor costs.

[Scores](scores.json) retain distributions, individual delays, censored nulls and population standard deviations. Paired 95% percentile bootstrap intervals resample ten jobs 4,000 times (seed 1313). F minus B correct rate +16.7 percentage points [5.0,28.3], reuse per tick −13.3 points [−23.3,−5.0], penalized delay −0.556 ticks [−0.889,0]. Fixtures are not random population draws. No significance or generalization claim.

## Neural readout

Same local Qwen2.5-0.5B-Instruct and launch settings as [V12](../v12/README.md). The hidden states and key are absent from model requests. The one-letter completion sees only the recommendation and randomized action mapping. The evaluator and policy are separate Python interfaces with a common process for symbolic simulation. This is not OS isolation. The inference process has no agent tools. Each arm had 20 outputs in two position blocks, 5/20 correct relative to simulated truth. Agreement with advice was 6/20 in B and G, 5/20 otherwise. The first letter occurred 152/160 times, the third 8/160. Rotating the mapping changed 72/80 actions. Total 6,296 tokens and 170.70 seconds of calls including transport. An overlapping formal check and device load may affect timings. No observed neural advantage. The readout does not feed back into the 480 symbolic ticks.

## Reproduction

From the root, Python 3.11+ with the standard library:

```sh
python3 -m unittest discover -s 06-Time-and-Space
python3 -m unittest v13.test_temporal
python3 -IS v13/validate.py
python3 -m v13.metrics
python3 -m v13.models
git diff --exit-code -- v13/scores.json v13/examples.json
```

[Raw symbolic](symbolic.jsonl) · [Raw neural](readout.jsonl) · [Evaluator key](key.json). The independent validator checks the key, event stream, readings, main classification counts, answer mapping and cache resets. It cannot prove absence of leaks or semantic soundness in general. For fresh timings use a disposable checkout without the two raw output files. Run python3 -m v13.pilot, then python3 -m v13.readout followed by the V12 Unix socket path. The raw writers refuse to overwrite files. Rerun metrics afterward. The 160 calls use seed 42, randomized task orders 13002 and 13003 and rotations of the seeded per-task shuffle. Stop the temporary server afterward. Shell arithmetic checks use the dependencies from V11.

## Physical limits

A quantum application would have to specify physical preparation, state (for example a density operator), time evolution, admissible operations, observer information, measurement and an actual recorded outcome separately. For a declared measurement an outcome probability is a model prediction, not an observed event. A positive probability below one is not a guarantee. See [MIT introductory quantum mechanics](https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/0456d26b0767e6aab3bace1e6f86d78b_MIT22_02S12_lec_ch2.pdf). No microscopic or quantum experiment was conducted.

## Recovery record
At restart, the Git tip was 2efe6d6. The uncommitted work and complete raw outputs were captured in c3b444f. Run `sha256sum -c v13/recovered.sha256` before replay. These digests date from recovery. They establish subsequent byte identity, not independent authentication before the interruption. The stored scores were recalculated from logs in memory. No new model calls were made to recover this trial. The two-page English brief is generated by brief.py with ReportLab 5.2.0 in invariant mode, which gives synthetic constant PDF metadata dates. The scientific date is printed on each page.
