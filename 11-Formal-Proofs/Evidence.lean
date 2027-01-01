import Mathlib.Logic.Basic
namespace Evidence
variable {X : Type} {L RealGraph U : X → X → Prop} {s t : X}

inductive Walk (R : X → X → Prop) (s : X) : X → Prop where
  | zero : Walk R s s
  | next {x y} : Walk R s x → R x y → Walk R s y

theorem monotone (sub : ∀ x y, L x y → RealGraph x y)
    (w : Walk L s t) : Walk RealGraph s t := by
  induction w with
  | zero => exact .zero
  | next _ e ih => exact .next ih (sub _ _ e)

theorem cut (I : X → Prop) (initial : I s)
    (closed : ∀ x y, I x → U x y → I y) (excluded : ¬ I t) :
    ¬ Walk U s t := by
  intro w
  apply excluded
  clear excluded
  induction w with
  | zero => exact initial
  | next _ e ih => exact closed _ _ ih e

theorem upperExcludes (sub : ∀ x y, RealGraph x y → U x y)
    (blocked : ¬ Walk U s t) : ¬ Walk RealGraph s t :=
  fun w => blocked (monotone sub w)

theorem gap (sub : ∀ x y, L x y → U x y)
    (no : ¬ Walk L s t) (yes : Walk U s t) (answer : Option Bool)
    (sound : ∀ R : X → X → Prop, (∀ x y, L x y → R x y) →
      (∀ x y, R x y → U x y) →
      (answer = some true → Walk R s t) ∧ (answer = some false → ¬ Walk R s t)) :
    answer = none := by
  cases answer with
  | none => rfl
  | some b =>
    cases b with
    | true => exact False.elim (no ((sound L (fun _ _ e => e) sub).1 rfl))
    | false => exact False.elim ((sound U sub (fun _ _ e => e)).2 rfl yes)

#print axioms monotone
#print axioms cut
#print axioms upperExcludes
#print axioms gap
end Evidence
