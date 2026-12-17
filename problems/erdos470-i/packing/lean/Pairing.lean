import Intervals

/-!
# Complementary divisor rows
We work over actual finite sets of natural weights. The family of allowed
coefficients can be any set with a known span and a covering gap bound.
No coprimality or primality assumption is needed once disjointness is known.
-/
namespace DivisorIntervals
open Finset
variable {x y d w z u b W k g r : ℕ} {S T : Finset ℕ}

def run (s : Finset ℕ) (b w : ℕ) := ∀ t ≤ w, att s (b + t)

def choices (T : Finset ℕ) (k z : ℕ) := att T z ∧ att T (k*z)

lemma att.mulRow (h : att T z) (hx : 0 < x) : att (scale x T) (x*z) := by
  obtain ⟨v,hv,rfl⟩ := h
  exact ⟨scale x v, image_subset_image hv, mass_scale hx v⟩

lemma att.leMass (h : att T z) : z ≤ mass T := by
  obtain ⟨v,hv,rfl⟩ := h
  exact sum_le_sum_of_subset hv

lemma right_row (hx : 0 < x) (hy : 0 < y) (eq : y = k*x+d)
    (dis : Disjoint (scale x T) (scale y T)) (ch : choices T k z) :
    att (scale x T ∪ scale y T) (x * mass T + d*z) := by
  have rep := (ch.2.reflect.mulRow hx).union (ch.1.mulRow hy) dis
  have a : x * (mass T - k*z) + y*z = x * mass T + d*z := by
    rw [eq, add_mul, ← add_assoc, mul_assoc k x, mul_left_comm k x,
      ← mul_add, Nat.sub_add_cancel ch.2.leMass]
  rwa [a] at rep

lemma left_row (hx : 0 < x) (hy : 0 < y) (eq : k*x = y+d)
    (dis : Disjoint (scale x T) (scale y T)) (ch : choices T k z) :
    att (scale x T ∪ scale y T) (y * mass T + d*z) := by
  have rep := (ch.2.mulRow hx).union (ch.1.reflect.mulRow hy) dis
  have a : x * (k*z) + y*(mass T-z) = y * mass T + d*z := by
    rw [← mul_assoc, mul_comm x k, eq, add_mul, add_right_comm, ← mul_add,
      Nat.add_sub_of_le ch.1.leMass]
  rwa [a] at rep

/-- Translate the old run by a coefficient list starting at u, ending
at u + r, and with forward gaps at most g. -/
theorem run.translate (old : run S b W) (dis : Disjoint S T)
    (step : 0 < d) (fit : d*g ≤ W+1)
    (last : att T (u+d*r))
    (grid : ∀ i < r, ∃ z ≤ i, i < z+g ∧ att T (u+d*z)) :
    run (S ∪ T) (b+u) (W+d*r) := by
  intro t ht
  by_cases high : d*r ≤ t
  · have rep := (old (t-d*r) (by omega)).union last dis
    rwa [show b+(t-d*r)+(u+d*r) = b+u+t by omega] at rep
  have lt : t/d < r := (Nat.div_lt_iff_lt_mul step).mpr (by rw [mul_comm]; omega)
  obtain ⟨z,hz,hh,rep⟩ := grid _ lt
  have small := le_trans (Nat.mul_le_mul_left d hz) (Nat.mul_div_le t d)
  have close := (Nat.div_lt_iff_lt_mul step).mp hh
  rw [mul_comm, mul_add] at close
  have a := (old (t-d*z) (by omega)).union rep dis
  rwa [show b+(t-d*z)+(u+d*z) = b+u+t by omega] at a

/-- Paired rows with either sign of the distance from k*x. -/
theorem paired (old : run S b W) (hx : 0 < x) (hy : 0 < y)
    (dis : Disjoint (scale x T) (scale y T))
    (sep : Disjoint S (scale x T ∪ scale y T))
    (orient : (y = k*x+d ∧ u=x) ∨ (k*x = y+d ∧ u=y))
    (step : 0 < d) (fit : d*g ≤ W+1) (endpt : choices T k (w+r))
    (grid : ∀ i < r, ∃ z ≤ i, i < z+g ∧ choices T k (w+z)) :
    run (S ∪ (scale x T ∪ scale y T)) (b+(u*mass T+d*w)) (W+d*r) := by
  have tr : ∀ a, choices T k (w+a) →
      att (scale x T ∪ scale y T) (u*mass T+d*w+d*a) := by
    intro a ch
    rw [add_assoc, ← mul_add]
    rcases orient with ⟨eq,rfl⟩ | ⟨eq,rfl⟩
    · exact right_row hx hy eq dis ch
    · exact left_row hx hy eq dis ch
  apply old.translate sep step fit (tr r endpt)
  intro i hi
  obtain ⟨z,hz,hh,ch⟩ := grid i hi
  exact ⟨z,hz,hh,tr z ch⟩

#print axioms paired
end DivisorIntervals
