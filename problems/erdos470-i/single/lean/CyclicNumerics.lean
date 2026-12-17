module
public import CyclicPrelude

public section

/-! Two constants in the specialization to a single rational ratio. -/
noncomputable section
set_option autoImplicit false
namespace OAI.NumberTheory.Beal.Cyclic.Height
open Real Shape

theorem expense :
    Shape.hex.delta + max 0 (log 3 + budget (15/8)) + log 3/2 ≤ 1.586 := by
  have h3 : log 3 ≤ 1.09862 := by
    apply (Real.log_le_iff_le_exp (by norm_num)).mpr
    apply le_trans _ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 1.09862) 9)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have h15 : log (15/8) ≤ 0.62861 := by
    apply (Real.log_le_iff_le_exp (by norm_num)).mpr
    apply le_trans _ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 0.62861) 8)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have h7 : -log (7/8) ≤ 0.13354 := by
    rw [← log_inv, show (7/8:ℝ)⁻¹ = 8/7 by norm_num]
    apply (Real.log_le_iff_le_exp (by norm_num)).mpr
    apply le_trans _ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 0.13354) 5)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have hd : Shape.hex.delta = log 3/2 := by
    norm_num [Shape.delta, Shape.e, Real.log_sqrt (by norm_num : (0:ℝ) ≤ 3)]
  rw [hd, budget, show (15/8:ℝ)-1 = 7/8 by norm_num]
  rw [add_max, max_add, max_le_iff]
  constructor <;> linarith only [h3, h15, h7]

theorem high_score {c : ℝ} (hc : 55/2 ≤ c) :
    (1463/2000)*c ≤ Shape.score (15/8) (Shape.hex.weightLog true) c (c-1) := by
  have hc0 : 0 ≤ c := by linarith
  have hc1 : 0 ≤ c^2-1 := by nlinarith
  have he8 : (exp (-(log (4/3)/4)/2))^8 = 3/4 := by
    rw [← Real.exp_nat_mul, show ((8:ℕ):ℝ) * (-(log (4/3)/4)/2) = -log (4/3) by
      norm_num; ring, Real.exp_neg, Real.exp_log (by norm_num)]
    norm_num
  have hcomp : c^2 * (1-4/55^2) ≤ c^2-1 := by nlinarith
  have hp : ((1+(1463/2000)*(15/8-1)/2)*c)^8 ≤
      (exp (-(log (4/3)/4)/2)*sqrt (15/8)*sqrt (c^2-1))^8 := by
    rw [mul_pow, mul_pow, mul_pow, he8,
      show (sqrt (15/8))^8 = (15/8:ℝ)^4 by
        rw [show (8:ℕ) = 2*4 by decide, pow_mul, sq_sqrt (by norm_num)],
      show (sqrt (c^2-1))^8 = (c^2-1)^4 by
        rw [show (8:ℕ) = 2*4 by decide, pow_mul, sq_sqrt hc1]]
    calc
      _ ≤ (3/4)*(15/8)^4*(c^2*(1-4/55^2))^4 := by
        rw [mul_pow (c^2), ← pow_mul, show (2:ℕ)*4=8 by decide, mul_comm (c^8), ← mul_assoc]
        exact mul_le_mul_of_nonneg_right (by norm_num) (by positivity)
      _ ≤ _ := by gcongr
  have h := (pow_le_pow_iff_left₀ (by positivity) (by positivity)
    (by decide : (8:ℕ) ≠ 0)).mp hp
  rw [Shape.score, Shape.weightLog, show (c-1)*(2*c-(c-1)) = c^2-1 by ring]
  apply (le_div_iff₀ (by norm_num : (0:ℝ)<15/8-1)).mpr
  linarith only [h]

#print axioms expense
#print axioms high_score
end OAI.NumberTheory.Beal.Cyclic.Height
