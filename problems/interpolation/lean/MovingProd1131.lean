import NodeQ1131
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-!
The integrands here are polynomials. We can differentiate their integrals
by finite induction on the number of factors, without an interchange of limits.
-/
noncomputable section
open Finset
namespace Nodes1131.Moment
variable {ι : Type*}

def p (s : Finset ι) (x : ι → ℝ) (t : ℝ) := ∏ j ∈ s, (t - x j)

theorem cp (s : Finset ι) (x : ι → ℝ) : Continuous (p s x) :=
  continuous_finsetProd s fun _ _ => continuous_id.sub continuous_const

section Finite
variable [DecidableEq ι]

def dp (s : Finset ι) (x u : ι → ℝ) (t : ℝ) := ∑ j ∈ s, u j * p (s.erase j) x t

theorem cdp (s : Finset ι) (x u : ι → ℝ) : Continuous (dp s x u) :=
  continuous_finsetSum s fun _ _ => continuous_const.mul (cp _ x)

theorem p_deriv (s : Finset ι) (x : ι → ℝ) (t : ℝ) :
    HasDerivAt (p s x) (dp s x (fun _ => 1) t) t := by
  have h (j : ι) (_ : j ∈ s) :
      HasDerivAt (fun t => t - x j) (1:ℝ) t :=
    (hasDerivAt_id' t).sub_const _
  apply (HasDerivAt.fun_finsetProd h).congr_deriv
  simp [dp, p, smul_eq_mul]

theorem p_insert {s : Finset ι} {a : ι} (ha : a ∉ s) (x : ι → ℝ) (t : ℝ) :
    p (insert a s) x t = (t - x a) * p s x t := by simp [p, ha]

theorem dp_insert {s : Finset ι} {a : ι} (ha : a ∉ s) (x u : ι → ℝ) (t : ℝ) :
    dp (insert a s) x u t = u a * p s x t + (t - x a) * dp s x u t := by
  unfold dp
  rw [sum_insert ha, erase_insert ha, mul_sum]
  congr 1
  refine sum_congr rfl ?_
  intro j hj
  have jne : j ≠ a := fun e => ha (e ▸ hj)
  have hna : a ∉ s.erase j := fun h => ha (mem_of_mem_erase h)
  rw [erase_insert_of_ne jne.symm, p_insert hna]
  ring

end Finite

theorem int_split {A B : ℝ → ℝ} (hA : Continuous A) (hB : Continuous B) (c : ℝ) :
    (∫ t in (-1:ℝ)..1, A t * ((t-c)*B t)) =
      (∫ t in (-1:ℝ)..1, (A t*t)*B t) - c * ∫ t in (-1:ℝ)..1, A t*B t := by
  have eq (t : ℝ) : A t * ((t-c)*B t) = (A t*t)*B t - c*(A t*B t) := by ring
  simp_rw [eq]
  rw [intervalIntegral.integral_sub, intervalIntegral.integral_const_mul]
  · exact ((hA.mul continuous_id').mul hB).intervalIntegrable _ _
  · exact (continuous_const.mul (hA.mul hB)).intervalIntegrable _ _

theorem dint_split {A B D : ℝ → ℝ}
    (hA : Continuous A) (hB : Continuous B) (hD : Continuous D) (c d : ℝ) :
    (∫ t in (-1:ℝ)..1, A t * (d * B t + (t-c)*D t)) =
      d * (∫ t in (-1:ℝ)..1, A t*B t) +
      ((∫ t in (-1:ℝ)..1, (A t*t)*D t) - c * ∫ t in (-1:ℝ)..1, A t*D t) := by
  have eq (t : ℝ) : A t * (d * B t + (t-c)*D t) =
      d*(A t*B t) + A t * ((t-c)*D t) := by ring
  simp_rw [eq]
  rw [intervalIntegral.integral_add, intervalIntegral.integral_const_mul, int_split hA hD]
  · exact (continuous_const.mul (hA.mul hB)).intervalIntegrable _ _
  · exact (hA.mul ((continuous_id'.sub continuous_const).mul hD)).intervalIntegrable _ _

variable [Fintype ι]

structure Good (g : (ι → ℝ) → ℝ → ℝ)
    (d : (ι → ℝ) → (ι → ℝ) → ℝ → ℝ) : Prop where
  cg : ∀ x, Continuous (g x)
  cd : ∀ x u, Continuous (d x u)
  smooth : ∀ {A : ℝ → ℝ}, Continuous A →
    ContDiff ℝ 2 (fun x => ∫ t in (-1:ℝ)..1, A t * g x t)
  deriv : ∀ x u {A : ℝ → ℝ}, Continuous A →
    HasDerivAt (fun h => ∫ t in (-1:ℝ)..1, A t * g (line x u h) t)
      (-(∫ t in (-1:ℝ)..1, A t * d x u t)) 0

variable {g : (ι → ℝ) → ℝ → ℝ} {d : (ι → ℝ) → (ι → ℝ) → ℝ → ℝ}

theorem Good.step (hg : Good g d) (a : ι) :
    Good (fun x t => (t-x a)*g x t) (fun x u t => u a*g x t+(t-x a)*d x u t) where
  cg x := (continuous_id'.sub continuous_const).mul (hg.cg x)
  cd x u := (continuous_const.mul (hg.cg x)).add
    ((continuous_id'.sub continuous_const).mul (hg.cd x u))
  smooth {A} hA := by
    simp_rw [int_split hA (hg.cg _)]
    exact (hg.smooth (hA.mul continuous_id')).sub ((contDiff_apply ℝ ℝ a).mul (hg.smooth hA))
  deriv x u {A} hA := by
    simp_rw [int_split hA (hg.cg _), dint_split hA (hg.cg _) (hg.cd _ _)]
    apply ((hg.deriv x u (hA.mul continuous_id')).fun_sub
      ((line_deriv x u a).fun_mul (hg.deriv x u hA))).congr_deriv
    simp only [line_at_zero, Pi.mul_apply]
    ring


variable [DecidableEq ι]

theorem Good.mulP (hg : Good g d) (s : Finset ι) :
    Good (fun x t => p s x t * g x t)
      (fun x u t => dp s x u t * g x t + p s x t * d x u t) := by
  induction s using Finset.induction_on with
  | empty => simpa [dp, p] using hg
  | @insert a s ha ih =>
    have e1 : (fun x t => p (insert a s) x t * g x t) =
        (fun x t => (t-x a) * (p s x t * g x t)) := by
      funext x t
      rw [p_insert ha, mul_assoc]
    have e2 : (fun x u t => dp (insert a s) x u t * g x t +
          p (insert a s) x t * d x u t) =
        (fun x u t => u a * (p s x t * g x t) +
          (t-x a) * (dp s x u t * g x t + p s x t * d x u t)) := by
      funext x u t
      rw [dp_insert ha, p_insert ha]
      ring
    rw [e1, e2]
    exact ih.step a

theorem goodP (s : Finset ι) : Good (p s) (dp s) := by
  have hg : Good (fun (_ : ι → ℝ) _ => 1) (fun _ _ _ => 0) := by
    constructor
    · exact fun _ => continuous_const
    · exact fun _ _ => continuous_const
    · exact fun _ => contDiff_const
    · intro x u A _
      simp only [mul_zero, intervalIntegral.integral_zero, neg_zero]
      exact hasDerivAt_const _ _
  simpa using hg.mulP s

def pair (s v : Finset ι) (x : ι → ℝ) : ℝ :=
  ∫ t in (-1:ℝ)..1, p s x t * p v x t

def flux (s v : Finset ι) (x u : ι → ℝ) : ℝ :=
  ∫ t in (-1:ℝ)..1, dp s x u t * p v x t + p s x t * dp v x u t

theorem pair_smooth (s v : Finset ι) : ContDiff ℝ 2 (pair s v) := by
  unfold pair
  simpa using ((goodP v).mulP s).smooth (continuous_const (y := (1:ℝ)))

theorem pair_deriv (s v : Finset ι) (x u : ι → ℝ) :
    HasDerivAt (fun h => pair s v (line x u h)) (-flux s v x u) 0 := by
  simpa [pair, flux] using ((goodP v).mulP s).deriv x u (continuous_const (y := (1:ℝ)))

omit [Fintype ι] in
theorem flux_constant (s v : Finset ι) (x : ι → ℝ) :
    flux s v x (fun _ => 1) = p s x 1 * p v x 1 - p s x (-1) * p v x (-1) :=
  intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => (p_deriv s x t).fun_mul (p_deriv v x t))
    ((((cdp s x _).mul (cp v x)).add ((cp s x).mul (cdp v x _))).intervalIntegrable _ _)

end Nodes1131.Moment
