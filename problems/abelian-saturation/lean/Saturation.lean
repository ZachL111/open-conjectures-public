import BinaryAudit
import TernarySolution

/-! Closed checks against the two statements, with no extra hypotheses. -/
theorem binary_rates :
    ∀ f : ℕ → ℝ, Monotone f → (∀ n, 0 ≤ f n) →
    ((∃ w : ℕ → Fin 2, ∃ c : ℝ, 0 < c ∧ ∀ a n : ℕ, 0 < n →
       c * f n ≤ BinarySaturation.score w a n) ↔
      Summable (fun k : ℕ => f (2 ^ k) / ((2 : ℝ) ^ k) ^ 2)) :=
  BinarySaturation.exact_criterion

theorem ternary_quadratic :
    ∃ w : ℕ → Fin 3, ∀ a n : ℕ, n^2 ≤ 2^44 * (Abelian.distinctCounts w a n).card :=
  Abelian.solved

#print axioms binary_rates
#print axioms ternary_quadratic
#print axioms BinarySaturation.no_quadratic
