import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
Two finite-dimensional steps and two coefficient estimates in the gap argument.
The coefficient map is arbitrary. Its size bound and the decay of its kernel
must be supplied by the Laurent expansions in the manuscript.
-/

namespace MoserGaps
open Finset Module

/-- One exponent for each coordinate, each strictly below d.
The resulting box is contained in the simplex of total degree at most v*d. -/
abbrev Box (v d : ℕ) := (Fin v → Fin d) → ℚ

/-- With v+1 coordinates and at most C*d^v equations, a nonzero
rational vector kills all the prescribed coefficients. -/
theorem cancel {v d C : ℕ} (hd : C < d)
    (L : Box (v+1) d →ₗ[ℚ] (Fin (C*d^v) → ℚ)) :
    ∃ u, u ≠ 0 ∧ L u = 0 := by
  have h : finrank ℚ (Fin (C*d^v) → ℚ) < finrank ℚ (Box (v+1) d) := by
    simp only [Box, finrank_pi, Fintype.card_fin, Fintype.card_fun, pow_succ]
    rw [mul_comm C]
    exact Nat.mul_lt_mul_of_pos_left hd (pow_pos (by omega) _)
  obtain ⟨u, hu, hne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (LinearMap.ker_ne_bot_of_finrank_lt (f := L) h)
  exact ⟨u, hne, LinearMap.mem_ker.mp hu⟩

/-- A discrete sequence tending to zero eventually vanishes.
A common denominator for all values of a fixed polynomial suffices. -/
theorem discrete {a : ℕ → ℝ} {D : ℝ} (hD : 0 < D)
    (hint : ∀ i, ∃ z : ℤ, D * a i = z)
    (hsmall : ∀ ε : ℝ, 0 < ε → ∃ N, ∀ i ≥ N, |a i| < ε) :
    ∃ N, ∀ i ≥ N, a i = 0 := by
  obtain ⟨N,hN⟩ := hsmall (1/D) (by positivity)
  refine ⟨N, fun i hi => ?_⟩
  obtain ⟨z, hz⟩ := hint i
  have h : |(z : ℝ)| < 1 := by
    rw [← hz, abs_mul, abs_of_pos hD, mul_comm]
    exact (lt_div_iff₀ hD).mp (hN i hi)
  rw [abs_lt] at h
  have hz₁ : (-1 : ℤ) < z := by exact_mod_cast h.1
  have hz₂ : z < 1 := by exact_mod_cast h.2
  have he : z = 0 := by omega
  rw [he, Int.cast_zero] at hz
  exact (mul_eq_zero.mp hz).resolve_left hD.ne'

/-- For the first count use v=3 (four coordinates).
For the second count use v=2 (three coordinates). -/
theorem auxiliary {v d C : ℕ} (hd : C < d)
    (L : Box (v+1) d →ₗ[ℚ] (Fin (C*d^v) → ℚ)) (E : Box (v+1) d → ℕ → ℝ)
    (den : ∀ u, ∃ D : ℝ, 0 < D ∧ ∀ i, ∃ z : ℤ, D * E u i = z)
    (decay : ∀ u, L u = 0 → ∀ ε : ℝ, 0 < ε → ∃ N, ∀ i ≥ N, |E u i| < ε) :
    ∃ u, u ≠ 0 ∧ L u = 0 ∧ ∃ N, ∀ i ≥ N, E u i = 0 := by
  obtain ⟨u, hn, hu⟩ := cancel hd L
  obtain ⟨D,hD,hz⟩ := den u
  exact ⟨u,hn,hu,discrete hD hz (decay u hu)⟩

/-- At a given parameter let a j be the norm of the term of index j+1.
Truncation at the previous index is enough in the hypothesis. -/
theorem contraction (a : ℕ → ℝ) (ha : ∀ i, 0 ≤ a i)
    {θ δ K : ℝ} (hθ : 0 ≤ θ) (hlt : θ < 1) (hd : 0 ≤ δ)
    (hK : K ≤ (1-θ)*δ)
    (step : ∀ n, ∑ j ∈ range n, a j ≤ δ →
      ∑ j ∈ range (n+1), a j ≤ K + ∑ j ∈ range (n+1), a j * θ^(j+1)) :
    ∀ n, ∑ j ∈ range n, a j ≤ δ := by
  intro n
  induction n with
  | zero => simpa using hd
  | succ n ih =>
    have hw : ∑ j ∈ range (n+1), a j * θ^(j+1) ≤ (∑ j ∈ range (n+1), a j) * θ := by
      rw [sum_mul]
      apply sum_le_sum
      intro i _
      have hp := pow_le_pow_of_le_one hθ hlt.le (Nat.le_add_left 1 i)
      rw [pow_one] at hp
      exact mul_le_mul_of_nonneg_left hp (ha i)
    apply le_of_mul_le_mul_left _ (sub_pos.mpr hlt)
    linarith [step n ih]

#print axioms auxiliary
#print axioms contraction

private lemma halfSum (n : ℕ) :
    ∑ i ∈ range n, (1/2 : ℝ)^(i+1) ≤ 1 := by
  have h : ∑ i ∈ range n, (1/2 : ℝ)^(i+1) = 1 - (1/2 : ℝ)^n := by
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ, ih, pow_succ]; ring
  rw [h]
  exact sub_le_self _ (by positivity)

/-- If a reciprocal has geometrically bounded coefficients then so does
the denominator. The recurrence encodes all positive coefficients of
the product being zero, with constant term of the reciprocal equal to one. -/
theorem denominator_bound (b c : ℕ → ℝ) {r : ℝ} (hr : 0 < r)
    (hrec : ∀ n, b (n+1) = -∑ i ∈ range (n+1), c (i+1)*b (n-i))
    (hc : ∀ i, |c (i+1)| * r^(i+1) ≤ (1/2 : ℝ)^(i+1)) :
    ∀ n, |b n| * r^n ≤ |b 0| := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero => simp
    | succ n =>
      rw [hrec, abs_neg]
      calc
        _ ≤ (∑ i ∈ range (n+1), |c (i+1)*b (n-i)|) * r^(n+1) :=
          mul_le_mul_of_nonneg_right (abs_sum_le_sum_abs _ _) (by positivity)
        _ ≤ (∑ i ∈ range (n+1), (1/2 : ℝ)^(i+1)) * |b 0| := by
          rw [sum_mul, sum_mul]
          apply sum_le_sum
          intro i hi
          have hi' := mem_range.mp hi
          have hpow : r^(n+1) = r^(i+1)*r^(n-i) := by rw [← pow_add]; congr 1; omega
          rw [abs_mul, hpow, mul_mul_mul_comm]
          exact mul_le_mul (hc i) (ih (n-i) (by omega)) (by positivity) (by positivity)
        _ ≤ |b 0| := mul_le_of_le_one_left (abs_nonneg _) (halfSum _)

/-- The moment denominator in the derivative identity has a single
positive summand at j=n+1. Even this summand precludes convergence. -/
theorem no_exponential_reciprocal (b c : ℕ → ℝ) {z : ℝ} (hz : 0 < z)
    (hlower : ∀ n : ℕ, ((n : ℝ)+1)^n * z^(n+1) ≤ b n)
    (hrec : ∀ n, b (n+1) = -∑ i ∈ range (n+1), c (i+1)*b (n-i)) :
    ¬ ∃ K : ℝ, 0 < K ∧ ∀ i, |c (i+1)| ≤ K^(i+1) := by
  rintro ⟨K,hK,hc⟩
  let r := 1/(2*K)
  have hr : 0 < r := by unfold r; positivity
  have hkr : K*r = 1/2 := by unfold r; field_simp
  have hu := denominator_bound b c hr hrec (fun i => by
    rw [← hkr, mul_pow]
    exact mul_le_mul_of_nonneg_right (hc i) (by positivity))
  obtain ⟨n,hn⟩ := exists_nat_gt ((1 + |b 0|/z)/(z*r))
  have hnpos : n ≠ 0 := by
    intro hn0
    subst n
    simp only [Nat.cast_zero] at hn
    exact (not_lt_of_ge (by positivity)) hn
  have hg : 1 + |b 0|/z < ((n : ℝ)+1) * (z*r) :=
    ((div_lt_iff₀ (by positivity : 0 < z*r)).mp hn).trans
      (mul_lt_mul_of_pos_right (by linarith) (by positivity))
  have hg' : 1 ≤ ((n : ℝ)+1)*(z*r) := by linarith [show 0 ≤ |b 0|/z by positivity]
  have hv : |b 0|/z < (((n : ℝ)+1)*(z*r))^n :=
    lt_of_lt_of_le (by linarith) (le_self_pow₀ hg' hnpos)
  apply (not_lt_of_ge (hu n))
  calc
    _ < (((n : ℝ)+1)*(z*r))^n * z := (div_lt_iff₀ hz).mp hv
    _ = ((n : ℝ)+1)^n * z^(n+1) * r^n := by rw [mul_pow, mul_pow, pow_succ]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_right ((hlower n).trans (le_abs_self _)) (by positivity)

#print axioms no_exponential_reciprocal

end MoserGaps
