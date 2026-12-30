import Absorb

/-! A small exponential envelope in the logarithm of the radius. -/

open Real Filter Topology
namespace Steinhaus

lemma decay_tends {a : ℝ} (ha : 0 < a) :
    Tendsto (decay a) atTop (𝓝 0) :=
  Real.tendsto_exp_atBot.comp (tendsto_id.const_mul_atTop_of_neg (neg_lt_zero.mpr ha))

private lemma small_multiplier {C : ℝ} (hc : 0 < C) :
    ∃ b : ℝ, 0 < b ∧ C * b ^ p ≤ b / 2 := by
  obtain ⟨z, hz⟩ := ((decay_tends (sub_pos.mpr p_gt)).eventually_le_const
    (show (0 : ℝ) < 1 / (2 * C) by positivity)).exists
  refine ⟨decay 1 z, decay_pos _ _, ?_⟩
  have hid : decay 1 z ^ p = decay (p - 1) z * decay 1 z := by
    rw [decay_pow, ← decay_add, sub_add_cancel, one_mul]
  have hh := mul_le_mul_of_nonneg_right ((le_div_iff₀ (by positivity :
    (0 : ℝ) < 2 * C)).mp hz) (decay_pos 1 z).le
  rw [hid]
  nlinarith only [hh]

theorem first_power {m : ℝ → ℝ} (hm : ∀ x, 0 ≤ m x)
    (hlim : Tendsto m atTop (𝓝 0)) (hin : Initial m) :
    ∃ a : ℝ, 0 < a ∧ Power m a := by
  obtain ⟨C, δ, hC, hδ, hs⟩ := hin.recurrence hm
  obtain ⟨b, hb, hsmall⟩ := small_multiplier hC
  have herr : ∀ᶠ x in atTop, C * decay (δ / 2) x ≤ b / 2 :=
    ((decay_tends (half_pos hδ)).const_mul C).eventually_le_const (by
      rw [mul_zero]
      exact half_pos hb)
  have hbase := hlim.eventually_le_const (mul_pos hb (Real.exp_pos (-1)))
  obtain ⟨X, hX⟩ := eventually_atTop.mp (hs.and (herr.and hbase))
  let Y := max 1 X
  have hYX : X ≤ Y := le_max_right _ _
  have hY : 0 < Y := lt_of_lt_of_le zero_lt_one (le_max_left _ _)
  let a := min (δ / 2) (1 / (3 * Y))
  have ha : 0 < a := lt_min (half_pos hδ) (by positivity)
  have hstart : ∀ x, Y ≤ x → x ≤ 3 * Y → m x ≤ b * decay a x := by
    intro x hxy hxt
    have hh : a * x ≤ 1 :=
      (mul_le_mul_of_nonneg_left hxt ha.le).trans
        ((le_div_iff₀ (by positivity : 0 < 3 * Y)).mp (min_le_right _ _))
    refine (hX x (hYX.trans hxy)).2.2.trans ?_
    exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by linarith)) hb.le
  have hstep : ∀ x, Y ≤ x → m (0.35 * x) ≤ b * decay a (0.35 * x) →
      m x ≤ b * decay a x := by
    intro x hxy hlow
    have hx : 0 ≤ x := hY.le.trans hxy
    obtain ⟨hrec, herr', _⟩ := hX x (hYX.trans hxy)
    have hpow : decay a (0.35 * x) ^ p ≤ decay a x := by
      rw [decay_pow]
      apply Real.exp_le_exp.mpr
      unfold p
      nlinarith only [mul_nonneg ha.le hx]
    have hmain : C * m (0.35 * x) ^ p ≤ (b / 2) * decay a x := by
      apply le_trans (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow
        (hm _) hlow p_pos.le) hC.le)
      rw [Real.mul_rpow hb.le (decay_pos a _).le, ← mul_assoc]
      exact mul_le_mul hsmall hpow (Real.rpow_nonneg (decay_pos _ _).le _) (half_pos hb).le
    have he : C * decay δ x ≤ (b / 2) * decay a x := by
      have hdel : δ = δ / 2 + δ / 2 := by ring
      conv_lhs => rw [hdel, decay_add, ← mul_assoc]
      exact mul_le_mul herr' (decay_mono hx (min_le_left _ _)) (decay_pos _ _).le
        (half_pos hb).le
    rw [mul_add] at hrec
    linarith only [hrec, hmain, he]
  have hblock (n : ℕ) : ∀ x, Y ≤ x → x ≤ 2 ^ n * (3 * Y) → m x ≤ b * decay a x := by
    induction n with
    | zero =>
      simpa only [pow_zero, one_mul] using hstart
    | succ n ih =>
      intro x hx hx'
      by_cases hsmallx : x ≤ 3 * Y
      · exact hstart x hx hsmallx
      apply hstep x hx
      apply ih
      · linarith
      · rw [pow_succ] at hx'
        linarith [hY.le.trans hx]
  refine ⟨a, ha, b, hb, ?_⟩
  filter_upwards [eventually_ge_atTop Y] with x hx
  have htop : Tendsto (fun n : ℕ => (2 : ℝ) ^ n * (3 * Y)) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)).atTop_mul_const
      (by positivity)
  obtain ⟨n, hn⟩ := (htop.eventually (eventually_ge_atTop x)).exists
  exact hblock n x hx hn

end Steinhaus
