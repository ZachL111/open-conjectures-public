import Std

/-!
Signed cancellations on four and five labels for "Minimum degrees and the edge deck".

The input consists of integer weights satisfying the local equations in
the proof of the local path lemma. The path weight can be set to zero
when labels repeat. For five labels the exterior contribution is only
assumed to change sign when the first two labels are exchanged.

These results formalize the algebraic implications of the card equations.
Obtaining the equations from the graph hypotheses is a separate argument.
-/

namespace EdgeCancellation

variable {V : Type}

/-- Reversal identifies the two orders of an undirected path. The other
two equations are the end-edge and middle-edge card equations. -/
structure PathData (V : Type) where
  p : V → V → V → V → Int
  reverse : ∀ a b c e, p a b c e = p e c b a
  rotate : ∀ a b c e, p a b c e + p b c e a = 0
  middle : ∀ a b c e,
    p a b c e + p b a c e + p a b e c + p b a e c = 0

namespace PathData

variable (w : PathData V)

theorem first_swap (a b c e : V) : w.p b a c e = -w.p a b c e := by
  have r₁ := w.rotate a b c e
  have r₂ := w.rotate b c e a
  have r₃ := w.rotate b a c e
  have r₄ := w.rotate a c e b
  have h := w.middle a b c e
  have s := w.reverse b a e c
  have t := w.reverse a b e c
  omega

/-- Every adjacent transposition negates the signed path weight. -/
theorem alternating (a b c e : V) :
    w.p b a c e = -w.p a b c e ∧
    w.p a c b e = -w.p a b c e ∧
    w.p a b e c = -w.p a b c e := by
  have h₁ := w.first_swap a b c e
  have h₂ := w.first_swap b c e a
  have h₃ := w.first_swap e c b a
  have r₁ := w.rotate a b c e
  have r₂ := w.rotate a c b e
  have s := w.reverse a b e c
  have t := w.reverse a b c e
  omega

end PathData

def Distinct5 (a b c e z : V) : Prop :=
  a ≠ b ∧ a ≠ c ∧ a ≠ e ∧ a ≠ z ∧ b ≠ c ∧ b ≠ e ∧ b ≠ z ∧
  c ≠ e ∧ c ≠ z ∧ e ≠ z

/-- The two possible internal completions of the card missing edge bz. -/
def internal (f : V → V → V → Int) (a b c e : V) : Int :=
  f b c e + f c b a

/-- The first relation is the card equation for the missing edge bc.
The second relation uses just one transposition in the alternation of
the sum of internal completions, which is minus the exterior contribution. -/
structure FiveData (V : Type) where
  f : V → V → V → Int
  swapCE : ∀ b c e, f b c e = -f b e c
  swapAB : ∀ a b c e z, Distinct5 a b c e z →
    internal f a b c e = -internal f b a c e

namespace FiveData

variable (w : FiveData V)

private theorem changeFirst {a b c e z : V} (h : Distinct5 a b c e z) :
    w.f b c e = -w.f a c e := by
  have h₁ := w.swapAB a b c e z h
  have h₂ := w.swapCE c b a
  unfold internal at h₁
  omega

/-- One exterior transposition and the missing-bc equation force all
internal weights on triples of the five labels to vanish. -/
theorem vanishing {a b c e z : V} (h : Distinct5 a b c e z) :
    w.f b c e = 0 := by
  have h₁ := w.changeFirst h
  have h₂ := w.changeFirst (a := a) (b := z) (c := c) (e := e) (z := b)
    (by grind [Distinct5])
  have h₃ := w.changeFirst (a := z) (b := b) (c := c) (e := e) (z := a)
    (by grind [Distinct5])
  omega

/-- The exterior sum also vanishes, since both internal weights do. -/
theorem exterior_zero {a b c e z : V} (h : Distinct5 a b c e z) :
    internal w.f a b c e = 0 := by
  have h₁ := w.vanishing h
  have h₂ := w.vanishing (a := e) (b := c) (c := b) (e := a) (z := z)
    (by grind [Distinct5])
  unfold internal
  omega

end FiveData

end EdgeCancellation

#print axioms EdgeCancellation.PathData.alternating
#print axioms EdgeCancellation.FiveData.vanishing
#print axioms EdgeCancellation.FiveData.exterior_zero
