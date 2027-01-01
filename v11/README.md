# Model Evolution and Diagnostic Economics · V11.0

Founder and Concept Originator — Mihai-Bogdan Simion · 1 January 2027 · Historical checkpoint

[Română](ro.md) · [English](en.md) · [Deutsch](de.md) · [MIDE-REAL-001](real/README.md) · [Mathematics F10–F12](../MATHEMATICAL_FOUNDATIONS.md)

## How to inspect a claim

The V10 tag v10.0-mide retains the fixed-graph prototype. The extension invokes its search and separately its independent walk/closure checker. Models are trusted inputs. A record includes the entire canonical model and version and can only be checked against that exact trusted snapshot. A new observation requires a new revision, even when the same graph would still admit the same witness. Commit history anchors the trusted files. Copying a record does not authorize changing the trusted model. Verification cannot authenticate observations or validate that the JSON models the device correctly.

From the project root with Python 3.11+:

```sh
python3 -m unittest v11.test_v11
python3 -IS v11/verify.py v11/device-models.json v11/device-records.json
python3 -IS v11/verify.py v11/synthetic-models.json v11/synthetic-records.json
python3 v11/real/summarize.py | diff -u v11/real/summary.json -
python3 v11/real/clock.py | diff -u v11/real/timing.json -
python3 -m v11.evolution
git diff --exit-code -- v11/*-models.json v11/*-records.json v11/*-history.json
```

The isolated verifier needs neither a model generator nor a language model. Replaying UNKNOWN checks abstention syntax only. The verdict vocabulary remains ACCESSIBLE, INACCESSIBLE_IN_MODEL and UNKNOWN. Metadata records epistemic or operational limitations. A closed set can prove a negative in a graph whose coverage is known to be incomplete. Candidate mechanisms and explicitly inconsistent inputs force abstention. Full snapshots store unknown extension costs as null. Measured bytes and seconds are separate. The ledger is a curated transcription of the experiment, not an autonomous mechanism discovery system.

## Evolution ledger

[Simulated](synthetic-history.json) and [observational](device-history.json) sequences are separate. S0 exhausts a node budget before reaching the end of an existing walk. S1 discovers it in the unchanged graph. S2 retracts an assumed key. S3 purchases the key under a simulated rule. S4 deletes a transition. S5 proposes an untested shortcut and S6–S7 exercise inconsistent and incomplete input. The latter cases are fault injections. Each transition is a directed edge with zero or more required flags. C records absent flags. The simulation metadata is specified by the fixture author.

V0 considers only the installed backend listing. V1 represents a candidate plugin. V2 adds the observed path constraint, V3 changes placement and confirms registration. The V3 graph intentionally lacks the final edge to generation. V4 admits this edge only after runtime evidence. In particular the V3 closure certifies incomplete representation, not that the phone cannot compute. The experiment tests only the instantiated mechanism.

|Limit|Operational distinction|
|---|---|
|Represented reality|Physical claims require observations, with hardware and runtime scope.|
|Observer|A rule can exist independently of whether the observer knows it.|
|Information|A missing probe may leave incompatible completions possible.|
|Model|An omitted operation cannot occur on a represented walk.|
|Computation|A budget can expire before an existing path is found.|
|Transformation|A legal repair can be unavailable in a smaller action catalog.|
|Discovery|No enumeration here covers mechanisms outside the proposed vocabulary.|

## Scorecard

|Indicator|Measurement and evidence boundary|
|---|---|
|TIME|Clock ledger for B. Matched gain unknown.|
|ENERGY|No suitable meter. UNKNOWN.|
|COST|Archive size recorded. No measured monetary difference.|
|ACCURACY|Fixture expectations only. No independent labels for general diagnostic accuracy.|
|EFFICIENCY|No local source build was required. Counterfactual interventions avoided remain unknown.|
|DISCOVERY|A compatible package and Android-readable placement were identified relative to the reported baseline. Prior human knowledge unmeasured.|
|RELIABILITY|Adversarial and exhaustive small cases test specific errors. Field error frequency unknown.|
|REPRODUCIBILITY|See repeated device runs and archived logs. One device and one short input.|
|MODELING_COST|Initial proxy and overhead included in B wall time. Exact labor unobserved.|
|REUSABILITY|Thresholds calculated for hypothetical workloads. No measured break-even point.|

## Next matched fixtures · prepared, not executed

Use two disposable variants per task, each with one seeded fault and an independent answer key. Randomize A/B within each pair and keep operators isolated. Same 60-minute cap, same tool access, stop at the first independently accepted outcome or cap. Report both capped time and unsuccessful attempts. Do not equate two timeouts to successful parity. Retain phase ledger, energy availability, monetary unit, actions attempted, blinded cause labels and exact version. Reuse only explicitly frozen setup between B trials.

|Task|Paired perturbations|Acceptance test|
|---|---|---|
|Android APK|Missing local SDK path in two sample projects|Clean debug build and manifest inspection|
|Dependencies|Two missing local wheel dependencies|Offline imports and smoke tests|
|Debian Blender|Two broken asset paths|Headless fixture render matching reference tolerance|
|Arch/Debian copy|Two private staging path mismatches|Byte comparison and source preserved|
|Interrupted job|Two missing checkpoint pointers|Resume and match uninterrupted output|
|GGUF tuning|Two batch limits on new prompts|Same token budget, no crash, agreed latency threshold|
|Software incompatibility|Two incompatible pinned local versions|Clean fixture tests and dependency check|

No medical, emergency or other critical applications are evaluated.

[Retrospective classifications](assessments.json) compare consecutive checked projections. Reproduce with `python3 -m v11.assess`. The label PREVIOUSLY_UNREPRESENTED_ROUTE indicates a changed representation. It cannot distinguish physical invention from discovery on its own. Run `python3 -m v11.real.review` to compare token counts and output strings. V11 cross-checks of the hypothetical break-even example are in crosscheck.sh, with the same dependencies as V10.
