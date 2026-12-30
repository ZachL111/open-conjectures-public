import PairScalar

noncomputable section
namespace Nodes1131.Dual
open Finset
variable {Z : Type*} [Fintype Z]

private def residual (t H R δ : Z → ℝ) (β : ℝ) (k : Z) : ℝ :=
  H k * c (t k) * R k + β * (H k * (1/(t k)^2) * (R k + δ k / R k)) -
    2 * β * (H k * b (t k))

/-- Sum the rational comparisons over a complete row. -/
private theorem sum_residual {t H R δ : Z → ℝ} {i j : Z} (hij : i ≠ j)
    (hti : t i = 1) (htj : t j = 0) (ht : Function.Injective t)
    (hH : ∀ k, 0 < H k) (hR : ∀ k, 0 < R k) (hRj : R j = 1)
    (hδ : ∀ k, 0 < δ k) {α γ d Θ : ℝ}
    (hα0 : 0 < α) (hα : α < 1) (hγ : 0 < γ)
    (hδe : ∀ k, δ k * ((1-α*t k)*(1+γ*t k)) = 1)
    (hi : 2 * B α γ * (2 * H i - Θ) ≤
      (d + H i) * R i + B α γ * H i * (R i + δ i / R i)) :
    (-2 * B α γ * Θ - d * R i) + 2 * H j * (1 - B α γ) ≤
      ∑ k, residual t H R δ (B α γ) k := by
  classical
  have hs : ∀ k, (if k = i then -2 * B α γ * Θ - d * R i else 0) +
      (if k = j then 2 * H j * (1 - B α γ) else 0) ≤ residual t H R δ (B α γ) k := by
    intro k
    unfold residual
    by_cases hk : k = i
    · subst k
      simp only [hti, c_one, b_one, hij, if_false, if_true, one_pow, div_one, mul_one]
      linarith only [hi]
    by_cases hkj : k = j
    · subst k
      simp [Ne.symm hij, htj, hRj]
      linarith
    rw [if_neg hk, if_neg hkj]
    have ht0 : t k ≠ 0 := htj ▸ ht.ne hkj
    have ht1 : t k ≠ 1 := hti ▸ ht.ne hk
    have he := ordinary hα0 hα hγ ht0 ht1 (hδ k) (hR k) (hδe k)
    linarith only [mul_le_mul_of_nonneg_left he (hH k).le]
  have h := sum_le_sum (s := univ) (fun k _ => hs k)
  simpa only [sum_add_distrib, sum_ite_eq', mem_univ, if_true] using h

theorem sum_dual {t H R δ : Z → ℝ} {i j : Z} (hij : i ≠ j)
    (hti : t i = 1) (htj : t j = 0) (ht : Function.Injective t)
    (hH : ∀ k, 0 < H k) (hR : ∀ k, 0 < R k) (hRj : R j = 1)
    (hδ : ∀ k, 0 < δ k) {α γ d Θi Θj βj C : ℝ}
    (hα0 : 0 < α) (hα : α < 1) (hγ : 0 < γ)
    (hδe : ∀ k, δ k * ((1-α*t k)*(1+γ*t k)) = 1)
    (hi : 2 * B α γ * (2 * H i - Θi) ≤
      (d + H i) * R i + B α γ * H i * (R i + δ i / R i))
    (hC : C = d * R i + Θj + ∑ k, H k * c (t k) * R k)
    (hL : (∑ k, H k * b (t k)) = βj - Θj + Θi)
    (hr : (∑ k, H k * (1/(t k)^2) * (R k + δ k / R k)) ≤
      βj + (βj - Θj * (α-γ) - H j * (α^2-α*γ+γ^2))) : 0 < C := by
  have hs := sum_residual hij hti htj ht hH hR hRj hδ hα0 hα hγ hδe hi
  unfold residual at hs
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, hL] at hs
  have hl := mul_le_mul_of_nonneg_left hr (B_pos hα hγ).le
  have he := congrArg (fun a => a * Θj) (B_eq hα hγ)
  have hp := mul_pos (mul_pos (show (0:ℝ)<2 by norm_num) (hH j))
    (sub_pos.mpr (B_lt hα hγ))
  have hq := mul_nonneg (mul_pos (B_pos hα hγ) (hH j)).le
    (show 0 ≤ α^2-α*γ+γ^2 by nlinarith [sq_nonneg (α-γ)])
  linarith only [hs, hl, he, hp, hq, hC]

/-- The terminal critical point gives nonnegative coefficients directly. -/
theorem terminal {t H R : Z → ℝ} {i j : Z} {d C : ℝ} (hti : t i = 1)
    (ht : ∀ k, 0 ≤ t k) (hH : ∀ k, 0 < H k) (hR : ∀ k, 0 < R k)
    (hi : 0 < d + H i)
    (hC : C = d * R i + (H j * ∑ k, 1 / t k) + ∑ k, H k * c (t k) * R k) :
    0 < C := by
  have h0 : ∀ k, 0 ≤ H k * c (t k) * R k := fun k =>
    mul_nonneg (mul_nonneg (hH k).le (c_nonneg (ht k))) (hR k).le
  have hs := single_le_sum (f := fun k => H k * c (t k) * R k)
    (fun k _ => h0 k) (mem_univ i)
  rw [hti, c_one] at hs
  have hp : 0 ≤ H j * ∑ k, 1/t k := mul_nonneg (hH j).le
    (sum_nonneg (fun k _ => div_nonneg zero_le_one (ht k)))
  linarith only [mul_pos hi (hR i), hp, hs, hC]

end Nodes1131.Dual
end
