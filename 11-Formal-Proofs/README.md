# Formal Proofs

Lean 4.14.0 · preserve prefixes a walk, lost propagates unreachability, reserve checks signed integer algebra. The first two use no axioms. The third reports propext, Classical.choice and Quot.sound. No probability or physical claims are formalized.

## V10.0
MIDE.lean imports Mathlib.Logic.Basic. From the project root, with Lean 4.14.0 on PATH and a separate Mathlib v4.14.0 checkout at commit 4bbdccd9c5f862bf90ff12f0a9e2c8be032b9a84, run

```sh
proof="$PWD/11-Formal-Proofs/MIDE.lean"
(cd "$MATHLIB_DIR" && lake exe cache get Mathlib/Logic/Basic.lean && lake env lean "$proof")
```

Both exclude and complete report no axiom dependencies. They concern one arbitrary binary relation and one target. The Python checker, JSON encoding, cost optimization and physical correspondence remain outside these proofs.

## V11.0
Use the same v4.14.0 environment as V10 with proof="$PWD/11-Formal-Proofs/Evolution.lean". The symbols liftPath and preserveCut concern the same type of vertices. deletion uses a two-element carrier. strictGain compares natural-number times and uses truncated subtraction after multiplying. must_abstain assumes the same observation and excludes both unsound answers. finiteOpt requires a nonempty list of natural costs. No declaration equates a software observation with a physical law.

## V12.0
Repeat the V10 Mathlib procedure with proof="$PWD/11-Formal-Proofs/Evidence.lean". The lower projection lifts through monotone. The upper cut and upperExcludes use an explicit relation inclusion. The gap proof requires soundness for every intermediate relation including both extremes. No declarations assume that the device matches a graph.

## V13.0
Use the same Mathlib invocation with proof="$PWD/11-Formal-Proofs/Onset.lean". The kernel accepted 11 declarations. Axiom dependency output:

|Declarations|Reported dependencies|
|---|---|
|ordered, accessImpliesFeasible, temporary, soleLost, otherSurvives, independent|none|
|telescope|propext, Quot.sound|
|detectionBound, firstNat, openRay, gain|propext, Classical.choice, Quot.sound|

The open-ray statement assumes a total relation and an intermediate point between strictly ordered elements. It gives a greatest lower bound and rules out a minimum. The discrete theorem uses Nat. The order theorem assumes first occurrences and sound current evidence. The delay identity uses integers. The dependency lemmas capture logical necessity and disjunction, not a proof of the full revision algorithm. independent gives two Boolean pair counterexamples. gain compares integral aggregate costs, with summation done externally. For monotone graph evolution reuse Evolution.liftPath from V11. None verifies physical correspondence.
