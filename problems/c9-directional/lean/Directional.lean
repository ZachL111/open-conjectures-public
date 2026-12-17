import Std

/-! Finite counting after the incidence tests in the manuscript.
    The slice enumeration and the production of weights are external. -/

namespace Directional

theorem atLeastThree {n p m loss : Int} (hn : 339 ≤ n)
    (h : 2*n = 675 + p + m - loss) (hl : 0 ≤ loss) :
    3 ≤ p + m := by omega

/-- If one color has a heavy slice, it can meet at most one
    other direction. Two directions therefore have zero excess
    in this color. In the other color both have excess at least
    three, which the pair test excludes. -/
theorem heavy {p q r s : Int}
    (first : 3 ≤ p + q) (second : 3 ≤ r + s)
    (hz : p = 0) (hw : r = 0) (test : q ≤ 2 ∨ s ≤ 2) :
    False := by omega

/-- Avoiding the four patterns for a count vector in increasing order. -/
def avoids (a b c d : Int) : Prop :=
  (c < 3 ∨ d < 3) ∧
  (b < 1 ∨ c < 2 ∨ d < 3) ∧
  (a < 1 ∨ b < 1 ∨ c < 2 ∨ d < 2) ∧
  (a < 1 ∨ b < 1 ∨ c < 1 ∨ d < 3)

/-- Select three light slices per direction and sort positive counts.
    The negative counts are sorted in the reverse order. -/
theorem patterns (a b c d : Int)
    (_h₀ : 0 ≤ a) (h₁ : a ≤ b) (h₂ : b ≤ c) (h₃ : c ≤ d) (h₄ : d ≤ 3)
    (pos : avoids a b c d) (neg : avoids (3-d) (3-c) (3-b) (3-a)) :
    False := by
  unfold avoids at *
  omega

/-- The four sums of certified endpoint minima, grouped by
    multiplicity. Each slice contributes once. -/
theorem totals :
    (0 : Int) < 2*3*1 ∧
    (0 : Int) < 9+2*(-10)+3*5 ∧
    (0 : Int) < 2*(-9)+2*2*18 ∧
    (0 : Int) < 3*(-2)+3*3 := by decide

theorem fifth {size upper : Int} (h : 2*size ≤ 9*upper)
    (h₀ : upper ≤ 338) : size ≤ 1521 := by omega

/-- Repeatedly delete arcs whose target has no outgoing arc.
    A closed walk of length three would survive every round. -/
def surviving {α : Type} (E : α → α → Prop) : Nat → α → α → Prop
  | 0 => E
  | n+1 => fun x y => surviving E n x y ∧ ∃ z, surviving E n y z

theorem persists {α : Type} {E : α → α → Prop} {x y z : α}
    (xy : E x y) (yz : E y z) (zx : E z x) (n : Nat) :
    surviving E n x y ∧ surviving E n y z ∧ surviving E n z x := by
  induction n with
  | zero => exact ⟨xy, yz, zx⟩
  | succ n ih =>
    obtain ⟨a,b,c⟩ := ih
    exact ⟨⟨a,z,b⟩, ⟨b,x,c⟩, ⟨c,y,a⟩⟩

/-- The two partners reverse colors across coordinates.
    An additional slice must match one of their colors. -/
theorem partners {xy yx xz yz zx zy t : Bool}
    (opp : xy ≠ yx) (p : xy = xz) (q : yx = yz)
    (r : xz ≠ zx) (s : yz ≠ zy) : t = zx ∨ t = zy := by
  revert xy yx xz yz zx zy t
  decide

#print axioms persists
#print axioms partners
#print axioms atLeastThree
#print axioms heavy
#print axioms patterns
#print axioms totals
#print axioms fifth

end Directional
