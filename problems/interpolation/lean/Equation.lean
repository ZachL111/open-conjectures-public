import Integral1131
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-!
# A rational system with fixed endpoints
The defining expressions require only rational arithmetic on the nodes.
Off the diagonal, all denominators are nonzero under the order constraints.
-/
noncomputable section
namespace Nodes1131
open Finset
variable {ι : Type*} [DecidableEq ι]

def monomialValue (d : ℕ) : ℝ := (1 - (-1 : ℝ) ^ (d+1)) / (d + 1 : ℝ)

def rationalPair (x : ι → ℝ) (s v : Finset ι) : ℝ :=
  ∑ a ∈ s.powerset, ∑ b ∈ v.powerset,
    ((∏ i ∈ s \ a, -x i) * ∏ j ∈ v \ b, -x j) * monomialValue (a.card + b.card)

theorem rationalPair_eq (x : ι → ℝ) (s v : Finset ι) :
    rationalPair x s v = Moment.pair s v x := by
  let c (s a : Finset ι) := ∏ i ∈ s \ a, -x i
  have hp (s : Finset ι) (t : ℝ) :
      Moment.p s x t = ∑ a ∈ s.powerset, t ^ a.card * c s a := by
    simpa only [Moment.p, sub_eq_add_neg, prod_const, c] using
      prod_add (fun _ => t) (fun i => -x i) s
  let f (a b : Finset ι) (t : ℝ) := c s a * c v b * t ^ (a.card + b.card)
  have he (t : ℝ) :
      Moment.p s x t * Moment.p v x t = ∑ a ∈ s.powerset, ∑ b ∈ v.powerset, f a b t := by
    rw [hp, hp, sum_mul]
    refine sum_congr rfl fun a _ => ?_
    rw [mul_sum]
    exact sum_congr rfl fun b _ => by unfold f; rw [pow_add]; ring
  have hc (a b) : Continuous (f a b) := continuous_const.mul (continuous_id.pow _)
  unfold Moment.pair rationalPair
  simp_rw [he]
  rw [intervalIntegral.integral_finsetSum]
  · refine sum_congr rfl fun a _ => ?_
    rw [intervalIntegral.integral_finsetSum fun b _ => (hc a b).intervalIntegrable _ _]
    refine sum_congr rfl fun b _ => ?_
    unfold f c monomialValue
    rw [intervalIntegral.integral_const_mul, integral_pow, one_pow]
  · intro a _
    exact (continuous_finsetSum _ fun b _ => hc a b).intervalIntegrable _ _

variable [Fintype ι]

def rationalB (x : ι → ℝ) (i : ι) := rationalPair x univ (univ.erase i)
def rationalValue (x : ι → ℝ) :=
  ∑ i, nodeQ x i * rationalPair x (univ.erase i) (univ.erase i)

theorem rationalB_eq (x : ι → ℝ) : rationalB x = momentB x := by
  funext i
  exact (rationalPair_eq _ _ _).trans (Moment.pair_B x i)

theorem rationalValue_eq (x : ι → ℝ) : rationalValue x = objective x := by
  refine sum_congr rfl fun i _ => congrArg (nodeQ x i * ·) ?_
  exact (rationalPair_eq _ _ _).trans (Moment.pair_C x i)


def residual (x b : ι → ℝ) (i : ι) :=
  ∑ j ∈ univ.erase i, (nodeQ x i + nodeQ x j) * (b i - b j) / (x i - x j)^2

theorem residual_sum (x b u : ι → ℝ) :
    variation x b u = -(∑ i, u i * residual x b i) := by
  let g (i j : ι) := nodeQ x i * medge x b i j / (x i - x j)
  have e i j : nodeQ x i * (medge x b i j * slope x u i j) =
      u i * g i j - u j * g i j := by
    unfold g slope
    ring
  have h i : residual x b i = ∑ j, (g j i - g i j) := by
    rw [residual, sum_erase_eq_sub (mem_univ i)]
    simp only [sub_self, mul_zero, zero_div, sub_zero]
    refine sum_congr rfl fun j _ => ?_
    unfold g
    rw [medge_symm x b j i, medge, ← neg_sub (x i) (x j)]
    simp only [div_eq_mul_inv, inv_neg, sq, mul_inv]
    ring
  unfold variation varRow
  simp_rw [mul_sum, e, h, sum_sub_distrib, mul_sub, mul_sum, sum_sub_distrib]
  conv_lhs => rhs; rw [sum_comm]
  ring

theorem residual_iff (x b : ι → ℝ) (l r : ι) :
    (∀ i, i ≠ l → i ≠ r → residual x b i = 0) ↔ Stationary x b l r := by
  constructor
  · intro he u hul hur
    rw [residual_sum]
    apply neg_eq_zero.mpr
    refine sum_eq_zero fun i _ => ?_
    by_cases hil : i = l
    · simp [hil, hul]
    by_cases hir : i = r
    · simp [hir, hur]
    exact mul_eq_zero_of_right _ (he i hil hir)
  · intro hs i hil hir
    let u : ι → ℝ := Pi.single i 1
    have hv := hs u (by simp [u, hil.symm]) (by simp [u, hir.symm])
    rw [residual_sum] at hv
    simpa [u, Pi.single_apply] using hv

/-- Ordered nodes, fixed endpoints and rational balance equations. -/
def Balanced {n : ℕ} (x : Fin (n+2) → ℝ) : Prop :=
  StrictMono x ∧ x 0 = -1 ∧ x (Fin.last (n+1)) = 1 ∧
    ∀ i, i ≠ 0 → i ≠ Fin.last (n+1) → residual x (rationalB x) i = 0

end Nodes1131
