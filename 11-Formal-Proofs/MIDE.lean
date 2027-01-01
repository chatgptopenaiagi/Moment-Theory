import Mathlib.Logic.Basic

namespace MIDE
variable {V : Type} {R : V → V → Prop} {s g : V}

inductive Path (R : V → V → Prop) (s : V) : V → Prop where
  | start : Path R s s
  | extend {x y} : Path R s x → R x y → Path R s y

theorem invariant (I : V → Prop) (initial : I s)
    (closed : ∀ x y, I x → R x y → I y) (path : Path R s g) : I g := by
  induction path with
  | start => exact initial
  | extend _ edge ih => exact closed _ _ ih edge

theorem exclude (I : V → Prop) (initial : I s)
    (closed : ∀ x y, I x → R x y → I y) (outside : ¬ I g) : ¬ Path R s g :=
  fun p => outside (invariant I initial closed p)

theorem complete (h : ¬ Path R s g) :
    ∃ I : V → Prop, I s ∧ (∀ x y, I x → R x y → I y) ∧ ¬ I g :=
  ⟨Path R s, .start, fun _ _ p e => .extend p e, h⟩

#print axioms exclude
#print axioms complete
end MIDE
