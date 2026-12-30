import GroundState
import Parseval

noncomputable section
namespace Nodes1131
open Finset
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}

/-- Parseval applied to the coordinate vector x at a root of the polynomial. -/
private theorem rootSum (f : Frame x z l r) (i : ι) :
    (∑ k, mass x (z k) * vel x (z k) i) =
    ((∑ a, x a)/(Fintype.card ι : ℝ) - x i) / (Fintype.card ι : ℝ) := by
  have hn : (Fintype.card ι : ℝ) ≠ 0 := by
    have : Nonempty ι := ⟨i⟩
    exact_mod_cast Fintype.card_ne_zero
  have hx : ∀ k, ell x x (z k) = -(Fintype.card ι : ℝ) := by
    intro k
    have he : ∀ a, vel x (z k) a * x a = z k * vel x (z k) a - 1 := by
      intro a
      have hs := sub_ne_zero.mpr (f.sep k a)
      unfold vel
      field_simp
      ring
    unfold ell
    simp_rw [he]
    rw [sum_sub_distrib, ← mul_sum, f.crit]
    simp
  have he := f.parseval x i
  simp_rw [hx] at he
  rw [eq_div_iff hn, sum_mul]
  rw [← sub_eq_iff_eq_add'] at he
  rw [← neg_sub, he, ← sum_neg_distrib]
  exact sum_congr rfl (fun i _ => by ring)

variable [DecidableEq ι]

private theorem endpointSum (f : Frame x z l r) (e : Expansions x z) (j : Z) (i : ι) :
    (∑ k, kernelK x z j k * vel x (z k) i) =
    beta x z j * vel x (z j) i - theta x z j * vel x (z j) i ^ 2 -
      mass x (z j) * vel x (z j) i ^ 3 := by
  classical
  have he : ∀ k, kernelK x z j k * vel x (z k) i =
      kernelK x z j k * vel x (z j) i +
      (mass x (z k) / (z j - z k) + mass x (z k) * vel x (z k) i) * vel x (z j) i^2 -
      (if k = j then mass x (z j) * vel x (z j) i^3 else 0) := by
    intro k
    by_cases hk : k = j
    · subst k
      simp [kernelK]
      ring
    rw [if_neg hk]
    have hs := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hk))
    have hj := sub_ne_zero.mpr (f.sep j i)
    have hk' := sub_ne_zero.mpr (f.sep k i)
    unfold kernelK vel
    field_simp
    ring
  simp_rw [he]
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, sum_add_distrib]
  rw [rootSum f i, e.th j]
  simp only [sum_ite_eq', mem_univ, if_true]
  unfold beta vel
  have hj := sub_ne_zero.mpr (f.sep j i)
  have hn : (Fintype.card ι : ℝ) ≠ 0 := by
    have : Nonempty ι := ⟨i⟩
    exact_mod_cast Fintype.card_ne_zero
  field_simp
  ring

/-- Contribution of the two endpoints to the weighted row. -/
theorem localD (f : Frame x z l r) (e : Expansions x z) (j : Z) :
    (∑ k, kernelK x z j k * (endD (x l) (x r) (z k) / endD (x l) (x r) (z j))) =
    beta x z j - theta x z j * (vel x (z j) l + vel x (z j) r)
      - mass x (z j) * (vel x (z j) l^2 + vel x (z j) l * vel x (z j) r + vel x (z j) r^2) := by
  have hd := f.d_pos j
  have he : ∀ k, endD (x l) (x r) (z k) = vel x (z k) l - vel x (z k) r := fun _ => rfl
  simp only [← mul_div_assoc, he]
  simp only [mul_sub, div_eq_mul_inv]
  rw [← sum_mul, sum_sub_distrib, endpointSum f e j l, endpointSum f e j r]
  rw [he] at hd
  rw [← div_eq_mul_inv, div_eq_iff hd.ne']
  ring

theorem localD_le (f : Frame x z l r) (e : Expansions x z) (j : Z) :
    (∑ k, kernelK x z j k * (endD (x l) (x r) (z k) / endD (x l) (x r) (z j))) ≤
    1/2 := by
  rw [localD f e, e.be]
  unfold theta
  let s := ∑ k, 1 / (z j - z k)
  let t := ∑ k, 1 / (z j - z k)^2
  have ht : 0 ≤ t := sum_nonneg (fun _ _ => div_nonneg zero_le_one (sq_nonneg _))
  have hp := mul_nonneg (f.h_pos j).le (add_nonneg
    (add_nonneg (sq_nonneg (s + vel x (z j) l + vel x (z j) r)) ht)
    (add_nonneg (sq_nonneg (vel x (z j) l)) (sq_nonneg (vel x (z j) r))))
  unfold s t at hp
  linarith only [hp]

/-- The squared cardinals sum to the normalized diagonal Gram value. -/
theorem cardinalEq (f : Frame x z l r) (j : Z) :
    (∑ i, cardPoly x i (z j)^2) = gramQ x (z j) (z j) / invR x (z j) := by
  unfold gramQ
  rw [div_eq_mul_inv, sum_mul]
  apply sum_congr rfl
  intro i _
  have hp : poly x (z j) = (z j - x i) * omitP x i (z j) :=
    (mul_prod_erase _ _ (mem_univ i)).symm
  have hs := sub_ne_zero.mpr (f.sep j i)
  unfold invR
  rw [hp, one_div, inv_inv]
  unfold cardPoly nodeQ vel
  field_simp

/-- Bound at every zero of the derivative, including the two extreme ones. -/
theorem cardinalUpper (f : Frame x z l r) (e : Expansions x z)
    (sys : Second x z l r lam nu) (hl : ∀ k, 0 < lam k) (hn : 0 < nu) (j : Z) :
    (∑ i, cardPoly x i (z j)^2) ≤ 3/2 := by
  have hu := localRatio f sys hl hn j
  have hv := localD_le f e j
  have hp :
      (∑ k, kernelK x z j k * invR x (z k)) / invR x (z j) ≤ beta x z j + 1/2 := by
    apply le_trans _ (hu.trans (add_le_add_right hv _))
    rw [div_eq_mul_inv, sum_mul]
    apply sum_le_sum
    intro k _
    rw [mul_assoc, ← div_eq_mul_inv]
    exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (mul_nonneg
      (div_nonneg (f.d_pos k).le (f.d_pos j).le)
      (div_nonneg (f.r_pos j).le (f.r_pos k).le))) (f.k_nonneg j k)
  rw [cardinalEq f j, e.qq j, add_div, mul_div_cancel_right₀ _ (f.r_pos j).ne']
  linarith only [hp]

end Nodes1131
end
