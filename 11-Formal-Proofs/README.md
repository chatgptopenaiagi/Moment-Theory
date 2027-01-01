# Formal Proofs

Lean 4.14.0 · preserve prefixes a walk, lost propagates unreachability, reserve checks signed integer algebra. The first two use no axioms. The third reports propext, Classical.choice and Quot.sound. No probability or physical claims are formalized.

## V10.0
MIDE.lean imports Mathlib.Logic.Basic. From the project root, with Lean 4.14.0 on PATH and a separate Mathlib v4.14.0 checkout at commit 4bbdccd9c5f862bf90ff12f0a9e2c8be032b9a84, run

```sh
proof="$PWD/11-Formal-Proofs/MIDE.lean"
(cd "$MATHLIB_DIR" && lake exe cache get Mathlib/Logic/Basic.lean && lake env lean "$proof")
```

Both exclude and complete report no axiom dependencies. They concern one arbitrary binary relation and one target. The Python checker, JSON encoding, cost optimization and physical correspondence remain outside these proofs.
