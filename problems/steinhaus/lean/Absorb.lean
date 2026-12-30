import TailData

/-! Absorbing the subquadratic term and extracting the first recurrence. -/

open Real Filter Topology
namespace Steinhaus

lemma p_gt : 1 < p := by norm_num [p]

lemma p_pos : 0 < p := lt_trans zero_lt_one p_gt

lemma decay_pos (a x : ℝ) : 0 < decay a x := Real.exp_pos _

lemma decay_mono {a b x : ℝ} (hx : 0 ≤ x) (h : a ≤ b) :
    decay b x ≤ decay a x := by
  exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg h) hx)

lemma decay_pow (a x z : ℝ) :
    decay a x ^ z = decay (a * z) x := by
  unfold decay
  rw [← Real.exp_mul]
  congr 1
  ring

lemma decay_add (a b x : ℝ) :
    decay (a + b) x = decay a x * decay b x := by
  unfold decay
  rw [← Real.exp_add]
  congr 1
  ring

lemma Pairing.alternative {C A B t : ℝ} (est : Pairing C A B t)
    (hC : 0 < C) (hB : 0 ≤ B) :
    t ≤ (2 * C * A) ^ p ∨ t ≤ 2 * C * B := by
  by_cases h : t ≤ 2 * C * B
  · exact Or.inr h
  left
  have hlo := le_of_not_ge h
  have ht : 0 < t := lt_of_le_of_lt (by positivity) (lt_of_not_ge h)
  have hhalf : t ^ 2 ≤ 2 * C * A * t ^ ((2 : ℝ) - p⁻¹) := by
    unfold Pairing at est
    nlinarith only [est, mul_le_mul_of_nonneg_right hlo ht.le]
  have hlin : t ^ p⁻¹ ≤ 2 * C * A := by
    apply le_of_mul_le_mul_right _ (Real.rpow_pos_of_pos ht ((2 : ℝ) - p⁻¹))
    rw [← Real.rpow_add ht, add_sub_cancel, Real.rpow_two]
    exact hhalf
  have hh := Real.rpow_le_rpow (Real.rpow_pos_of_pos ht p⁻¹).le hlin p_pos.le
  rwa [Real.rpow_inv_rpow ht.le p_pos.ne'] at hh

lemma Initial.recurrence {m : ℝ → ℝ} (hin : Initial m)
    (hm : ∀ x : ℝ, 0 ≤ m x) :
    ∃ C δ : ℝ, 0 < C ∧ 0 < δ ∧ ∀ᶠ x in atTop,
      m x ≤ C * ((m (0.35 * x)) ^ p + decay δ x) := by
  obtain ⟨C, δ, hc, hd, h⟩ := hin
  let D := min δ 0.15
  let K := (4 * C) ^ p + 2 * C
  have hK : 0 < K := by unfold K; positivity
  have hD : 0 < D := lt_min hd (by norm_num)
  refine ⟨K, D, hK, hD, ?_⟩
  filter_upwards [h, eventually_ge_atTop (0:ℝ)] with x hx h0
  have hy := hm (0.35 * x)
  have he := (decay_pos δ x).le
  have hsum : 0 ≤ (m (0.35 * x)) ^ p + decay D x :=
    add_nonneg (Real.rpow_nonneg hy _) (decay_pos _ _).le
  rcases hx.alternative hc (decay_pos _ _).le with h1 | h2
  · have hmax := max_le_iff.mp (le_refl (max (m (0.35 * x)) (decay δ x)))
    have hm' : 0 ≤ max (m (0.35 * x)) (decay δ x) := hy.trans hmax.1
    have aux : max (m (0.35 * x)) (decay δ x) ^ p ≤
        (m (0.35 * x)) ^ p + decay D x := by
      rcases le_total (decay δ x) (m (0.35 * x)) with hg | hl
      · rw [max_eq_left hg]
        exact le_add_of_nonneg_right (decay_pos _ _).le
      rw [max_eq_right hl, decay_pow]
      have hpd : D ≤ δ * p :=
        (min_le_left _ _).trans (le_mul_of_one_le_right hd.le p_gt.le)
      exact (decay_mono h0 hpd).trans (le_add_of_nonneg_left (Real.rpow_nonneg hy p))
    refine h1.trans ?_
    calc
      _ ≤ (4 * C * max (m (0.35 * x)) (decay δ x)) ^ p := by
        apply Real.rpow_le_rpow (by positivity) _ p_pos.le
        nlinarith only [mul_le_mul_of_nonneg_left hmax.1 hc.le,
          mul_le_mul_of_nonneg_left hmax.2 hc.le]
      _ = (4 * C) ^ p * max (m (0.35 * x)) (decay δ x) ^ p :=
        Real.mul_rpow (by positivity) hm'
      _ ≤ _ := mul_le_mul (le_add_of_nonneg_right (by positivity)) aux
        (Real.rpow_nonneg hm' _) hK.le
  · have hD' : D ≤ 0.15 := min_le_right _ _
    exact h2.trans (mul_le_mul (le_add_of_nonneg_left (by positivity))
      ((decay_mono h0 hD').trans (le_add_of_nonneg_left (Real.rpow_nonneg hy _)))
      (decay_pos _ _).le hK.le)

end Steinhaus
