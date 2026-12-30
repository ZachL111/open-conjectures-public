import Objective
import Stationary
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.ContDiff.Operations

noncomputable section
open Finset
namespace Nodes1131
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ}

omit [Fintype ι] [DecidableEq ι] in
theorem line_deriv (x u : ι → ℝ) (i : ι) :
    HasDerivAt (fun t => line x u t i) (u i) 0 := by
  simpa [line] using ((hasDerivAt_id' (0:ℝ)).mul_const (u i)).const_add (x i)

omit [Fintype ι] [DecidableEq ι] in
theorem line_at_zero (x u : ι → ℝ) : line x u 0 = x := by
  funext i
  simp [line]

theorem omitP_deriv (hx : Function.Injective x) (u : ι → ℝ) (i : ι) :
    HasDerivAt (fun t => omitP (line x u t) i (line x u t i))
      (omitP x i (x i) * ∑ j, slope x u i j) 0 := by
  have h (j : ι) (_ : j ∈ univ.erase i) :
      HasDerivAt (fun t => line x u t i - line x u t j) (u i-u j) 0 :=
    (line_deriv x u i).sub (line_deriv x u j)
  apply (HasDerivAt.fun_finsetProd h).congr_deriv
  rw [← add_sum_erase _ (slope x u i) (mem_univ i)]
  have hi : slope x u i i = 0 := by simp [slope]
  rw [hi, zero_add, mul_sum]
  refine sum_congr rfl ?_
  intro j hj
  have hne := sub_ne_zero.mpr (hx.ne (mem_erase.mp hj).1.symm)
  simp only [line_at_zero, smul_eq_mul, omitP, slope]
  rw [← prod_erase_mul _ (fun k => x i-x k) hj, mul_assoc, mul_div_cancel₀ _ hne]

theorem nodeQ_deriv (hx : Function.Injective x) (u : ι → ℝ) (i : ι) :
    HasDerivAt (fun t => nodeQ (line x u t) i)
      (-2 * nodeQ x i * ∑ j, slope x u i j) 0 := by
  have h := (omitP_deriv hx u i).fun_pow 2
  have he : omitP (line x u 0) i (line x u 0 i)^2 ≠ 0 := by
    rw [line_at_zero]
    exact pow_ne_zero _ (omitNe hx i)
  apply ((hasDerivAt_const (0:ℝ) (1:ℝ)).fun_div h he).congr_deriv
  norm_num [line_at_zero, nodeQ]
  have hne := omitNe hx i
  field_simp

theorem nodeQ_smooth (hx : Function.Injective x) (i : ι) :
    ContDiffAt ℝ 2 (fun y => nodeQ y i) x := by
  have hp : ContDiff ℝ 2 (fun y : ι → ℝ => omitP y i (y i)) := by
    unfold omitP
    generalize univ.erase i = s
    induction s using Finset.induction_on with
    | empty => simpa using (contDiff_const (c := (1:ℝ)) :
        ContDiff ℝ 2 (fun _ : ι → ℝ => (1:ℝ)))
    | @insert j s hj ih =>
      simp only [prod_insert hj]
      exact ((contDiff_apply ℝ ℝ i).sub (contDiff_apply ℝ ℝ j)).mul ih
  exact (contDiffAt_const (c := (1:ℝ))).div (hp.contDiffAt.pow 2) (pow_ne_zero _ (omitNe hx i))

end Nodes1131
