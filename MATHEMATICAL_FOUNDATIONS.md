# Six formulas from Mission 001

The interpretations below are Codex working models. L denotes an explicit reference model with stated permissions. No identification with the laws of nature is assumed.

## F1 · DEFINITION · Mathematical moment

Fix configuration x, target E, observer O and time space T. Let A(x,t) mean that some admissible plan starting at t reaches E under the specified constraints. Conditional impossibility means ¬A for that tuple. Define

$$\mathcal W_E=\{t\in T:A(x,t)\},\qquad \mathcal M_E=\partial_T\mathcal W_E=\overline{\mathcal W_E}\cap\overline{T\setminus\mathcal W_E}.$$

On the real line [1,2] ∪ {7} has boundary {1,2,7}. Every neighborhood of each endpoint meets both sides. Every other point has a neighborhood entirely on one side. A boundary point can itself be feasible or infeasible. Discrete sampling changes the topology (C1).

## F2 · ASSUMPTION · Access

$$\varnothing\ne\Pi_O\subseteq\Pi_L.$$

A policy maps available histories to actions. Embed restricted policies in the same history space by ignoring extra information. Example: constant guesses belong to the class of all bit-dependent guesses. Incompatible actuators may invalidate inclusion. An empty class needs a separate convention.

## F3 · DEFINITION · Optimal probability

For measurable E and a probability law induced by each policy on a common outcome space,

$$p_O^*(E)=\sup_{\pi\in\Pi_O} P_\pi(E).$$

A constant guess of a fair hidden bit succeeds with probability 1/2. Values 1−1/n for positive integers have supremum 1 with no perfect policy. Specify whether accessibility requires a witness, positive probability or certainty. Probability zero alone does not exclude an outcome in a continuous space.

## F4 · DEFINITION · Gap

$$\Delta_O(E)=p_L^*(E)-p_O^*(E).$$

KNOWN RESULT · By F2 the reference supremum bounds every observer value, hence also its supremum. Both lie in [0,1], so the gap lies in [0,1]. For perfect sensing versus blind guessing it is 1/2. Zero gap does not imply success if both optima are zero.

## F5 · DEFINITION · Temporal reserve

$$S_E(x,t)=T_{\mathrm{deadline}}-t-d_E(x).$$

ASSUMPTION · A time-independent minimum duration is attained, execution can start immediately, and completion at the deadline counts. PROVEN THEOREM · Feasibility iff S ≥ 0. Necessity follows because every duration is at least d. Sufficiency follows by executing the minimizer. At deadline 9, start 7 and duration 2 the reserve is zero. Use signed arithmetic. Lean checks the integer rearrangement only. Unreachable states require a separate flag. For changing conditions include t in d and account for waiting.

## F6 · OPEN QUESTION for a specified observer family

$$\lim_{n\to\infty}p_{O_n}^*(E)\overset{?}{=}p_L^*(E).$$

PROVEN THEOREM · For nested nonempty classes inside L the limit equals the supremum over their union. Indeed the values increase and are bounded by 1. Their limit bounds every union value, and the union supremum bounds every term, hence their limit. Equality with L therefore holds exactly when every ε>0 admits a union policy within ε of the reference supremum. For values 1−1/k with k≤n and reference supremum 1 this holds. C2 refutes unconditional equality. Alternating blind and informed classes can even prevent convergence.

## V10.0 experimental extension · MIDE

No prior definitions of W_P, W_C, W_A, W_R or S_O were located through commit a25e16c. The following are operational proposals. V9.0 remains the source for motivation.

### F7 · DEFINITION · Cost of transformation

$$D(E;x)=\inf\{C(\delta):\delta\in A,\ E\text{ reachable from }T_\delta(x)\}.$$

Use nonnegative finite scalar costs and the extended-real convention for the empty set. The null intervention preserves x and costs zero. Thus initial access implies D=0. The converse fails with free repairs or successful costs 1/n for n≥1 with no zero-cost success. In the latter case every positive tolerance is met for n sufficiently large, but the infimum is unattained. In a finite catalog a nonempty set of successful costs has a minimum.

PROVEN THEOREM · Partition bundles into certified successes Y, certified failures N and unresolved U. For nonempty Y∪U the cheapest cost there is a lower bound because N cannot succeed. Any member of Y supplies an upper bound. Equality proves the optimum even if other bundles are unresolved. Only N=A certifies infinity here. If Y is empty and U nonempty, report no upper bound. No unobserved action outside A is excluded.

Separate coordinates are credits, joules, setup seconds, bits, computation operations and material parts. A dominates B if no coordinate is larger and one is smaller. Retain ties and incomparable vectors. Only credits define the reported scalar minimum. For incomplete searches the displayed frontier covers known witnesses only. Counting a permanent grant twice breaks installation semantics. Independent per-use edge costs instead sum over traversals and can be minimized by shortest paths for nonnegative weights. A reusable installation can be encoded with a persistent installed-set component in the state.

### F8 · DEFINITION · Synchronization

Let W_L=[l,h] be the reference start horizon. For each raw availability interval I_j define W_j={t : [t,t+d] ⊆ I_j} for j=P (structural permission), C (usable knowledge), A (execution capability), R (resources). Assume uninterrupted duration d≥0 and decision latency λ≥0 beginning at l. W_O is their intersection with [l+λ,h]. Static guards are tested separately. For measurable sets with 0 < μ(W_L) < ∞ define

$$S_O(E)=\frac{\mu(W_O\cap W_L)}{\mu(W_L)}.$$

Inclusion gives 0≤S≤1. With Lebesgue length on closed intervals, take maximum earliest start a and minimum latest start b. The signed scheduling margin b−a is distinct from F5's travel reserve. If a>b the intersection is empty, if a=b it is a singleton. Both have length zero. With an absent resource interval the margin is undefined. With zero reference length report null even if the point works. For counting measure a singleton counts once. For infinite horizons report finite truncations separately. For W_L=ℝ and W_O=[0,∞), symmetric truncations give 1/2 while [−n,2n] gives 2/3. No canonical quotient follows. The executable model uses exact rational endpoints and finite horizons only. Case 15 uses 365.25 days per year.

### F9 · PROVEN THEOREM · Certificates and explanations

For any directed enabled relation, induction on walk length puts every reachable vertex in any closed set containing the initial vertex. Excluding the goal therefore proves impossibility in that relation. Conversely the reachable set itself is such an invariant when the goal is unreachable. See MIDE.exclude and MIDE.complete. A reachable path can be checked by edge replay.

Fix missing flags B. Relaxing flags can only add edges. A minimal relaxation is an inclusion-minimal R⊆B restoring reachability. A minimal blocker is a minimal K⊆B such that keeping just K disabled still blocks the goal. A set K blocks iff it meets every minimal relaxation. Indeed a disjoint repair suffices with K disabled. Conversely any successful relaxation avoiding K contains a minimal one by finiteness. With no repair even after all flags are granted the unique minimal blocker is the empty set, indicating structural failure. These counterfactual changes need not be purchasable. The deterministic F4 gap compares the same start with all missing guards relaxed versus actual guards, with values 0 or 1 and failure allowed. Thus a permanently trapped observer can have gap zero.

### Complexity · IMPLEMENTATION_TESTED and analytical bounds

For n vertices, e edges of bounded guard arity, k actions and b missing flags, this implementation scans all edges and copies path prefixes, costing O(ne+n²) per search. An adjacency list and predecessor pointers would give O(n+e) search. At most 2^k bundles and 2^b relaxation masks are considered before caching. Pairwise Pareto comparison of q successes costs O(6q²). Minimality checks and transversal enumeration can also grow exponentially. The expansion budget does not bound these outer loops. Caching by disabled set is sound for fixed start, graph and global grants because no other bundle data affect edge enablement. These upper bounds establish no hardness classification.

## V11.0 · Model evolution and diagnostic economics

### F10 · DEFINITION (proposal)
M=(X,A,T,R,C,O). X is a configuration space, A the admissible actions, T a labeled relation, R resources, C constraints, O the observer's capacities. Define the effective relation B on X by allowing an action whose guards and resource requirements are satisfied and whose choice is available to O. Encode changing inventories and history in X if needed. The prototype projects fixed resources onto disabled guard labels C, with actions identified by edges. The search budget affects knowledge of B's closure, not B itself. The single start and target are explicit. Records store full snapshots.

Level I changes search information without editing the effective graph. A query that reveals an existing walk costs time, and an unobserved branch can force abstention about reality. Level II buys a configuration within a fixed intervention catalog (F7–F8). Level III changes the represented states, actions, rules or assumptions. A proposed mechanism remains quarantined until tested. The same package can require a level III hypothesis about dynamic linking, a level II installation and a level I probe. Cost each operation once.

### F11 · Conditional implication and counterexample
ASSUMPTION · Compare a fixed start on common state identifiers. If every old enabled edge is enabled in the new model, path induction gives Reach_old ⊆ Reach_new. For distinct types an embedding f preserving start and enabled edges gives the inclusion of the image by the same induction. For the same target, a negative verdict transfers in the reverse direction. With fewer edges, an old closed set stays closed on the same state space. A positive witness only needs its own edges preserved. Reindexing can still break positional certificates. Rebind and check explicitly. Lean verifies the common-type implications and a two-state edge deletion in Evolution.lean, not the full model proposal.

A known prefix with unexplored boundary can have two compatible completions, one with a final edge and one without it. An algorithm using only that prefix cannot decide correctly in both worlds. UNKNOWN asserts neither truth nor falsity. A sound cut or walk can still decide some incomplete problems relative to a fixed model. A finite nonempty set of successful interventions with real costs has a least cost by repeated pairwise comparison. This gives no existence theorem for an open-ended set of inventions.

### F12 · DEFINITION (proposal)
For serial work in a single unit, group modeling (setup, updates, information), diagnosis (search, optimization), intervention (execution, recovery) and validation (verification). Sum disjoint intervals once. Separate human effort from elapsed time. If parallel work overlaps use union duration for wall time. Gains G_T, G_E, G_C subtract assisted consumption from matched traditional consumption. Missing energy stays unknown. Compare vectors by coordinatewise dominance only with comparable observations. Do not substitute ordinal priorities for measured costs.

For repeated matched problems with nonnegative setup s and constant traditional and assisted marginal times a and b, net saving is N(a−b)−s. When a>b, first nonloss is max(1,ceil(s/(a−b))) and first strict gain is floor(s/(a−b))+1. Otherwise no strict gain exists, with equality only for s=0 and a=b at positive N. For variable costs inspect prefix sums including updates. A first crossing need not persist. Example in hours (illustrative): s=72, a=1, b=1/4 gives equality at 96 and a first gain at 97. The setup alone exceeds the traditional first solution by 71 hours.

## V12.0 · F13 · DEFINITION and ASSUMPTION

Let an edge be a pair of vertices (configuration, interface mode) in one fixed scope. Observations preserve conditions, source, date, experiment, bytes digest and contradictions. VERIFIED supports a lower edge. REFUTED excludes a matched edge from the upper graph. ASSUMED and UNKNOWN admit only upper edges. Opposite observations in the same scope quarantine the edge in the upper graph and produce a warning. No majority vote. Out-of-scope observations and damaged evidence supply no confirmation. The edge remains an upper candidate unless other admissible evidence excludes it. A graph without a represented mechanism cannot exclude that mechanism in reality.

ASSUMPTION · G⁻ ⊆ G* ⊆ G⁺ on the represented space. Neither inclusion follows from a hash. coverage_justified is a supplied assessment, not a computed guarantee. A lower witness proves ACCESSIBLE_IN_VERIFIED_MODEL. A closed invariant excluding the goal in the upper graph proves INACCESSIBLE_IN_MODEL. Both are statements about the registered graphs even when coverage is unjustified. A gap yields UNKNOWN with the unconfirmed edges on one upper witness. Exhaustion before finding a certificate yields UNKNOWN with a resource warning. Contradictions are reported even if an independent path decides the query.

PROVEN THEOREM · Under the inclusions, every lower walk lifts to G* by induction, and every G* walk would lift to G⁺. Thus an upper exclusion rules out a G* walk. If lower and upper give opposite answers and both completions are admissible, a sound three-way answer based only on that observation must abstain. See Evidence.lean. If other constraints rule out either completion, the gap can overstate uncertainty.

The output mode of each step must equal the next input mode. Locally successful steps can still fail to compose if a resource has been consumed. This check only captures dependencies encoded in the vertex. When hidden state can drift, require a joint execution trace before claiming empirical end-to-end access. The V11 trace reuses one actual execution, whereas synthetic fixtures label each automatic read relative to the simulator.

## F14 · DEFINITION · Probe selection

For positive cost C and uncertainty U, V(a)=E[U(before)−U(after)]/C(a). With an explicit prior and deterministic observations, the expected reduction of Shannon entropy in bits equals the entropy of the outcome partition. The implementation also computes expected hypothesis eliminations and the probability that an ambiguous decision becomes unique. They need not rank experiments alike. In the absence of a prior, use (|H|−max_y |H_y|)/C, where H_y is the cell compatible with observation y. Missing cost dimensions remain unknown. Use seconds or joules separately if measured. A score in synthetic cost units has no conversion to seconds or energy. Selection is one-step and finite. It ignores unrepresented hypotheses and does not optimize a sequential policy.

## V13.0 · Temporal accessibility, epistemic transitions and knowledge revision

### F15 · DEFINITION · Conditions and claims

Fix system, configuration trajectory, success criterion E, admissible horizon and resources. Real feasibility F(E,t) means some physically permitted plan starting at t succeeds. Agent access A(E,O,t) restricts plans to those available to O under the declared information, actions and resources. For uncertainty specify whether success means a realized outcome, a probability threshold, or robust success. U(E,O,t) means that an available plan achieving E satisfies a declared comparative criterion against specified alternatives (e.g. strictly less latency for equivalent output). If the comparison is unspecified leave U unevaluated. This executable definition gives U ⇒ A ⇒ F under common conditions and plan inclusion. A utility assigned to a hypothetical plan need not imply access. Access alone implies no economic advantage.

$$V(E,O,t)=\begin{pmatrix}F(E,t)&K_F(E,O,t)\\A(E,O,t)&K_A(E,O,t)\\U(E,O,t)&K_U(E,O,t)\end{pmatrix}.$$

The left entries refer to real properties. A model has separate predictions. K describes available evidence for each proposition, not extra physical capabilities or calibrated probabilities. The engine's reported value is a computed assessment of K. A scoped negative model certificate alone never establishes real impossibility. No presumption that the observer has direct access to the left column.

### F16 · DEFINITION · Thresholds and episodes

For P in {F,A,current positive evidence for A}, define W_P relative to the declared timeline T starting at t₀. Its boundary in T is closure(W_P) ∩ closure(T∖W_P). Define τ_P=inf W_P in the extended reals. Empty W_P gives +∞ only for a proved empty set in scope. Unknown observations do not imply emptiness. A first time exists iff the finite infimum belongs to W_P. A nonempty closed subset of [t₀,∞) contains its finite lower bound by a converging sequence of members approaching its infimum. Continuity alone is insufficient for strict inequalities. W=(2,5] can arise from t>2 and t≤5. A singleton can be both onset and boundary. If t₀ already works, the observed threshold is t₀ and actual onset may be earlier.

Natural ticks have a minimum for every nonempty subset. Discrete topology alone is insufficient: {1/n | positive integer n} with its relative topology is discrete and has no minimum. Tick switches are directional changes, not topological boundaries. For real windows use maximal connected components, recording both endpoint inclusions. A boundary point need not be an isolated switch, for example rational times in the real line. An arbitrary pathological set need not admit a useful episode summary.

Write t_R, t_A, t_K for attained onsets with matched scope. If A ⇒ F and a sound current confirmation implies A at receipt, then W_K ⊆ W_A ⊆ W_F and ordered global onsets satisfy t_R ≤ t_A ≤ t_K. For one episode, use its containing feasibility component and its first current confirmation, not global timestamps from unrelated episodes. A forecast at 1 of access at 5 has lead 4. A report received at 7 about expired access at 5 is retrospective. Neither is a current confirmation at 5. False premises may make reported confirmation earlier than real access. A confirmation at 5 while access holds from 3 in a system feasible since 1 gives delays 2,2,4.

$$\Delta t_A=t_A-t_R,\qquad \Delta t_K=t_K-t_A,\qquad \Delta t_{total}=t_K-t_R=\Delta t_A+\Delta t_K.$$

Only subtract comparable finite times from matched episodes. This is elementary cancellation. Under a single onset between a sound negative l and positive u with current confirmation k≥u, l<t_A≤u implies k−u≤Δt_K<k−l. For l=2,u=5,k=6 the delay is in [1,4). If the first positive probe itself confirms, take k=u. Hidden switches between probes defeat the single-onset inference. A closed missed episode and a still-open unconfirmed episode have distinct censoring. An isolated opening can be missed entirely.

### F17 · ASSUMPTION · Processes and costs

With a random trajectory, τ(ω) is a first-passage variable, possibly infinite. For adapted natural-tick indicators, {τ≤n} is the union of observable hit events through n. A latent physical hit need not be a stopping time in the observer's information. Three independent fair opportunities give cumulative hit probabilities 1/2, 3/4, 7/8. An access threshold of 3/4 is reached after two trials; no finite trial count guarantees success. These probabilities are stipulated, not learned.

$$G(N)=\sum_{i=1}^N(a_i-b_i-r_i)-s.$$

Charge setup once, diagnosis and matched operational costs to b, revision and maintenance to r, and count failed probes and recovery once on the corresponding side. In one unit strict gain requires cumulative marginal savings above setup. If every marginal saving is nonpositive and setup is nonnegative, strict gain never occurs. Partial reuse can reduce setup while recurring updates erase savings. Evaluate each resource separately. Use Pareto dominance for matched outcome vectors, never treating an unobserved dimension as zero. The F17 example in v13/models.py passes from equality to gain to loss.

## V14 · [Temporal cuts, scope and Lean inventory](v14/MATH.md)

## V15 · [Economic specification](v15/PROTOCOL.md) · [Lean](v15/Economic.lean)
