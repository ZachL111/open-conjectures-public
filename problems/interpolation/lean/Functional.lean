import Objective
import Mathlib.LinearAlgebra.Lagrange

/-!
# Two representations of the same integral

The last theorem uses exactly the embedding and Lagrange-basis expression
of the Formal Conjectures statement for Erdős 1131.
-/

namespace Nodes1131
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem basis_eval_eq_cardPoly (x : ι → ℝ) (q : ι) (t : ℝ) :
    (Lagrange.basis univ x q).eval t = cardPoly x q t := by
  unfold Lagrange.basis cardPoly omitP
  rw [Polynomial.eval_prod, ← prod_div_distrib]
  apply prod_congr rfl
  intro i _
  simp only [Lagrange.basisDivisor, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_sub, Polynomial.eval_X, div_eq_mul_inv, mul_comm]

theorem integralSum_eq_objective (x : ι → ℝ) :
    integralSum x = objective x := by
  have hc (i : ι) : Continuous (cardPoly x i) := by
    have hp : Continuous (omitP x i) :=
      continuous_finsetProd _ (f:=fun j t => t-x j)
        (fun _ _ => continuous_id.sub continuous_const)
    exact hp.div_const _
  unfold integralSum objective
  rw [intervalIntegral.integral_finsetSum (f:=fun i t => (cardPoly x i t)^2)
    (fun i _ => ((hc i).pow 2).intervalIntegrable _ _)]
  apply sum_congr rfl
  intro i _
  unfold cardPoly nodeQ momentC
  simp_rw [div_pow]
  rw [intervalIntegral.integral_div]
  ring

theorem lagrange_integral_eq_integralSum (x : ι → ℝ) :
    (∫ t in (-1:ℝ)..1, ∑ q, ((Lagrange.basis univ x q).eval t)^2) =
      integralSum x := by
  simp only [basis_eval_eq_cardPoly,integralSum]

theorem functional_eq_objective {n : ℕ} (x : Fin n ↪ ℝ) :
    (∫ t in (-1:ℝ)..1, ∑ q : Fin n,
      ((Lagrange.basis univ (x : Fin n → ℝ) q).eval t)^2) =
      objective (x : Fin n → ℝ) := by
  rw [lagrange_integral_eq_integralSum, integralSum_eq_objective]

#print axioms functional_eq_objective
end Nodes1131
