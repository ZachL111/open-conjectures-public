import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Scalar ingredients for Local constraints and illumination of signed polymatroids. -/
namespace LocalIllumination

theorem extension_rate (b ell next : ℝ)
    (hb : 5 ≤ b) (he : 0 ≤ ell) (hn : next ≤ ell + 1) :
    (28 + 2*next)*(b+1) + 14 ≤ (4/3)*((28+2*ell)*b + 14) := by
  have hprod := mul_nonneg (sub_nonneg.mpr hb) he
  have hstep := mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ b+1 by linarith)
  nlinarith

theorem late_exponent (b ell mass : ℝ)
    (hb : 1 ≤ b) (he : 0 ≤ ell)
    (h : (28+2*ell)*b+14 ≤ (3/2)*mass) :
    2 ≤ mass/4-4*b ∧
    11+(27+2*ell)*b-(3/2)*mass ≤ -b-3 := by
  have hprod := mul_nonneg (show 0 ≤ b by linarith) he
  constructor <;> nlinarith

theorem rate27 :
    (28 + 2*(5:ℝ))*27 + 14 < (3/2)*(19/64)*(4/3 : ℝ)^27 ∧
    (10/3)*(19/64 : ℝ)+(1/2)^27 < 1 := by
  constructor <;> norm_num

theorem failure_count (n successes quota : ℕ)
    (h : successes < quota) (hq : 3*quota ≤ 2*n+2) :
    n < 3*(n-successes) := by omega

theorem conditional_covariance (z w p q : ℝ)
    (h : (z-w)*(p-q) ≥ 0) :
    ((1-z)-(1-w))*(p-q) ≤ 0 := by nlinarith

#print axioms extension_rate
#print axioms late_exponent
#print axioms rate27
#print axioms failure_count
#print axioms conditional_covariance
end LocalIllumination
