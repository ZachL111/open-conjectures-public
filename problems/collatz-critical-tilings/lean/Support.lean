import Mathlib.Tactic.Linarith

/-! The Laurent support obstruction in the proof of Proposition 2.
Write E = {e/D | S e}. Minimality of D gives the two primitivity
conditions. Coefficients on the left are nonzero, so their exponents
must occur on the right. Every exponent of the g = G summand must occur
on the left or in another summand. If the leading terms are distinct,
the largest exponents must match. No assumption on lower cancellation
beyond these necessary support tests is used. -/

namespace SyracuseSupport

theorem impossible (S : ℤ → Prop) (D d : ℤ) (a G : ℕ)
    (hD : 0 < D) (ha : 1 ≤ a) (hG : a < G) (hd : S d)
    (primitive2 : 2 ∣ D → ∃ e, S e ∧ ¬ 2 ∣ e)
    (primitive3 : 3 ∣ D → ∃ e, S e ∧ ¬ 3 ∣ e)
    (left : ∀ e, S e → ∃ f j, S f ∧ (2:ℤ)^G * e = 2^(j:ℕ) * (D + 3*f))
    (right : ∀ e, S e → (2:ℤ)^G ∣ (D + 3*e) ∨
      ∃ f j, S f ∧ 1 ≤ (j:ℕ) ∧ D + 3*e = 2^j * (D + 3*f))
    (topNeg : D + 3*d < 0 → (2:ℤ)^G * d = D + 3*d)
    (topPos : 0 < D + 3*d → (2:ℤ)^a * d = D + 3*d) : False := by
  have allDvd : ∀ k : ℕ, k ≤ G → ∀ e, S e → (2:ℤ)^k ∣ (D + 3*e) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      intro hk e he
      rcases right e he with h | ⟨f, j, hf, hj, h⟩
      · exact dvd_trans (pow_dvd_pow 2 hk) h
      · rw [h, pow_succ, mul_comm ((2:ℤ)^k)]
        exact mul_dvd_mul (dvd_pow_self 2 (by omega : j ≠ 0))
          (ih (by omega) f hf)
  have oddD : ¬ 2 ∣ D := by
    intro h
    obtain ⟨e, he, hne⟩ := primitive2 h
    have hz := allDvd 1 (by omega) e he
    rw [pow_one] at hz
    omega
  have noZero : D + 3*d ≠ 0 := by
    intro h
    obtain ⟨e, he, hne⟩ := primitive3 (by omega)
    obtain ⟨f, j, _, hf⟩ := left e he
    have hm : (3:ℤ) ∣ 2^G * e := by
      rw [hf]
      exact dvd_mul_of_dvd_right (by omega : (3:ℤ) ∣ D + 3*f) _
    have cancel : ∀ k : ℕ, (3:ℤ) ∣ 2^k * e → (3:ℤ) ∣ e := by
      intro k
      induction k with
      | zero => simp
      | succ k ih =>
        rw [pow_succ, mul_comm ((2:ℤ)^k), mul_assoc]
        intro hh
        apply ih
        omega
    exact hne (cancel G hm)
  rcases lt_or_gt_of_ne noZero with hn | hp
  · have hl : (2:ℤ)^2 ≤ 2^G := pow_le_pow_right₀ (by decide) (by omega)
    have hv := mul_le_mul_of_nonpos_right hl (by omega : d ≤ 0)
    linarith [topNeg hn]
  · have ht := allDvd (a+1) (by omega) d hd
    rw [← topPos hp, pow_succ] at ht
    have htwo := (Int.mul_dvd_mul_iff_left (pow_ne_zero a (by decide : (2:ℤ) ≠ 0))).mp ht
    have hu := allDvd 1 (by omega) d hd
    rw [pow_one] at hu
    omega

#print axioms impossible
end SyracuseSupport
