import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
A spectral tail bounded below by the inverse radius cannot satisfy a
superlinear recurrence with a scale exponent greater than the reciprocal
of its nonlinear exponent. We use logarithmic radius.
-/

noncomputable section
open Filter Real Topology
namespace SteinhausLattice

lemma exp_power (x p : ℝ) : (exp x) ^ p = exp (x * p) := by
  rw [Real.rpow_def_of_pos (exp_pos _), log_exp]

theorem incompatible (T : ℝ → ℝ) (hzero : Tendsto T atTop (𝓝 0))
    (hlower : ∃ c : ℝ, 0 < c ∧ ∀ x : ℝ, 0 ≤ x → c ≤ exp x * T x)
    {p q C : ℝ} (hp : 1 < p) (hq : 0 < q) (hq' : q ≤ 1) (hs : 1 < q * p)
    (hC : 0 < C) (hupper : ∀ᶠ x : ℝ in atTop, T x ≤ C * T (q * x) ^ p) : False := by
  obtain ⟨c, hc, hcT⟩ := hlower
  let B := max c⁻¹ (C ^ (p - 1)⁻¹)
  have hB : 0 < B := lt_of_lt_of_le (inv_pos.mpr hc) (le_max_left _ _)
  have hl (x : ℝ) (hx : 0 ≤ x) : exp (-x) ≤ B * T x := by
    rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos _)]
    calc
      1 = c⁻¹ * c := (inv_mul_cancel₀ hc.ne').symm
      _ ≤ B * (exp x * T x) := mul_le_mul (le_max_left _ _) (hcT x hx) hc.le hB.le
      _ = _ := by ring
  have hcb : B * C ≤ B ^ p := by
    have he : C ≤ B ^ (p - 1) := by
      have he' := Real.rpow_le_rpow (show 0 ≤ C ^ (p-1)⁻¹ by positivity)
        (show C ^ (p-1)⁻¹ ≤ B from le_max_right _ _) (by linarith : 0 ≤ p - 1)
      rwa [← Real.rpow_mul hC.le, inv_mul_cancel₀ (by linarith : p - 1 ≠ 0), Real.rpow_one] at he'
    have ht := mul_le_mul_of_nonneg_left he hB.le
    rwa [Real.rpow_sub hB, Real.rpow_one, mul_div_cancel₀ _ hB.ne'] at ht
  obtain ⟨x₀,h₀⟩ := eventually_atTop.1 hupper
  have hz : Tendsto (fun x => B * T x) atTop (𝓝 0) := by
    simpa using (tendsto_const_nhds (x := B)).mul hzero
  obtain ⟨b,hb,hb',he⟩ := ((eventually_ge_atTop x₀).and ((eventually_gt_atTop 0).and
    (hz.eventually (gt_mem_nhds (exp_pos (-1)))))).exists

  have it (n : ℕ) : ∃ x ≥ b, B * T x ≤ exp (-((q*p)^n / b * x)) := by
    induction n with
    | zero =>
      refine ⟨b, le_rfl, ?_⟩
      rw [pow_zero, div_mul_cancel₀ _ hb'.ne']
      exact he.le
    | succ n ih =>
      obtain ⟨x, hx, ht⟩ := ih
      have hx' := hb'.trans_le hx
      have hg : x ≤ x / q := (le_div_iff₀ hq).mpr (mul_le_of_le_one_right hx'.le hq')
      refine ⟨x / q, hx.trans hg, ?_⟩
      have hu := h₀ _ (hb.trans (hx.trans hg))
      rw [mul_div_cancel₀ _ hq.ne'] at hu
      have hxT : 0 < B * T x := (exp_pos _).trans_le (hl x hx'.le)
      have hxP : 0 < T x := pos_of_mul_pos_right hxT hB.le
      calc
        _ ≤ B * (C * T x ^ p) := mul_le_mul_of_nonneg_left hu hB.le
        _ ≤ (B * T x) ^ p := by
          rw [Real.mul_rpow hB.le hxP.le, ← mul_assoc]
          exact mul_le_mul_of_nonneg_right hcb (by positivity)
        _ ≤ (exp (-((q*p)^n / b * x))) ^ p :=
          Real.rpow_le_rpow hxT.le ht (by linarith)
        _ = _ := by
          rw [exp_power, pow_succ]
          congr 1
          field_simp
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt b hs
  obtain ⟨x, hx, ht⟩ := it n
  have h := Real.exp_le_exp.mp ((hl x (hb'.le.trans hx)).trans ht)
  have he' := (one_lt_div hb').mpr hn
  nlinarith only [h, mul_lt_mul_of_pos_right he' (hb'.trans_le hx)]

#print axioms incompatible
end SteinhausLattice
