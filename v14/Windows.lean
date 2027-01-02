import Std
namespace V14

-- A cut specified by the universal property of a greatest lower bound.
def Cut {T : Type} (le : T → T → Prop) (P : T → Prop) (x : T) : Prop :=
  (∀ t, P t → le x t) ∧ (∀ b, (∀ t, P t → le b t) → le b x)

theorem anti {T : Type} {le : T → T → Prop} {P Q : T → Prop} {p q : T}
    (hp : Cut le P p) (hq : Cut le Q q) (sub : ∀ t, Q t → P t) : le p q :=
  hq.2 p (fun t ht => hp.1 t (sub t ht))

theorem orderedCuts {T : Type} {le : T → T → Prop} {F A K : T → Prop} {f a k : T}
    (hf : Cut le F f) (ha : Cut le A a) (hk : Cut le K k)
    (allowed : ∀ t, A t → F t) (sound : ∀ t, K t → A t) :
    le f a ∧ le a k := ⟨anti hf ha allowed, anti ha hk sound⟩

def Live (s e t : Nat) : Prop := s ≤ t ∧ t < e

theorem expired {s e t : Nat} (late : e ≤ t) : ¬Live s e t :=
  fun h => Nat.not_lt_of_ge late h.2

theorem disjoint {s e u v t : Nat} (sep : e ≤ u) (old : Live s e t) :
    ¬Live u v t :=
  fun h => expired (Nat.le_trans sep h.1) old

theorem supportAfterExpiry {s e t : Nat} {Parent Alt : Prop} (late : e ≤ t) :
    ((Live s e t ∧ Parent) ∨ Alt) ↔ Alt :=
  ⟨fun h => h.elim (fun a => False.elim (expired late a.1)) id, Or.inr⟩

theorem lostParent {Proof Parent : Prop} (needs : Proof → Parent) (h : ¬Parent) :
    ¬Proof := fun p => h (needs p)

-- K holds at zero, A begins at one.
theorem falseEarly : ∃ A K : Nat → Prop, Cut Nat.le A 1 ∧ Cut Nat.le K 0 ∧ ¬(1 ≤ (0 : Nat)) :=
  ⟨fun n => 1 ≤ n, fun _ => True,
   ⟨fun _ h => h, fun _ h => h 1 (Nat.le_refl _)⟩,
   ⟨fun n _ => Nat.zero_le n, fun _ h => h 0 trivial⟩, by decide⟩

theorem reopen : Live 1 3 2 ∧ ¬Live 1 3 3 ∧ Live 5 7 5 := by
  unfold Live
  decide

#print axioms anti
#print axioms orderedCuts
#print axioms expired
#print axioms disjoint
#print axioms supportAfterExpiry
#print axioms lostParent
#print axioms falseEarly
#print axioms reopen
end V14
