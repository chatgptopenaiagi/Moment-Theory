# Temporal cuts · working specification
Founder and Concept Originator — Mihai-Bogdan Simion

“Impossibility is a mathematical moment, bordered by space and time, inside the macro, micro and quantum realms.”

This is the founder's philosophical hypothesis. An inaccessible interval can have inaccessible interior points arbitrarily far from its boundary. No physical law follows. Moment Theory studies such distinctions. MIDE implements a subset of the research questions.

## Definitions relative to one clock, target E, system model M and horizon
F(E,t) means some physically admissible plan in the represented system starting at t achieves E within the horizon. A_O(E,t) quantifies over plans executable by O with its current information, resources and permissions. The actual system's corresponding facts can remain unobserved. K_O(E,t) is the observer's verdict using evidence received by t, for this version, observer and episode. It can confirm, deny, remain unknown, expire or conflict. Only a positive current verdict enters K below. Validity [issue,expiry) also requires live parents, no withdrawal and correct scope. This convention cannot guarantee truth. Utility ranks outcomes relative to alternatives. Profitability requires positive net gain in a declared unit.

For P in {F,A,K} define W_P = {t ≥ t₀ such that P(t)} and t_P = inf W_P in extended real time. Use +∞ for a proved empty future, unknown for incomplete observation. Neither is a measured onset. In discrete natural time any nonempty window has a first element (V13 firstNat). If available plans are a subset of admissible plans and current confirmations are sound, W_K ⊆ W_A ⊆ W_F. Every lower bound for a larger set bounds its subset, hence t_F ≤ t_A ≤ t_K even without attainment. The proof uses shared scope and greatest lower bounds. Missing soundness allows a positive report at 0 with access starting at 1. Missing common admissibility allows a simulator with a fictitious route at 0 while the real gate opens at 3. Prediction and retrospective receipt have distinct target and receipt clocks.

## Episodes
For a finite Boolean trace, maximal consecutive runs give disjoint episodes. A trailing open run is censored. Treat unobserved samples as missing. For real time, finite changes and specified endpoints suffice for finite interval unions. Example W_A = (2,4] ∪ {6} ∪ [9,11). Total length 4, threshold 2 unattained, confirmation at 6 belongs to the singleton and its delay is zero. Subtracting 2 from 6 would cross episodes. Rational times in [0,1] give no nondegenerate interval decomposition. Infinite future inaccessibility cannot be inferred from a silent finite trace.

An operational delay t_K − t_A here requires finite identified **attained** onsets in the same episode, on one clock. Report only bounds or unknown otherwise. A resource loss, a new observer or a changed rule can end an episode. Split scope on model or observer change even if consecutive samples coincide. The simulator tests current bit projections on changing routes. It does not infer continuous onset from ticks. See [discrete checks](core.py) and [V13 continuous solver](../06-Time-and-Space/onset.py).

## Lean 4.14.0 inventory
Two definitions Cut and Live. Two supporting lemmas anti and expired. Four propositions orderedCuts, disjoint, supportAfterExpiry and lostParent. Two counterexamples falseEarly and reopen. Zero extra auxiliary claims. All eight proof checks in [log](lean.txt) report no axiom dependencies. Reuse V13 Onset.accessImpliesFeasible for the plan subset. The generic Cut proof assumes the bounds and abstracts away existence. None verifies the Python harness or the physical system. Standard logical and order consequences, no priority claim.
