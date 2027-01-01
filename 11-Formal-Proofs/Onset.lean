import Mathlib.Logic.Basic
namespace Onset

def First (P : Nat → Prop) (start t : Nat) : Prop :=
  start ≤ t ∧ P t ∧ ∀ u, start ≤ u → P u → t ≤ u

theorem ordered {F A K : Nat → Prop} {s f a k : Nat}
    (hf : First F s f) (ha : First A s a) (hk : First K s k)
    (realizable : ∀ t, A t → F t) (sound : ∀ t, K t → A t) :
    f ≤ a ∧ a ≤ k :=
  ⟨hf.2.2 a ha.1 (realizable a ha.2.1), ha.2.2 k hk.1 (sound k hk.2.1)⟩

theorem detectionBound {last first actual confirmed : Int}
    (before : last < actual) (byProbe : actual ≤ first) (valid : first ≤ confirmed) :
    0 ≤ confirmed - first ∧ confirmed - first ≤ confirmed - actual ∧
    confirmed - actual < confirmed - last := by omega

#print axioms ordered
#print axioms detectionBound
end Onset

namespace Onset

theorem accessImpliesFeasible {Plan : Type} (allowed available wins : Plan → Prop)
    (sub : ∀ p, available p → allowed p)
    (h : ∃ p, available p ∧ wins p) : ∃ p, allowed p ∧ wins p := by
  obtain ⟨p,hp,hw⟩ := h
  exact ⟨p,sub p hp,hw⟩

theorem firstNat (P : Nat → Prop) (s : Nat) (h : ∃ t, s ≤ t ∧ P t) :
    ∃ t, First P s t := by
  classical
  obtain ⟨t,hs,hp⟩ := h
  induction t using Nat.strongRecOn with
  | ind t ih =>
    by_cases e : ∃ k, k < t ∧ s ≤ k ∧ P k
    · obtain ⟨k,hk,sk,pk⟩ := e
      exact ih k hk sk pk
    · refine ⟨t,hs,hp,?_⟩
      intro u su pu
      exact Nat.le_of_not_gt (fun lt => e ⟨u,lt,su,pu⟩)

-- The open ray on a dense ordered domain. Density and order laws explicit.
theorem openRay {X : Type} (le : X → X → Prop) (b : X)
    (between : ∀ x y, le x y → ¬ le y x →
      ∃ z, le x z ∧ ¬ le z x ∧ le z y ∧ ¬ le y z)
    (total : ∀ x y, le x y ∨ le y x) :
    let W := fun t => le b t ∧ ¬ le t b
    (∀ t, W t → le b t) ∧
    (∀ a, (∀ t, W t → le a t) → le a b) ∧
    ¬ ∃ m, W m ∧ ∀ t, W t → le m t := by
  intro W
  refine ⟨fun _ h => h.1, ?_, ?_⟩
  · intro a ha
    cases total a b with
    | inl ok => exact ok
    | inr ba =>
      apply Classical.byContradiction
      intro n
      obtain ⟨z,bz,zb,_,az⟩ := between b a ba n
      exact az (ha z ⟨bz,zb⟩)
  · rintro ⟨m,hm,minimal⟩
    obtain ⟨z,bz,zb,_,mz⟩ := between b m hm.1 hm.2
    exact mz (minimal z ⟨bz,zb⟩)

theorem telescope (r a k : Int) : k - r = (a - r) + (k - a) := by omega

theorem temporary : ∃ P : Nat → Prop, P 1 ∧ ¬ P 2 ∧ P 3 :=
  ⟨fun t => t = 1 ∨ t = 3, by decide, by decide, by decide⟩

theorem soleLost {P Q : Prop} (depends : Q → P) (gone : ¬ P) : ¬ Q :=
  fun h => gone (depends h)

theorem otherSurvives {P Q : Prop} (q : Q) : P ∨ Q := Or.inr q

theorem independent :
    (∃ a b : Bool × Bool, a.1 = b.1 ∧ a.2 ≠ b.2) ∧
    (∃ a b : Bool × Bool, a.1 ≠ b.1 ∧ a.2 = b.2) :=
  ⟨⟨(true,false),(true,true),rfl,by decide⟩,
   ⟨(false,true),(true,true),by decide,rfl⟩⟩

theorem gain (a b r s : Int) : 0 < a - b - r - s ↔ b + r + s < a := by omega

#print axioms accessImpliesFeasible
#print axioms firstNat
#print axioms openRay
#print axioms telescope
#print axioms temporary
#print axioms soleLost
#print axioms otherSurvives
#print axioms independent
#print axioms gain
end Onset
