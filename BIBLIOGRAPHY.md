# Initial literature comparison

Scope: abstracts and bibliographic records, no systematic review.

- L. P. Kaelbling, M. L. Littman, A. R. Cassandra (1998), [Planning and acting in partially observable stochastic domains](https://doi.org/10.1016/S0004-3702(98)00023-X). Partial observation and policy optimization already belong to POMDP research. Experiment 5 isolates one decision with deterministic policies. It does not solve general sequential control.
- A. Casteigts et al., [Time-Varying Graphs and Dynamic Networks](https://arxiv.org/abs/1012.0009). Temporal network models already distinguish time-dependent connectivity. Experiment 3 enumerates starts for one operation. G1 uses a fixed graph and does not establish snapshot connectivity over time.

Path prefixing, supremum bounds and the boundary operation are standard mathematical machinery. Compare viability kernels, temporal logic, bounded controllers and scheduling slack before assessing any proposed contribution.

## V10.0 · Comparative matrix

Targeted comparison using publisher records, abstracts and selected passages. No systematic priority review. The first two rows are particularly relevant to interpreting a diagnosis.

|Verified record|Established idea|Relation and boundary of MIDE|
|---|---|---|
|R. Reiter, [A theory of diagnosis from first principles](https://www.sciencedirect.com/science/article/pii/0004370287900622), 1987|Model-based diagnosis of discrepancies under component assumptions|Related minimal explanations. A blocked target alone supplies no evidence of physical malfunction.|
|M. Göbelbecker, T. Keller, P. Eyerich, M. Brenner, B. Nebel, [Coming Up with Good Excuses: What to Do When No Plan Can be Found](https://ojs.aaai.org/index.php/ICAPS/article/download/13421/13270/16939), ICAPS 2010|Automated planning and changes making a failed planning task solvable|Direct precedent for seeking changes restoring a plan. MIDE restricts edits to a priced catalog and checks finite witnesses.|
|J. Marques-Silva and M. Janota, [Computing Minimal Sets on Propositional Formulae I](https://arxiv.org/abs/1402.3011)|MUS, MCS and minimal-set problems|Encode a path of at most n−1 edges with padding as hard constraints and disabled flags as soft clauses. F9 blockers and relaxations then coincide with relative MUS and MCS respectively, assuming satisfiable hard constraints. SAT or SMT could encode the finite arithmetic. No solver backend is claimed.|
|[Decentralized Multi-agent Plan Repair in Dynamic Environments](https://arxiv.org/abs/1202.2773)|Repair of executed plans|A new route from an interrupted state omits coordination and preservation of a joint plan.|
|[Counterfactual Explanations without Opening the Black Box](https://arxiv.org/abs/1711.00399)|Changes yielding a desired decision|Similar optimization objective, explicit graph feasibility here.|
|[Property Directed Reachability with Extended Resolution](https://arxiv.org/abs/2505.18998)|Safety via inductive invariants|Same proof principle. Explicit closure replaces symbolic invariant discovery in these small graphs.|
|[Viability Theory](https://link.springer.com/book/10.1007/978-0-8176-4910-4)|Constrained evolution|Reaching one target does not ensure indefinite viability.|
|[Analyzing collective accessibility using average space-time prisms](https://www.sciencedirect.com/science/article/pii/S1361920918310630)|Time geography and feasible space-time paths|One-dimensional availability intersection omits geographic trajectories.|
|[Synthesis of Coordination Programs from Linear Temporal Specifications](https://dl.acm.org/doi/10.1145/3371122)|Temporal logic and coordination|The finite walk query corresponds to existential eventuality EF goal under branching-time semantics with deadlock stuttering. No general synthesis is performed.|
|[Human Decision-Making under Limited Time](https://arxiv.org/abs/1610.01698)|Resource-bounded reasoning|A search cutoff models computational access. It does not model human behavior.|
|MIT [Dynamic Programming and Stochastic Control](https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/)|Sequential decisions under uncertainty|Binary F9 values form a deterministic special case. Stochastic transition estimation remains open.|

Known ingredients include reachability, minimal corrections, Pareto filtering and scheduling. The combination of replayable certificates, synchronized opportunities and typed resource changes is an engineering synthesis. A research candidate is whether joint reporting reduces false diagnoses under partial budgets. No novelty or empirical superiority has been established.

## V11.0 · Additional targeted comparison

Publisher pages, abstracts and engineering documentation. Earlier planning, counterfactual, plan repair and diagnosis comparisons still apply.

|Source|Relation to the extension|
|---|---|
|[Logic of Belief Revision](https://plato.stanford.edu/entries/logic-belief-revision/)|Revision can retract beliefs. A graph diff records the result but supplies no AGM selection rule.|
|[Learning Action Models from Disordered and Noisy Plan Traces](https://arxiv.org/abs/1908.09800)|Learning operational rules from traces is established work. Here revisions are explicit and manually reviewed.|
|[Active Learning: Problem Settings and Recent Developments](https://arxiv.org/abs/2012.04225)|The cost of selecting observations matters. Ordinal probes do not implement statistical active learning.|
|[Efficient Estimation of the Value of Information in Monte Carlo Models](https://arxiv.org/abs/1302.6794)|Decision value depends on the change in expected outcome. No prior distribution or expected utility was estimated for the phone.|
|[MIT, Amortized analysis](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2012/resources/mit6_046js12_lec11/)|Aggregate sequence cost is familiar. F12 is deterministic accounting, separate from V10 search complexity.|
|[NIST, What is experimental design?](https://itl.nist.gov/div898/handbook/pri/section1/pri11.htm)|Controlled changes and measured responses motivate separating backend trials from method comparisons.|
|[ALF: An Active Learning Framework for Scientific Discovery](https://arxiv.org/abs/2609.31197)|Candidate selection and costly validation are related. A proposed mechanism here is manually gated.|
|[HM Treasury, The Green Book](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026)|Comparative costs, benefits and risks matter. This short technical pilot has no societal valuation or long-term discount model.|
|[llama.cpp build documentation](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)|Vulkan source-build alternative. Local Termux package metadata and runtime logs take precedence for this build.|

Known results include relation inclusion, accounting identities and cost thresholds. Version-bound replay with staged device evidence is a project design choice. Its value for reducing false diagnoses remains a testable question. No priority claim.

## V12.0 · Evidence and experiment selection

|Reference|Relationship and limits|
|---|---|
|P. Cousot and R. Cousot, [Abstract Interpretation](https://www.di.ens.fr/~cousot/publications.www/CousotCousot-POPL-77-ACM-p238--252-1977.pdf), POPL 1977|Conservative approximation and reachability predate this work. V12 assumes coverage, without a sound abstraction construction from physical semantics.|
|[Complexity Results in Epistemic Planning](https://ijcai.org/proceedings/2015/395), IJCAI 2015|Planning over knowledge and observations is established. A tagged finite graph does not implement general dynamic epistemic logic.|
|[Variational Bayesian Optimal Experimental Design](https://arxiv.org/abs/1903.05480)|Expected information gain is an established objective. Small enumerated partitions suffice here. The phone trial has no estimated prior.|

See the earlier entries for Reiter on diagnosis, Göbelbecker et al. on planning changes, reachability and inductive invariants, active learning and value of information. Choosing a test, selecting a repair and proving a negative answer are different decisions. The empirical question is whether an agent can use these distinctions reliably. No claim of mathematical priority.

## V13.0
See the [comparative review](v13/LITERATURE.md), including original papers on truth maintenance, diagnosis, revision, Event Calculus, online route discovery and the separate novelty classification.

## V14 · [Comparative matrix](v14/PRIOR.md)

## V15 · [Economic literature and comparison matrix](v15/PRIOR.md)
