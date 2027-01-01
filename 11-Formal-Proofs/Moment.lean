import Std
namespace Moment

inductive Reach {V : Type} (edge : V → V → Prop) : V → V → Prop where
  | stay (x : V) : Reach edge x x
  | step {x y z : V} : edge x y → Reach edge y z → Reach edge x z

theorem preserve {V : Type} {edge : V → V → Prop} {x y goal : V}
    (move : edge x y) (later : Reach edge y goal) : Reach edge x goal :=
  .step move later

theorem lost {V : Type} {edge : V → V → Prop} {x y goal : V}
    (move : edge x y) (blocked : ¬ Reach edge x goal) : ¬ Reach edge y goal :=
  fun later => blocked (preserve move later)

theorem reserve (deadline now duration : Int) :
    0 ≤ deadline - now - duration ↔ now + duration ≤ deadline := by
  omega

#print axioms preserve
#print axioms lost
#print axioms reserve
end Moment
