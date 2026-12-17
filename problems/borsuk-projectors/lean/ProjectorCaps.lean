import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
Real inequalities in the nine-cap and six-cap constructions.
Here x, y, z are ordered absolute values, u, v are the coordinates
of a pair with good phase, and m is 1000 times the best squared
overlap. The choice of the pair is in the paper.
-/
namespace ProjectorCaps

lemma middle {x y : ℝ} (hx : 0 < x) (hl : 7*x ≤ 50*y)
    (hu : 50*y ≤ 43*x) :
    518*(x^2 + 2*y^2) < 460*x^2 + 540*y^2 + 498*x*y := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu),
    mul_nonneg (sub_nonneg.mpr hl) hx.le]

lemma large {x u v : ℝ} (hx : 0 < x) (hu : 43*x ≤ 50*u)
    (hv : 43*x ≤ 50*v) (hv' : v ≤ x) :
    518*(x^2 + u^2 + v^2) < 540*u^2 + 460*v^2 + 747*u*v := by
  have h₁ : 0 ≤ u + 43*x/50 := by linarith
  have h₂ : 0 ≤ v := by linarith
  have h₃ : 0 ≤ 747*(43*x/50) - 58*(v + 43*x/50) := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) h₁,
    mul_nonneg (sub_nonneg.mpr hu) h₂, mul_nonneg (sub_nonneg.mpr hv) h₃]

theorem cap_bound {x y z u v m : ℝ}
    (hx : 0 < x) (hyz : z ≤ y) (hz : 0 ≤ z)
    (hzu : z ≤ u) (hzv : z ≤ v) (hv : v ≤ x)
    (hpair : y^2 + z^2 ≤ u^2 + v^2)
    (hfirst : 540*x^2 ≤ m)
    (hsecond : 460*x^2 + 540*y^2 + 498*x*y ≤ m)
    (hthird : 540*u^2 + 460*v^2 + 747*u*v ≤ m) :
    518*(x^2 + y^2 + z^2) < m := by
  by_cases h : 43*x ≤ 50*z
  · have h' := large hx (u := u) (by linarith) (by linarith) hv
    linarith
  have hy := hz.trans hyz
  have hsq : z^2 ≤ y^2 := by nlinarith
  by_cases h' : 7*x ≤ 50*y
  · by_cases h'' : 50*y ≤ 43*x
    · linarith [middle hx h' h'']
    have hmid := middle hx (y := 43*x/50) (by linarith) (by linarith)
    have hy' : 0 ≤ y - 43*x/50 := by linarith
    have hz' : 0 ≤ 43*x/50 - z := by linarith
    nlinarith [mul_nonneg hy' hx.le,
      mul_nonneg hy' (show 0 ≤ y + 43*x/50 by linarith),
      mul_nonneg hz' (show 0 ≤ 43*x/50 + z by linarith)]
  have h'₁ : 0 ≤ 7*x - 50*y := by linarith
  have h'₂ : 0 ≤ 7*x + 50*y := by linarith
  nlinarith [mul_nonneg h'₁ h'₂]

#print axioms cap_bound
end ProjectorCaps
