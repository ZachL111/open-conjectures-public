import Seed

/-! Uniformly increasing the decay exponent and summing the dyadic moment. -/

open Real Filter Topology
namespace Steinhaus

/-- The scalar consistency checks in the quadratic strip and the reverse smoothing steps.
They are stated separately from the analytic estimates which use them. -/
theorem parameter_margins :
    (131 / 208 : ℝ) < 0.63 ∧
    (0.63 : ℝ) < 1 - 0.369 ∧
    (0.35 : ℝ) * p > 1 ∧
    (0.15 : ℝ) / 0.48 < 0.328 ∧
    (1 / 3 : ℝ) + 0.001 + 0.664 < 1 ∧
    -0.999 + 0.075 * p + 0.48 * (2 - p / 6) < 0 ∧
    (-0.999 : ℝ) + 2 * 0.48 < 0 ∧
    (0.425 : ℝ) < 1 - 0.236 / 0.328 + 0.15 ∧
    (0.385 : ℝ) < 1 - 0.278 / 0.328 + 0.236 ∧
    (0.328 : ℝ) < 1 - 0.311 / 0.328 + 0.278 := by
  norm_num [p]

lemma errors_bound {a x : ℝ} (ha : a ≤ 2.01) (hx : 0 ≤ x) :
    errors (0.369 * a) x ≤ 5 * decay (1.003 * a) x := by
  have h₁ : 1.003 * a ≤ 1.8 + 0.99 * (0.369 * a) := by linarith
  have h₂ : 1.003 * a ≤ 0.425 + 2.15 * (0.369 * a) := by linarith
  have h₃ : 1.003 * a ≤ 0.385 + 2.236 * (0.369 * a) := by linarith
  have h₄ : 1.003 * a ≤ 0.328 + 2.278 * (0.369 * a) := by linarith
  have h₅ : 1.003 * a ≤ 0.311 + 2.311 * (0.369 * a) := by linarith
  unfold errors
  linarith only [decay_mono hx h₁, decay_mono hx h₂, decay_mono hx h₃,
    decay_mono hx h₄, decay_mono hx h₅]

lemma power_improves {m : ℝ → ℝ} (hr : Refined m) {a : ℝ}
    (ha : 0 < a) (ha' : a ≤ 2.01) (hp : Power m a) : Power m (1.003 * a) := by
  obtain ⟨C, hc, he⟩ := hr a ha ha' hp
  refine ⟨(2 * C) ^ p + 10 * C, by positivity, ?_⟩
  filter_upwards [he, eventually_ge_atTop (0 : ℝ)] with x hx h0
  have he' : 0 ≤ errors (0.369 * a) x := by unfold errors decay; positivity
  rw [add_mul]
  rcases hx.alternative hc he' with h | h
  · refine h.trans (le_trans ?_ (le_add_of_nonneg_right
      (mul_nonneg (by positivity) (decay_pos _ _).le)))
    rw [Real.mul_rpow (by positivity) (decay_pos _ _).le, decay_pow]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    apply decay_mono h0
    unfold p
    linarith
  · refine h.trans (le_trans ?_ (le_add_of_nonneg_left
      (mul_nonneg (by positivity) (decay_pos _ _).le)))
    linarith only [mul_le_mul_of_nonneg_left (errors_bound ha' h0) hc.le]

theorem beyond_two {m : ℝ → ℝ} (hm : ∀ x, 0 ≤ m x)
    (hlim : Tendsto m atTop (𝓝 0)) (hi : Initial m) (hr : Refined m) :
    ∃ a : ℝ, 2 < a ∧ Power m a := by
  obtain ⟨a, ha, hp⟩ := first_power hm hlim hi
  by_contra h
  have hcap {b : ℝ} (hb : Power m b) : b ≤ 2 :=
    le_of_not_gt fun h' => h ⟨b, h', hb⟩
  have induct (n : ℕ) : Power m (1.003 ^ n * a) := by
    induction n with
    | zero => simpa only [pow_zero, one_mul] using hp
    | succ n ih =>
      rw [pow_succ', mul_assoc]
      exact power_improves hr (by positivity) (le_trans (hcap ih) (by norm_num)) ih
  have ht : Tendsto (fun n : ℕ => (1.003 : ℝ) ^ n * a) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 1.003)).atTop_mul_const ha
  obtain ⟨n, hn⟩ := (ht.eventually (eventually_gt_atTop 2)).exists
  exact not_lt_of_ge (hcap (induct n)) hn

lemma second_moment {m : ℝ → ℝ} (hm : ∀ x, 0 ≤ m x)
    {a : ℝ} (ha : 2 < a) (hp : Power m a) :
    Summable (fun n : ℕ => (4 : ℝ) ^ n * m (n * log 2)) := by
  obtain ⟨C, hc, he⟩ := hp
  have hl : 0 < log 2 := log_pos (by norm_num)
  let q := (4 : ℝ) * exp (-a * log 2)
  have hq : q < 1 := by
    have h4 : (4 : ℝ) = exp (log 2 + log 2) := by
      rw [exp_add, exp_log (by norm_num)]
      norm_num
    unfold q
    rw [h4, ← exp_add, exp_lt_one_iff]
    nlinarith only [mul_pos (sub_pos.mpr ha) hl]
  have hsum := (summable_geometric_of_lt_one (show 0 ≤ q by unfold q; positivity)
    hq).mul_left C
  refine Summable.of_norm_bounded_eventually hsum ?_
  rw [Nat.cofinite_eq_atTop]
  have ht : Tendsto (fun n : ℕ => (n : ℝ) * log 2) atTop atTop :=
    tendsto_natCast_atTop_atTop.atTop_mul_const hl
  filter_upwards [ht.eventually he] with n hn
  change m (n * log 2) ≤ C * decay a (n * log 2) at hn
  rw [Real.norm_of_nonneg (mul_nonneg (by positivity) (hm _))]
  refine (mul_le_mul_of_nonneg_left hn (show 0 ≤ (4 : ℝ) ^ n by positivity)).trans ?_
  unfold q decay
  rw [mul_pow, ← Real.exp_nat_mul, show -a * (n * log 2) = n * (-a * log 2) by ring]
  exact le_of_eq (by ring)

theorem scalar_bootstrap (m : ℝ → ℝ) (hm : ∀ x, 0 ≤ m x)
    (hlim : Tendsto m atTop (𝓝 0)) (hi : Initial m) (hr : Refined m) :
    Conclusion m := by
  obtain ⟨a, ha, hp⟩ := beyond_two hm hlim hi hr
  exact ⟨⟨a, ha, hp⟩, second_moment hm ha hp⟩

#print axioms scalar_bootstrap
#print axioms parameter_margins

end Steinhaus
