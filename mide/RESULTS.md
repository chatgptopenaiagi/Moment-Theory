# MIDE · Experimente simulate

Cost în credite. ∅ la indice înseamnă nedefinit. Rezervă în secunde.
Un raport parțial prezintă frontiera soluțiilor cunoscute.

| Caz | Verdict | Cost [limite] | Rezervă | S | Decalaj |
|---|---|---|---|---|---|
| [01-ready](reports/01-ready.json) | ACCESSIBLE | 0 | 9 | 9/10 | 0 |
| [02-ram](reports/02-ram.json) | INACCESSIBLE_IN_MODEL | 8 | 9 | 9/10 | 1 |
| [03-joint](reports/03-joint.json) | INACCESSIBLE_IN_MODEL | 11 | 9 | 9/10 | 1 |
| [04-disjoint](reports/04-disjoint.json) | INACCESSIBLE_IN_MODEL | 2 | -3 | 0 | 1 |
| [05-instant](reports/05-instant.json) | ACCESSIBLE | 0 | 0 | 0 | 0 |
| [06-choice](reports/06-choice.json) | INACCESSIBLE_IN_MODEL | 2 | 9 | 9/10 | 1 |
| [07-reuse](reports/07-reuse.json) | INACCESSIBLE_IN_MODEL | 3 | 9 | 9/10 | 1 |
| [08-erased](reports/08-erased.json) | INACCESSIBLE_IN_MODEL | +infinity | 9 | 9/10 | 0 |
| [09-cannot_execute](reports/09-cannot_execute.json) | INACCESSIBLE_IN_MODEL | 1 | 9 | 9/10 | 1 |
| [10-cannot_plan](reports/10-cannot_plan.json) | INACCESSIBLE_IN_MODEL | 1 | 9 | 9/10 | 1 |
| [11-budget](reports/11-budget.json) | UNKNOWN | [0, ∅] | 9 | 9/10 | ∅ |
| [12-forgery](reports/12-forgery.json) | ACCESSIBLE | 0 | 9 | 9/10 | 0 |
| [13-immutable](reports/13-immutable.json) | INACCESSIBLE_IN_MODEL | +infinity | 9 | 9/10 | 1 |
| [14-sequence](reports/14-sequence.json) | INACCESSIBLE_IN_MODEL | 3 | 9 | 9/10 | 1 |
| [15-scales-1_1000](reports/15-scales-1_1000.json) | ACCESSIBLE | 0 | 9/1000 | 9/10 | 0 |
| [15-scales-1](reports/15-scales-1.json) | ACCESSIBLE | 0 | 9 | 9/10 | 0 |
| [15-scales-31557600000000](reports/15-scales-31557600000000.json) | ACCESSIBLE | 0 | 284018400000000 | 9/10 | 0 |
| [16-resume](reports/16-resume.json) | INACCESSIBLE_IN_MODEL | 3 | 9 | 9/10 | 1 |
| [17-zero_reference](reports/17-zero_reference.json) | ACCESSIBLE | 0 | 0 | ∅ | 0 |
| [18-partial](reports/18-partial.json) | INACCESSIBLE_IN_MODEL | [2, 8] | 9 | 9/10 | ∅ |
| [19-missing_data](reports/19-missing_data.json) | UNKNOWN | [0, ∅] | 9 | 9/10 | ∅ |
| [20-inconsistent](reports/20-inconsistent.json) | UNKNOWN | [0, ∅] | ∅ | ∅ | ∅ |
| [21-no_resource](reports/21-no_resource.json) | INACCESSIBLE_IN_MODEL | 3 | ∅ | 0 | 1 |
| [22-late](reports/22-late.json) | INACCESSIBLE_IN_MODEL | 4 | -1 | 0 | 1 |
| [23-combined](reports/23-combined.json) | INACCESSIBLE_IN_MODEL | 11 | ∅ | 0 | 1 |

## 01-ready

[Model MIDE-10.0.1](models/01-ready.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 02-ram

[Model MIDE-10.0.1](models/02-ram.json) · VERIFIED_IN_MODEL

Obstacole detectate ['MEMORY_LIMIT']. Blocaje minimale [['ram']].

Intervenții optime cunoscute [['expand']]. Pareto [['expand']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 31/10000 expandări.

## 03-joint

[Model MIDE-10.0.1](models/03-joint.json) · VERIFIED_IN_MODEL

Obstacole detectate ['INFORMATION_DEFICIT', 'MEMORY_LIMIT', 'STRUCTURAL_CONSTRAINT']. Blocaje minimale [['input'], ['ram'], ['shared']].

Intervenții optime cunoscute [['copy', 'expand', 'mount']]. Pareto [['copy', 'expand', 'mount']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 39/10000 expandări.

## 04-disjoint

[Model MIDE-10.0.1](models/04-disjoint.json) · VERIFIED_IN_MODEL

Obstacole detectate ['SYNCHRONIZATION_FAILURE']. Blocaje minimale [['slot']].

Intervenții optime cunoscute [['reschedule']]. Pareto [['reschedule']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 38/10000 expandări.

## 05-instant

[Model MIDE-10.0.1](models/05-instant.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 06-choice

[Model MIDE-10.0.1](models/06-choice.json) · VERIFIED_IN_MODEL

Obstacole detectate ['MEMORY_LIMIT']. Blocaje minimale [['ram']].

Intervenții optime cunoscute [['tile']]. Pareto [['expand'], ['tile']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 31/10000 expandări.

## 07-reuse

[Model MIDE-10.0.1](models/07-reuse.json) · VERIFIED_IN_MODEL

Obstacole detectate ['RESOURCE_DEFICIT']. Blocaje minimale [['runtime']].

Intervenții optime cunoscute [['install']]. Pareto [['install']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 29/10000 expandări.

## 08-erased

[Model MIDE-10.0.1](models/08-erased.json) · VERIFIED_IN_MODEL

Obstacole detectate ['STRUCTURAL_CONSTRAINT', 'IRREVERSIBLE_TRANSITION']. Blocaje minimale [[]].

Intervenții optime cunoscute []. Pareto [].

Fără traseu certificat.

Buget consumat 19/10000 expandări.

## 09-cannot_execute

[Model MIDE-10.0.1](models/09-cannot_execute.json) · VERIFIED_IN_MODEL

Obstacole detectate ['EXECUTION_LIMIT']. Blocaje minimale [['cpu', 'gpu']].

Intervenții optime cunoscute [['enable_cpu']]. Pareto [['enable_cpu']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 71/10000 expandări.

## 10-cannot_plan

[Model MIDE-10.0.1](models/10-cannot_plan.json) · VERIFIED_IN_MODEL

Obstacole detectate ['KNOWLEDGE_DEFICIT']. Blocaje minimale [['recipe']].

Intervenții optime cunoscute [['learn']]. Pareto [['learn']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 24/10000 expandări.

## 11-budget

[Model MIDE-10.0.1](models/11-budget.json) · PARTIAL_OR_INCONCLUSIVE

Obstacole detectate ['COMPUTATIONAL_LIMIT']. Blocaje minimale [].

Intervenții optime cunoscute []. Pareto [].

Fără traseu certificat.

Buget consumat 1/1 expandări.

## 12-forgery

[Model MIDE-10.0.1](models/12-forgery.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 13-immutable

[Model MIDE-10.0.1](models/13-immutable.json) · VERIFIED_IN_MODEL

Obstacole detectate ['PHYSICAL_CONSTRAINT']. Blocaje minimale [['hardware']].

Intervenții optime cunoscute []. Pareto [].

Fără traseu certificat.

Buget consumat 32/10000 expandări.

## 14-sequence

[Model MIDE-10.0.1](models/14-sequence.json) · VERIFIED_IN_MODEL

Obstacole detectate ['RESOURCE_DEFICIT', 'STRUCTURAL_CONSTRAINT']. Blocaje minimale [['shared'], ['arch_lib', 'deb_lib']].

Intervenții optime cunoscute [['mount', 'install_arch']]. Pareto [['mount', 'install_arch']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 71/10000 expandări.

## 15-scales-1_1000

[Model MIDE-10.0.1](models/15-scales-1_1000.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 15-scales-1

[Model MIDE-10.0.1](models/15-scales-1.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 15-scales-31557600000000

[Model MIDE-10.0.1](models/15-scales-31557600000000.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 16-resume

[Model MIDE-10.0.1](models/16-resume.json) · VERIFIED_IN_MODEL

Obstacole detectate ['RESOURCE_DEFICIT']. Blocaje minimale [['checkpoint']].

Intervenții optime cunoscute [['restore_backup']]. Pareto [['restore_backup']].

interrupted → resume → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 6/10000 expandări.

## 17-zero_reference

[Model MIDE-10.0.1](models/17-zero_reference.json) · VERIFIED_IN_MODEL

Obstacole detectate []. Blocaje minimale [].

Intervenții optime cunoscute [[]]. Pareto [[]].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 20/10000 expandări.

## 18-partial

[Model MIDE-10.0.1](models/18-partial.json) · PARTIAL_OR_INCONCLUSIVE

Obstacole detectate ['UNKNOWN_OBSTACLE']. Blocaje minimale [].

Intervenții optime cunoscute [['expand']]. Pareto [['expand']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 32/32 expandări.

## 19-missing_data

[Model MIDE-10.0.1](models/19-missing_data.json) · PARTIAL_OR_INCONCLUSIVE

Obstacole detectate ['UNKNOWN_OBSTACLE']. Blocaje minimale [].

Intervenții optime cunoscute []. Pareto [].

Fără traseu certificat.

Buget consumat 0/10000 expandări.

## 20-inconsistent

[Model MIDE-10.0.1](models/20-inconsistent.json) · PARTIAL_OR_INCONCLUSIVE

Obstacole detectate ['MODEL_INCONSISTENCY']. Blocaje minimale [].

Intervenții optime cunoscute []. Pareto [].

Fără traseu certificat.

Buget consumat 0/10000 expandări.

## 21-no_resource

[Model MIDE-10.0.1](models/21-no_resource.json) · VERIFIED_IN_MODEL

Obstacole detectate ['RESOURCE_DEFICIT']. Blocaje minimale [['slot']].

Intervenții optime cunoscute [['supply']]. Pareto [['supply']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 38/10000 expandări.

## 22-late

[Model MIDE-10.0.1](models/22-late.json) · VERIFIED_IN_MODEL

Obstacole detectate ['TEMPORAL_CONSTRAINT']. Blocaje minimale [['slot']].

Intervenții optime cunoscute [['precompute']]. Pareto [['precompute']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 38/10000 expandări.

## 23-combined

[Model MIDE-10.0.1](models/23-combined.json) · VERIFIED_IN_MODEL

Obstacole detectate ['MEMORY_LIMIT', 'RESOURCE_DEFICIT']. Blocaje minimale [['ram'], ['slot']].

Intervenții optime cunoscute [['expand', 'supply']]. Pareto [['expand', 'supply']].

Termux → mount → scene → plan → arch → arch_bin → arch_ready → loaded → compatible → CPU → render → pixels → RENDER_IMAGE_WITH_BLENDER

Buget consumat 60/10000 expandări.
