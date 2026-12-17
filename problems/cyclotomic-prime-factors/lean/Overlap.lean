import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Finite overlap estimate for the progression sieve.

The index set J may contain pairs (cell, progression). A function f j is the
normalized progression indicator on that cell. The hypotheses on the pair
correlations and the loss of sieve conditions are separate analytic inputs. -/

namespace CyclotomicOverlap

open Finset

variable {ι κ : Type*} (P : Finset ι) (J : Finset κ)
  (μ : ι → ℝ) (v : κ → ℝ) (f : κ → ι → ℝ) (K : κ → κ → ℝ) (R : ℝ)

theorem weighted_square
    (hv : ∀ j ∈ J, 0 ≤ v j)
    (hpair : ∀ j ∈ J, ∀ k ∈ J, ∑ p ∈ P, μ p * (f j p * f k p) ≤ K j k)
    (hrow : ∀ j ∈ J, ∑ k ∈ J, v k * K j k ≤ R) :
    ∑ p ∈ P, μ p * (∑ j ∈ J, v j * f j p)^2 ≤ R * ∑ j ∈ J, v j := by
  have expand (p : ι) :
      μ p * (∑ j ∈ J, v j * f j p)^2 =
        ∑ j ∈ J, ∑ k ∈ J, (v j * v k) * (μ p * (f j p * f k p)) := by
    rw [sq, sum_mul, mul_sum]
    refine sum_congr rfl fun j _ => ?_
    rw [mul_sum, mul_sum]
    exact sum_congr rfl fun k _ => by ring
  simp_rw [expand]
  rw [sum_comm, mul_comm R, sum_mul]
  refine sum_le_sum fun j hj => ?_
  rw [sum_comm]
  calc
    _ ≤ ∑ k ∈ J, v j * (v k * K j k) := by
      refine sum_le_sum fun k hk => ?_
      rw [← mul_sum, ← mul_assoc]
      exact mul_le_mul_of_nonneg_left (hpair j hj k hk) (mul_nonneg (hv j hj) (hv k hk))
    _ ≤ v j * R := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (hrow j hj) (hv j hj)

/-- In the application P consists only of the free primes. The bound on the
other primes is absorbed in hbudget. Constants can be incorporated in f and K. -/
theorem weighted_absorption
    (hv : ∀ j ∈ J, 0 ≤ v j)
    (hpair : ∀ j ∈ J, ∀ k ∈ J, ∑ p ∈ P, μ p * (f j p * f k p) ≤ K j k)
    (hrow : ∀ j ∈ J, ∑ k ∈ J, v k * K j k ≤ R)
    (hμ : ∀ p ∈ P, 0 ≤ μ p) (hR : 0 < R) (W : ℝ)
    (hbudget : (3/4 : ℝ) * (∑ j ∈ J, v j) ≤
      W + ∑ p ∈ P, μ p * (∑ j ∈ J, v j * f j p)) :
    (∑ j ∈ J, v j) ≤ 2 * (W + R * ∑ p ∈ P, μ p) := by
  have hsq := weighted_square P J μ v f K R hv hpair hrow
  have young :
      4 * R * (∑ p ∈ P, μ p * (∑ j ∈ J, v j * f j p)) ≤
      4 * R^2 * (∑ p ∈ P, μ p) +
      ∑ p ∈ P, μ p * (∑ j ∈ J, v j * f j p)^2 := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun p hp => ?_
    have h := mul_nonneg (hμ p hp) (sq_nonneg (2*R - ∑ j ∈ J, v j * f j p))
    linarith only [h]
  have hs := mul_le_mul_of_nonneg_left hbudget hR.le
  apply le_of_mul_le_mul_left _ hR
  linarith only [hs, hsq, young]

#print axioms weighted_square
#print axioms weighted_absorption

end CyclotomicOverlap
