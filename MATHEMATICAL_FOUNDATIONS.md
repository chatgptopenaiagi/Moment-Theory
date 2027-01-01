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
