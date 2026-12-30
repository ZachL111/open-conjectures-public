import Nodes

namespace GroundState
noncomputable section
open Finset

/-- The scalar square behind the local ground-state estimate.
The factor λ on each oriented edge is inserted only when summing. -/
private theorem square_edge {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (c u v : ℝ) :
    c * ((c / a - 1) * u ^ 2 - (c / b - 1) * v ^ 2) * (a - b) ≤
      (a - c) * (b - c) * (u - v) ^ 2 := by
  have hid :
      (a - c) * (b - c) * (u - v) ^ 2 -
        c * ((c / a - 1) * u ^ 2 - (c / b - 1) * v ^ 2) * (a - b) =
      a * b * (((a-c) * u / a - (b-c) * v / b) ^ 2) := by
    field_simp
    ring
  apply sub_nonneg.mp
  rw [hid]
  positivity


variable {Z : Type*} [Fintype Z]

private def K (x h : Z → ℝ) (j k : Z) : ℝ := h k / (x j - x k)^2
private def test (x r : Z → ℝ) (j k : Z) : ℝ :=
  r j * (r j / r k - 1) * ((x j - x k)⁻¹)^2

omit [Fintype Z] in
private theorem edge {x h r : Z → ℝ} (hx : Function.Injective x)
    (hh : ∀ k, 0 < h k) (hr : ∀ k, 0 < r k) (j k w : Z) :
    h k * K x h k w * (test x r j k - test x r j w) * (r k - r w) ≤
      (K x h j k * (r k - r j)) * (K x h j w * (r w - r j)) := by
  by_cases hkw : k = w
  · subst w
    simp only [sub_self, mul_zero]
    exact mul_self_nonneg _
  have hkw' := sub_ne_zero.mpr (hx.ne hkw)
  have hs := square_edge (hr k) (hr w) (r j) (x j - x k)⁻¹ (x j - x w)⁻¹
  have hm := mul_le_mul_of_nonneg_left hs (show 0 ≤ h k * K x h k w from
    mul_nonneg (hh k).le (div_nonneg (hh w).le (sq_nonneg _)))
  apply le_trans _ (le_of_eq (a := h k * K x h k w *
      ((r k - r j) * (r w - r j) * ((x j - x k)⁻¹ - (x j - x w)⁻¹)^2)) _)
  · unfold test
    exact le_trans (le_of_eq (by ring)) hm
  · by_cases hjk : j = k
    · subst k
      simp
    by_cases hjw : j = w
    · subst w
      simp
    have hjk' := sub_ne_zero.mpr (hx.ne hjk)
    have hjw' := sub_ne_zero.mpr (hx.ne hjw)
    unfold K
    field_simp
    ring


/-- Reorientation of the second-system sum to exploit symmetry. -/
private theorem orient (x h r l f : Z → ℝ) :
    (∑ k, h k * f k * (∑ w, K x h k w * (l k + l w) * (r k - r w))) =
    ∑ k, ∑ w, l w * (h k * K x h k w * (f k - f w) * (r k - r w)) := by
  let p := fun k w => h k * f k * K x h k w * l w * (r k - r w)
  let q := fun k w => h k * f k * K x h k w * l k * (r k - r w)
  calc
    _ = ∑ k, ∑ w, (p k w + q k w) := by
      simp only [mul_sum]
      exact sum_congr rfl (fun k _ => sum_congr rfl (fun w _ => by unfold p q; ring))
    _ = (∑ k, ∑ w, p k w) + ∑ k, ∑ w, q w k := by
      simp only [sum_add_distrib]
      rw [sum_comm (f := q)]
    _ = _ := by
      rw [← sum_add_distrib]
      apply sum_congr rfl
      intro k _
      rw [← sum_add_distrib]
      apply sum_congr rfl
      intro w _
      have hsym : h w * K x h w k = h k * K x h k w := by
        unfold K
        rw [sub_sq_comm (x w) (x k)]
        ring
      unfold p q
      linear_combination (f w * l w * (r w - r k)) * hsym

/-- The tilted edge sum is bounded by a product of the two row sums. -/
private theorem energy {x h r l : Z → ℝ} (hx : Function.Injective x)
    (hh : ∀ k, 0 < h k) (hr : ∀ k, 0 < r k) (hl : ∀ k, 0 < l k) (j : Z) :
    (∑ k, h k * test x r j k * (∑ w, K x h k w * (l k + l w) * (r k - r w))) ≤
    (∑ k, K x h j k * (r k - r j)) * (∑ k, K x h j k * l k * (r k - r j)) := by
  rw [orient, sum_mul_sum]
  apply sum_le_sum
  intro k _
  apply sum_le_sum
  intro w _
  exact le_trans (mul_le_mul_of_nonneg_left (edge hx hh hr j k w) (hl w).le)
    (le_of_eq (by ring))


/-- The second linear system determines the reweighted row. -/
private theorem row {x h r l D : Z → ℝ} {n nu : ℝ}
    (eq : ∀ j, l j * r j / n + (∑ k, K x h j k * (l j + l k) * (r j - r k)) = nu * D j)
    (j : Z) :
    (∑ k, K x h j k * l k * (r k - r j)) =
      -l j * ((∑ k, K x h j k * (r k - r j)) - r j/n) - nu * D j := by
  rw [← eq j]
  rw [mul_sub, mul_sum]
  have hs :
      (∑ k, K x h j k * (l j + l k) * (r j - r k)) =
      (∑ k, -l j * (K x h j k * (r k - r j))) -
      (∑ k, K x h j k * l k * (r k - r j)) := by
    rw [← sum_sub_distrib]
    exact sum_congr rfl (fun _ _ => by ring)
  rw [hs]
  ring

private theorem test_eq {x h r l D : Z → ℝ} {n nu : ℝ} (hr : ∀ k, 0 < r k)
    (eq : ∀ j, l j * r j / n + (∑ k, K x h j k * (l j + l k) * (r j - r k)) = nu * D j)
    (j : Z) :
    (∑ k, h k * test x r j k * (∑ w, K x h k w * (l k + l w) * (r k - r w))) =
      nu * r j * (∑ k, K x h j k * D k * (r j / r k - 1)) +
      r j / n * (∑ k, K x h j k * l k * (r k - r j)) := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro k _
  have he := eq k
  rw [add_comm, ← eq_sub_iff_add_eq] at he
  rw [he]
  have hkr := (hr k).ne'
  unfold test K
  simp only [div_eq_mul_inv, inv_pow]
  have hrk := inv_mul_cancel₀ hkr
  linear_combination
    (-h k * r j ^ 2 * ((x j - x k)^2)⁻¹ * l k * n⁻¹) * hrk

private theorem localRaw {x h r l D : Z → ℝ} {n nu : ℝ}
    (hx : Function.Injective x) (hh : ∀ k, 0 < h k) (hr : ∀ k, 0 < r k)
    (hl : ∀ k, 0 < l k) (hd : ∀ k, 0 < D k) (hn : 0 < nu)
    (eq : ∀ j, l j * r j / n + (∑ k, K x h j k * (l j + l k) * (r j - r k)) = nu * D j)
    (j : Z) :
    (∑ k, K x h j k * (r k / r j + D k / D j * (r j / r k))) ≤
      (1/n + ∑ k, K x h j k) + ∑ k, K x h j k * (D k / D j) := by
  let A := ∑ k, K x h j k * (r k - r j)
  let B := ∑ k, K x h j k * D k * (r j / r k - 1)
  let C := ∑ k, K x h j k * l k * (r k - r j)
  have he := energy hx hh hr hl j
  rw [test_eq hr eq] at he
  change nu * r j * B + r j / n * C ≤ A * C at he
  have hf : C = -l j * (A - r j/n) - nu * D j := row eq j
  have hg : r j * B + D j * A ≤ r j * D j * (1/n) := by
    apply le_of_mul_le_mul_left _ hn
    have hn0 := mul_nonneg (hl j).le (sq_nonneg (A - r j/n))
    rw [hf] at he
    simp only [div_eq_mul_inv] at he hn0 ⊢
    linarith only [he, hn0]
  have hrj := hr j
  have hdj := hd j
  rw [add_assoc]
  rw [← sub_le_iff_le_add, ← sum_add_distrib, ← sum_sub_distrib]
  apply le_of_mul_le_mul_left _ (mul_pos hrj hdj)
  rw [mul_sum]
  apply le_trans _ hg
  unfold A B
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply le_of_eq
  apply sum_congr rfl
  intro k _
  have hrk := hr k
  field_simp
  ring

end
end GroundState

noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}

theorem Frame.h_pos (f : Frame x z l r) (j : Z) : 0 < mass x (z j) := by
  apply one_div_pos.mpr
  apply Finset.sum_pos' (fun _ _ => sq_nonneg _)
  exact ⟨l, Finset.mem_univ _, sq_pos_of_ne_zero
    (div_ne_zero one_ne_zero (sub_ne_zero.mpr (f.sep j l)))⟩

theorem Frame.r_pos (f : Frame x z l r) (j : Z) : 0 < invR x (z j) := by
  apply one_div_pos.mpr
  exact sq_pos_of_ne_zero (Finset.prod_ne_zero_iff.mpr
    (fun i _ => sub_ne_zero.mpr (f.sep j i)))

theorem Frame.d_pos (f : Frame x z l r) (j : Z) : 0 < endD (x l) (x r) (z j) := by
  exact sub_pos.mpr ((one_div_neg.mpr (sub_neg.mpr (f.inside j).2)).trans
    (one_div_pos.mpr (sub_pos.mpr (f.inside j).1)))

theorem Frame.k_nonneg (f : Frame x z l r) (j k : Z) : 0 ≤ kernelK x z j k :=
  div_nonneg (f.h_pos k).le (sq_nonneg _)

/-- The local ratio inequality, obtained by summing a single square on
oriented edges of the second system. -/
theorem localRatio (f : Frame x z l r) (sys : Second x z l r lam nu)
    (hl : ∀ k, 0 < lam k) (hn : 0 < nu) (j : Z) :
    (∑ k, kernelK x z j k * (invR x (z k) / invR x (z j) +
       endD (x l) (x r) (z k) / endD (x l) (x r) (z j) * (invR x (z j) / invR x (z k)))) ≤
    beta x z j + ∑ k, kernelK x z j k * (endD (x l) (x r) (z k) / endD (x l) (x r) (z j)) :=
  GroundState.localRaw (n := (Fintype.card ι : ℝ)) (x := z)
    (h := fun k => mass x (z k)) (r := fun k => invR x (z k))
    (D := fun k => endD (x l) (x r) (z k)) f.zeros f.h_pos f.r_pos hl f.d_pos hn sys j

end Nodes1131
end
