import PairScaling

noncomputable section
namespace Nodes1131.Dual
open Finset
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}
variable {i j : Z}


theorem orientation (f : Frame x z l r) (hij : i ≠ j) :
    0 < leftVal x z l r i j ∧ leftVal x z l r i j < 1 ∧ 0 < rightVal x z l r i j := by
  unfold leftVal rightVal
  rcases lt_or_gt_of_ne (f.zeros.ne hij) with h | h
  · rw [if_pos h, if_pos h]
    have hl := sub_pos.mpr (f.inside j).1
    have hr := sub_pos.mpr (f.inside j).2
    exact ⟨div_pos (sub_pos.mpr h) hl, (div_lt_one hl).mpr
      (sub_lt_sub_left (f.inside i).1 _), div_pos (sub_pos.mpr h) hr⟩
  · rw [if_neg (not_lt_of_ge h.le), if_neg (not_lt_of_ge h.le)]
    have hl := sub_neg.mpr (f.inside j).1
    have hr := sub_neg.mpr (f.inside j).2
    exact ⟨div_pos_of_neg_of_neg (sub_neg.mpr h) hr, (div_lt_one_of_neg hr).mpr
      (sub_lt_sub_left (f.inside i).2 _), div_pos_of_neg_of_neg (sub_neg.mpr h) hl⟩

private theorem D_identity (f : Frame x z l r) (k j : Z) :
    D x z l r j k * (((z k - x l)/(z j - x l))*((z k - x r)/(z j - x r))) = 1 := by
  have hk := sub_ne_zero.mpr (f.sep k l)
  have hk' := sub_ne_zero.mpr (f.sep k r)
  have hj := sub_ne_zero.mpr (f.sep j l)
  have hj' := sub_ne_zero.mpr (f.sep j r)
  unfold D
  rw [div_mul_eq_mul_div, div_eq_iff (f.d_pos j).ne', one_mul]
  unfold endD
  field_simp
  ring

theorem D_eq (f : Frame x z l r) (hij : i ≠ j) (k : Z) :
    D x z l r j k * ((1 - leftVal x z l r i j * t z i j k) *
      (1 + rightVal x z l r i j * t z i j k)) = 1 := by
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  have hl := sub_ne_zero.mpr (f.sep j l)
  have hr := sub_ne_zero.mpr (f.sep j r)
  have hl' := sub_ne_zero.mpr (Ne.symm (f.sep j l))
  have hr' := sub_ne_zero.mpr (Ne.symm (f.sep j r))
  refine Eq.trans (congrArg (fun a => D x z l r j k * a) ?_) (D_identity f k j)
  unfold leftVal rightVal t
  split <;> field_simp <;> ring

variable [DecidableEq ι]

private theorem D_sum (f : Frame x z l r) (e : Expansions x z) (hij : i ≠ j) :
    (∑ k, kernelK x z j k * D x z l r j k) =
      beta x z j - T x z i j j * (leftVal x z l r i j - rightVal x z l r i j)
      - H x z i j j * ((leftVal x z l r i j)^2 - leftVal x z l r i j * rightVal x z l r i j +
        (rightVal x z l r i j)^2) := by
  unfold D
  rw [localD f e j]
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  have hl := sub_ne_zero.mpr (f.sep j l)
  have hr := sub_ne_zero.mpr (f.sep j r)
  unfold T H leftVal rightVal vel
  split <;> simp only [← neg_sub (z j) (x r), ← neg_sub (z j) (x l), div_neg] <;>
    field_simp <;> ring

theorem scaledRatio (f : Frame x z l r) (e : Expansions x z)
    (sys : Second x z l r lam nu) (hl : ∀ k, 0 < lam k) (hn : 0 < nu) (hij : i ≠ j) :
    (∑ k, H x z i j k * (1 / (t z i j k)^2) *
      (R x z j k + D x z l r j k / R x z j k)) ≤
    beta x z j + (beta x z j - T x z i j j * (leftVal x z l r i j - rightVal x z l r i j)
      - H x z i j j * ((leftVal x z l r i j)^2 - leftVal x z l r i j * rightVal x z l r i j +
        (rightVal x z l r i j)^2)) := by
  rw [← D_sum f e hij]
  have hs : ∀ k, D x z l r j k / R x z j k =
      D x z l r j k * (invR x (z j) / invR x (z k)) := by
    intro k
    unfold R
    rw [div_div_eq_mul_div, mul_div_assoc]
  simp_rw [K_eq f.zeros hij, hs]
  exact localRatio f sys hl hn j

end Nodes1131.Dual
end
