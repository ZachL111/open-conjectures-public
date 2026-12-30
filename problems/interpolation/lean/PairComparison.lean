import PairEndpoints
import PairSum

noncomputable section
namespace Nodes1131.Dual
open Finset
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}
variable {i j : Z}


omit [Fintype Z] in
private theorem powScale (x : ι → ℝ) (d u : ℝ) (m : ℕ) :
    (∑ k, (d * vel x u k)^m) = d^m * ∑ k, vel x u k ^ m := by
  simp only [mul_pow, mul_sum]

variable [DecidableEq ι]

/-- The Laurent coefficients after rescaling, expressed as the moments
appearing in the hypothesis. -/
private theorem normalizedMoments (f : Frame x z l r) (e : Expansions x z) (hij : i ≠ j) :
    let v := fun k => (z j - z i) * vel x (z i) k
    let N := ∑ k, v k ^ 2
    let p := (∑ k, v k ^ 3) / N
    let L := N - (∑ k, v k ^ 4) / N
    T x z i j i = -H x z i j i * p ∧
    1 - beta x z i - T x z i j i + H x z i j i = H x z i j i * (L + p^2 + p + 1) := by
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  have hp := (f.pos i).ne'
  dsimp only
  rw [powScale x _ _ 3, powScale x _ _ 2, powScale x _ _ 4]
  unfold T H
  rw [e.p3 i, e.p4 i]
  unfold mass
  constructor
  · field_simp
  · field_simp
    ring

theorem i_bound (f : Frame x z l r) (e : Expansions x z) (mom : CriticalMoment x z l r)
    (hij : i ≠ j) (hmore : ∃ k, 1 < (z k - z i) / (z j - z i)) :
    let B' := B (leftVal x z l r i j) (rightVal x z l r i j)
    2 * B' * (2 * H x z i j i - T x z i j i) ≤
      (1 - beta x z i - T x z i j i + H x z i j i) * R x z j i +
      B' * H x z i j i * (R x z j i + D x z l r j i / R x z j i) := by
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  have hH : 0 < H x z i j i := div_pos (f.h_pos i) (sq_pos_of_ne_zero hd)
  have hR : 0 < R x z j i := div_pos (f.r_pos i) (f.r_pos j)
  obtain ⟨ha, hb, hc⟩ := orientation f hij
  have hδ := D_eq f hij i
  rw [show t z i j i = 1 from div_self hd, mul_one, mul_one] at hδ
  obtain ⟨hT,hcoeff⟩ := normalizedMoments f e hij
  exact special_coeff ha hb hc rfl hR hδ hH (i_positive f e)
    hT hcoeff (mom i j hij hmore)


end Nodes1131.Dual
namespace Nodes1131
open _root_.Nodes1131.Dual
variable {ι Z : Type*} [Fintype ι] [Fintype Z] [DecidableEq ι]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}

/-- Strict ordered-pair inequality. Affine normalization with either sign
is built into this statement and requires no change of the node types. -/
theorem orderedPair (f : Frame x z l r) (e : Expansions x z)
    (sys : Second x z l r lam nu) (hl : ∀ k, 0 < lam k) (hn : 0 < nu)
    (mom : CriticalMoment x z l r) {i j : Z} (hij : i ≠ j) :
    gramQ x (z i) (z j) < gramQ x (z i) (z i) := by
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  have hH : ∀ k, 0 < H x z i j k := fun k => div_pos (f.h_pos k) (sq_pos_of_ne_zero hd)
  have hR : ∀ k, 0 < R x z j k := fun k => div_pos (f.r_pos k) (f.r_pos j)
  have hD : ∀ k, 0 < D x z l r j k := fun k => div_pos (f.d_pos k) (f.d_pos j)
  have hti : t z i j i = 1 := div_self hd
  have htj : t z i j j = 0 := by simp [t]
  have hRj : R x z j j = 1 := div_self (f.r_pos j).ne'
  have hC := comparisonEq f e hij
  apply sub_pos.mp
  rw [← zero_mul (invR x (z j)), ← lt_div_iff₀ (f.r_pos j)]
  by_cases hmore : ∃ k, 1 < (z k-z i)/(z j-z i)
  · obtain ⟨ha,hb,hc⟩ := orientation f hij
    exact sum_dual hij hti htj (t_inj f.zeros hij) hH hR hRj hD ha hb hc
      (D_eq f hij) (i_bound f e mom hij hmore) hC (rationalSum f e hij) (scaledRatio f e sys hl hn hij)
  · have ht : ∀ k, 0 ≤ t z i j k := by
      intro k
      have hk : ¬ 1 < (z k-z i)/(z j-z i) := fun h => hmore ⟨k,h⟩
      rw [t_eq f.zeros hij] at hk
      linarith only [hk]
    rw [T_eq f.zeros hij] at hC
    exact terminal hti ht hH hR (i_positive f e) hC

#print axioms orderedPair
#print axioms cardinalUpper
end Nodes1131
end
