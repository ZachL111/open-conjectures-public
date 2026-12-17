import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Scalar steps for Illumination and the largest additive set. -/
namespace Stability

theorem gap_rescaling (a b gap ratio : ℝ)
    (hgap : 0 ≤ gap) (h : a + gap ≤ b) (hr : 1 ≤ ratio) :
    ratio * a + gap ≤ ratio * b := by
  have hr0 : 0 ≤ ratio := by linarith
  have h1 := mul_le_mul_of_nonneg_left h hr0
  have h2 := mul_nonneg (sub_nonneg.mpr hr) hgap
  nlinarith

theorem local_step (r c next : ℝ)
    (hr : 7 ≤ r) (hc : 28 ≤ c) (hn : next ≤ c+2) :
    next*(r+1)+14 ≤ (4/3)*(c*r+14) := by
  have hprod := mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hc)
  have hstep := mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ r+1 by linarith)
  nlinarith

theorem schedule_step (r c next : ℝ)
    (hr : 29 ≤ r) (hc : 50 ≤ c) (hn : next ≤ c+6) :
    next*(r+1)+14 ≤ (4/3)*(c*r+14) := by
  have hprod := mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hc)
  have hstep := mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ r+1 by linarith)
  nlinarith

theorem prices :
    (4 + 4*8 + 2*5)*(28:ℝ)+14 ≤ (57/128)*(4/3:ℝ)^28 ∧
    (4 + 4*9 + 2*5)*(29:ℝ)+14 ≤ (57/128)*(4/3:ℝ)^29 ∧
    ((3:ℝ)^27+1)/2^27/2^16+((3:ℝ)^28+1)/2^28/2^42/(1-3/4) < 9/10 := by
  constructor
  · norm_num
  constructor <;> norm_num

theorem plotkin_step (a s m : ℝ) (hs : s ≤ 2*a)
    (hc : 2*(m-1)*(a+1) ≤ s*m) (hm : s+2 ≤ m) (hpos : 0 ≤ s) : False := by
  have p := mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ m-1 by linarith)
  nlinarith

theorem parity_step (m : ℕ) (hm : 16 ≤ m) (h : 44*(m-1) ≤ 41*m) : False := by
  omega

#print axioms parity_step
#print axioms gap_rescaling
#print axioms local_step
#print axioms schedule_step
#print axioms prices
#print axioms plotkin_step
end Stability
