import Mathlib.Logic.Basic
namespace Evolution
variable {V : Type} {R S : V → V → Prop} {x y : V}

inductive Reach (R : V → V → Prop) (x : V) : V → Prop where
 | here : Reach R x x
 | step {u v} : Reach R x u → R u v → Reach R x v

theorem liftPath (h : ∀ a b, R a b → S a b) (p : Reach R x y) : Reach S x y := by
  induction p with
  | here => exact .here
  | step _ e ih => exact .step ih (h _ _ e)

theorem preserveCut (h : ∀ a b, S a b → R a b) (p : ¬ Reach R x y) :
    ¬ Reach S x y := fun q => p (liftPath h q)

theorem deletion : Reach (fun _ _ : Bool => True) false true ∧
    ¬ Reach (fun _ _ : Bool => False) false true := by
  refine ⟨.step .here trivial, ?_⟩
  intro p
  cases p with
  | step _ e => exact e

theorem strictGain (setup n baseline recurring : Nat) :
    setup + n * recurring < n * baseline ↔
    setup < n * baseline - n * recurring := by
  omega

#print axioms liftPath
#print axioms preserveCut
#print axioms deletion
#print axioms strictGain
end Evolution

namespace Evolution
-- With indistinguishable positive and negative instances, a sound observation-only
-- answer must abstain. The premises state soundness for this pair of instances.
theorem must_abstain (answer : Option Bool)
    (positive : answer ≠ some false) (negative : answer ≠ some true) :
    answer = none := by
  cases answer with
  | none => rfl
  | some b =>
    cases b with
    | false => exact False.elim (positive rfl)
    | true => exact False.elim (negative rfl)

theorem finiteOpt (head : Nat) (tail : List Nat) :
    ∃ best, best ∈ head :: tail ∧ ∀ c ∈ head :: tail, best ≤ c := by
  induction tail generalizing head with
  | nil =>
    exact ⟨head, by simp, by simp⟩
  | cons a rest ih =>
    obtain ⟨b, hb, lb⟩ := ih a
    by_cases h : head ≤ b
    · refine ⟨head, by simp, ?_⟩
      intro c hc
      rcases List.mem_cons.mp hc with he | hm
      · exact Nat.le_of_eq he.symm
      · exact Nat.le_trans h (lb c hm)
    · refine ⟨b, List.mem_cons.mpr (Or.inr hb), ?_⟩
      intro c hc
      rcases List.mem_cons.mp hc with he | hm
      · omega
      · exact lb c hm

#print axioms must_abstain
#print axioms finiteOpt
end Evolution
