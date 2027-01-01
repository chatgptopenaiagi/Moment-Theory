# Temporal accessibility in context

Targeted review of original records, abstracts, selected papers and teaching material. [Prior matrix](../BIBLIOGRAPHY.md) covers the V10–12 precedents. No systematic priority search. An engineering limitation of a restricted arm here is not a limitation of the full published method.

## Diagnosis and revision

Johan de Kleer's [An assumption-based TMS](https://www.sciencedirect.com/science/article/pii/0004370286900809) and [Problem solving with the ATMS](https://www.sciencedirect.com/science/article/pii/0004370286900822) (1986) make alternative assumption environments central to reasoning. Compare Doyle's earlier [A truth maintenance system](https://www.sciencedirect.com/science/article/pii/0004370279900080) (1979). Recording reasons, invalidating dependencies and preserving alternative support are established techniques. Our finite least fixed point recomputes inclusion-minimal signed supports and logs withdrawn and expired IDs. It does not implement full context management, incremental nogood propagation or nonmonotonic defaults. The C pilot arm handles only one acyclic two-route formula with one observation per literal.

Johan de Kleer and Brian C. Williams, [Diagnosing multiple faults](https://www.sciencedirect.com/science/article/pii/0004370287900634) (1987), address diagnosis from a component model and observations. Their [Diagnosis with Behavioral Modes](https://ijcai.org/proceedings/1989/212) (1989) uses fault behavior for further discrimination. See also Reiter in the earlier matrix. Neither candidate generation nor choosing discriminatory observations is new here. Our access formula assumes known gates and directly observable bits when a probe is offered. It cannot infer unknown component laws. Compare [sequential model-based diagnosis](https://arxiv.org/abs/1711.05508), which treats measurement choice explicitly. D maximizes worst-case world elimination on one step, with a fixed tie order. This is a restricted comparison.

The [AGM paper](https://www.cs.huji.ac.il/w~lehmann/nonmon/AGM_JSL.pdf) (1985) studies belief contraction and revision. Evidence expiry is a validity rule, not an AGM revision operator. [Dynamic epistemic planning](https://arxiv.org/abs/1703.02192) represents agents' information and action effects. A time-stamped verdict does not represent higher-order knowledge.

## Concept map

|Concept and classification|Prior work and scope|
|---|---|
|Graph theory, transition systems, reachability · ESTABLISHED_RESULT|[Temporal Reachability Graphs](https://arxiv.org/abs/1207.7103) and F9. Paths must respect the time and resource state. Static closure alone cannot determine openings.|
|Temporal logic and runtime verification · EXISTING_CONCEPT_REFORMULATED|[Runtime Verification for LTL in Stochastic Systems](https://arxiv.org/abs/2508.07963). Finite prefixes can be inconclusive. We distinguish stale support from conflict by explicit provenance.|
|Temporal planning · ESTABLISHED_RESULT|Fox and Long, [PDDL2.1](https://arxiv.org/abs/1106.4561). Windows here constrain starts. They are not a general durative action planner.|
|Hybrid dynamical systems and control · EXISTING_CONCEPT_REFORMULATED|[Hybrid automata with affine dynamics](https://arxiv.org/abs/2102.12734) and [MIT stochastic control](https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/pages/lecture-notes/). Our finite controlled recurrence has no continuous guard solver.|
|First passage and optimal stopping · ESTABLISHED_RESULT|[A First Look at First-Passage Processes](https://arxiv.org/abs/2201.10048) and MIT above. The first feasible time is a hitting question. Choosing when to act given payoffs is different.|
|Knowledge delay · EXISTING_CONCEPT_REFORMULATED|[Quickest change detection](https://arxiv.org/abs/2110.01581) treats detection delay with false alarms. Here ground truth is a changing Boolean condition with marked episodes, not a fitted distribution.|
|Canadian Traveller Problem and planning under uncertainty · ESTABLISHED_RESULT|Papadimitriou and Yannakakis, [Shortest paths without a map](https://www.sciencedirect.com/science/article/pii/0304397591902632). Online discovery changes available paths. Our queries have no travel cost.|
|POMDPs, information and observer actions · ESTABLISHED_RESULT|Kaelbling, Littman and Cassandra in the earlier matrix. E uses one-step minimax ambiguity without transition probabilities or Bayesian belief updates.|
|Event Calculus · EXISTING_CONCEPT_REFORMULATED|Kowalski and Sergot, [A logic-based calculus of events](https://doi.org/10.1007/BF03037383) (1986). Event initiation and termination precede our tick histories. We do not infer persistence beyond the recorded validity rule.|
|Computational economics and multi-objective optimization · ESTABLISHED_RESULT|[QuantEcon numerical dynamic programming](https://dynamic-programming.quantecon.org/os_numerical.html), [multi-objective survey](https://arxiv.org/abs/2305.10014) and V11 accounting. Prefix sums and nondominance are standard.|
|Observer-scoped evidence history plus episode scoring · ENGINEERING_INTEGRATION|The same trace links withdrawal, missed windows, alternative support and action cost. We have not shown that ATMS plus monitoring cannot produce this trace.|
|Cross-method causal attribution of avoidable delay · POTENTIALLY_NOVEL_EXTENSION|A future ablation could assign delay to missing access, missing evidence and slow revision under common interventions. No uniqueness or priority established.|
|Unified interpretation across physical scales · NOVELTY_UNDETERMINED|No validated bridge to microscopic or quantum dynamics. No claim of new physics.|

The observed tie between E and F is evidence against attributing the observed score to a uniquely MIDE mechanism. Matching expiry semantics and query opportunities is essential before comparing general methods.
