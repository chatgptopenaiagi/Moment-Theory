# MIDE · Mathematical Impossibility Diagnostic Engine

Experimental extension of MOMENT THEORY V10.0. Founder and Concept Originator — Mihai-Bogdan Simion. Private. [Results in Romanian](RESULTS.md) · [Formal scope](../11-Formal-Proofs/README.md) · [Prior art](../BIBLIOGRAPHY.md)

## Reproduction

From the repository root, Python 3.10+ standard library.

```sh
python3 -m unittest mide.test_mide
python3 -m mide.run
python3 -I -S mide/check.py mide/models/06-choice.json mide/reports/06-choice.json
git diff --exit-code -- mide/models mide/reports mide/RESULTS.md
```

Run tests before regeneration. The runner overwrites only its generated case files and Markdown summary. To analyze a trusted custom fixture in memory:

```python
from mide.lab import scenario
from mide.run import produce
m = scenario(6)
m["id"] = "custom"
m["budget"] = 12
print(produce(m)["cost"])
```

Optional cross-checks use `PYTHON=/path/to/python-with-sympy sh mide/crosscheck.sh` with gp, octave and maxima on PATH. SymPy checks the isolated intersection and scale identity, PARI/GP the large rational instance, Octave the numerical ratios and scalar minimum, Maxima the symbolic identity. These checks cover selected arithmetic only.

## Model contract · MIDE-10.0.1

The trusted JSON model fixes the graph, goal, catalog, initial state and clock. Each ordered edge [source, destination, requirements] represents one transformation. Zero-based indices are local to this exact file. The initial configuration satisfies every guard except missing flags and any unavailable slot. Termux, arch and deb represent simulated Termux, Arch Linux and Debian. A single image job occupies the declared duration. Other steps represent logical dependencies with no additional elapsed time. The clock tests a whole uninterrupted job. Recovery uses an assumed available backup and a fresh full job. No real render, hardware probe or Blender capability is inferred.

The slot guard encodes existence of a joint start. A grant of slot is a contractual schedule change. In 04 move R to [0,12], in 21 and 23 supply R over [0,12], in 22 precompute to reduce latency to 1. These yield valid starts with the other gates fixed. Timing fields describe the original configuration. Other grants permanently enable guards. The tile option models a hypothetical reduction in memory requirements. Costs are synthetic nonnegative integer vectors, installation occurs before the horizon. Action names are nonempty, prerequisites refer to actions in an acyclic catalog. Each subset is used at most once in a topological order. Models must be reviewed before use. This prototype assumes well-formed finite inputs and supports an explicit incomplete-data flag and reversed finite intervals as diagnostic cases.

## Certificates and trust boundary

ACCESSIBLE supplies a walk of enabled edges from start to goal. The empty walk is legal at the goal. INACCESSIBLE_IN_MODEL supplies a closed set containing start and excluding goal. UNKNOWN has no proof. The global expansion budget counts dequeued vertices across searches, including diagnostic queries. It is neither a memory cap nor a timeout for Python or for enumeration. Missing facts must be marked incomplete. A process killed externally produces no verdict.

The standalone standard-library checker reads a separately trusted model and an untrusted report. It replays walks, checks all outgoing edges of invariant states, recomputes timing and catalog coverage, bounds and Pareto vectors, and checks completed diagnoses by fixed-point closure on all guard masks. A reported UNKNOWN is an abstention. Acceptance does not establish resource exhaustion, validate narrative metadata or authenticate the supplied model. Output CONSISTENT leaves incomplete work open. Inspect complete and diagnosis_complete separately. A null bound means no such bound was established. The standalone verifier requires no AI, solver package or subprocess.

## Reading the experiments

- [04](reports/04-disjoint.json) and [05](reports/05-instant.json) separate disjoint windows from a feasible singleton. [21](reports/21-no_resource.json) has no R availability. [23](reports/23-combined.json) also lacks RAM.
- [06](reports/06-choice.json) compares the stipulated baseline expand (8 credits) to tile (2). Tile costs 7 versus 1 joule and 4 versus 1 setup seconds. Neither dominates. Replace is dominated. With reuse disabled via analyze(scenario(6), False), 182 vertices were expanded versus 31 with caching. This measures deterministic work on one fixture.
- [07](reports/07-reuse.json) charges 3 once for a runtime used twice on the witness. Per-use charging at 3 would cost 6. [14](reports/14-sequence.json) first mounts shared storage, then installs one library. The mount-only invariant records the intermediate reachable space.
- [08](reports/08-erased.json) certifies a prior route and a post-move trap. [13](reports/13-immutable.json) has a hypothetical hardware relaxation outside the catalog. Infinity is scoped to that catalog.
- [18](reports/18-partial.json) has a certified baseline cut and only bounds for optimization. [11](reports/11-budget.json), [19](reports/19-missing_data.json) and [20](reports/20-inconsistent.json) abstain for different reasons.

Discovering a witness or revealing an existing recipe can change observer access without changing physical edges. Installing hardware or changing the schedule changes enabled transitions. Proposed changes to the underlying edge list require a new reviewed model version. No generated suggestion is ingested.

## Quarantined exploration

Local Qwen3-4B-Q4_K_M, temperature 0, was asked for a recovery proposal after interrupted rendering. It suggested resuming at the last saved frame using an alleged Blender setting. Its existence and applicability to a single unfinished image are unverified. The proposal was excluded. The abstract checkpoint guard in case 16 is an independent simulation assumption.
