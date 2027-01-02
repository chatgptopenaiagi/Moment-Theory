import Std
namespace Economic
structure State where
  cash : Int
  other : Int
  debt : Int

def wealth (s : State) := s.cash + s.other - s.debt
def Hits (m : Int) (s : State) := m ≤ wealth s
def Can (s : State) (fee : Int) (t a b : Nat) := fee ≤ s.cash ∧ a ≤ t ∧ t < b
def step (s : State) (net : Int) : State := {s with cash := s.cash + net}

theorem change (s : State) (p : Int) : wealth (step s p) = wealth s + p := by
  simp [wealth, step]
  omega

theorem reaches {s : State} {p m : Int} (h : m - wealth s ≤ p) : Hits m (step s p) := by
  unfold Hits
  rw [change]
  omega

theorem closed {s : State} {fee : Int} {t a b : Nat} (late : b ≤ t) : ¬Can s fee t a b :=
  fun h => Nat.not_lt_of_ge late h.2.2

theorem illiquid : Hits 1000000 ⟨0,1000000,0⟩ ∧ ¬Can ⟨0,1000000,0⟩ 1 0 0 1 := by
  unfold Hits Can wealth
  decide

def Plan (ok : Nat → Prop) (xs : List Nat) := ∀ x ∈ xs, ok x
theorem relax {a b : Nat → Prop} {xs : List Nat} (sub : ∀ t, a t → b t)
    (feasible : Plan a xs) : Plan b xs := fun x h => sub x (feasible x h)

def Dominates (a b : Int × Int) := a.1 ≤ b.1 ∧ a.2 ≤ b.2 ∧ (a.1 < b.1 ∨ a.2 < b.2)
theorem trans {a b c : Int × Int} (h : Dominates a b) (k : Dominates b c) : Dominates a c := by
  unfold Dominates at *
  omega
#print axioms change
#print axioms reaches
#print axioms closed
#print axioms illiquid
#print axioms relax
#print axioms trans
end Economic
