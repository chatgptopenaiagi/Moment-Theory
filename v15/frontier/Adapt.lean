import Std
namespace Adapt
-- Permission is public and true. Each Boolean quadruple has unit weight.
abbrev W := Bool × Bool × Bool × Bool
def worlds : List W :=
  [false,true].flatMap fun a =>
  [false,true].flatMap fun b =>
  [false,true].flatMap fun c =>
  [false,true].map fun d => (a,b,c,d)

def gate (w : W) : Bool := (w.1 && w.2.1) || (w.2.2.1 && w.2.2.2)
def read (i : Fin 4) (w : W) : Bool :=
  match i.val with
  | 0 => w.1
  | 1 => w.2.1
  | 2 => w.2.2.1
  | _ => w.2.2.2

-- The second index may depend only on the first observation.
def trace (i low high : Fin 4) (w : W) : Bool × Bool :=
  let v := read i w
  (v, read (if v then high else low) w)

def coverage (i low high : Fin 4) : Nat :=
  let observe := trace i low high
  (worlds.filter fun w => worlds.all fun u =>
    observe u != observe w || gate u == gate w).length

theorem single_unknown (g : Bool → Bool) (x y : Bool) (observed : x = y) :
    g x = g y := congrArg g observed

set_option maxRecDepth 4096
set_option maxHeartbeats 4000000
theorem adaptive : coverage 0 2 1 = 8 := by decide
theorem fixed : ∀ i j : Fin 4, coverage i j j ≤ 4 := by decide
theorem optimal : ∀ i l h : Fin 4, coverage i l h ≤ 8 := by decide

#print axioms single_unknown
#print axioms adaptive
#print axioms fixed
#print axioms optimal
end Adapt
