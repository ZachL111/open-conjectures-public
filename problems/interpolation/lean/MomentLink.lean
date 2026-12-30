import PairInput
import Moment

/-!
# Linking the reciprocal moment inequality to a frame

Two critical abscissas enclose a node by strict decrease of the sum of
reciprocal distances on a gap. A third critical abscissa supplies the
second node beyond the pair in its oriented direction.
-/
namespace Nodes1131
open Finset
noncomputable section
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem Frame.between (f : Frame x z l r) (i j : Z) (h : z i < z j) :
    ∃ q, z i < x q ∧ x q < z j := by
  by_contra! h'
  have hdec : ∀ q ∈ univ, vel x (z j) q < vel x (z i) q := by
    intro q _
    unfold vel
    rcases (f.sep i q).lt_or_gt with hi|hi
    · have hj := lt_of_le_of_ne (h' q hi) (f.sep j q)
      exact one_div_lt_one_div_of_neg_of_lt (sub_neg.mpr hj) (by linarith)
    · exact one_div_lt_one_div_of_lt (sub_pos.mpr hi) (by linarith)
  have hc := sum_lt_sum_of_nonempty (show (univ : Finset ι).Nonempty
    from ⟨l, mem_univ _⟩) hdec
  rw [f.crit, f.crit] at hc
  exact lt_irrefl _ hc

private def normV (x : ι → ℝ) (a b : ℝ) (q : ι) := (b-a) * vel x a q

omit [Fintype ι] in
private theorem normV_div (x : ι → ℝ) (a b : ℝ) (q : ι) :
    normV x a b q = (b-a)/(a-x q) := by
  unfold normV vel
  ring

private theorem normV_shift (f : Frame x z l r) (i j : Z) :
    (fun q => normV x (z i) (z j) q / (1+normV x (z i) (z j) q)) =
    (fun q => (z j-z i) * vel x (z j) q) := by
  funext q
  rw [normV_div]
  have hi := sub_ne_zero.mpr (f.sep i q)
  have hj := sub_ne_zero.mpr (f.sep j q)
  have he : 1+(z j-z i)/(z i-x q)=(z j-x q)/(z i-x q) := by
    field_simp
    ring
  rw [he]
  unfold vel
  field_simp

private theorem normV_inj (f : Frame x z l r) {i j : Z} (hij : i ≠ j) :
    Function.Injective (normV x (z i) (z j)) := by
  intro q u he
  unfold normV at he
  have h := mul_left_cancel₀ (sub_ne_zero.mpr (f.zeros.ne hij.symm)) he
  unfold vel at h
  rw [one_div, one_div, inv_inj] at h
  exact f.nodes (by linarith)

variable [DecidableEq ι]

theorem Frame.reciprocal_cardinal (f : Frame x z l r) (i : Z) (q : ι) :
    Moment.cardAt univ (vel x (z i)) q = cardPoly x q (z i) := by
  have he : ∀ u, 1-vel x (z i) u / vel x (z i) q =
      (x q-x u)/(z i-x u) := by
    intro u
    have hq := sub_ne_zero.mpr (f.sep i q)
    have hu := sub_ne_zero.mpr (f.sep i u)
    unfold vel
    field_simp
    ring
  unfold Moment.cardAt
  simp_rw [he]
  rw [prod_div_distrib, inv_div]
  rfl

omit [DecidableEq ι] in
private theorem normV_eta (f : Frame x z l r) (i j : Z) (e : ι) :
    let γ := (z j-z i)/(x e-z j)
    γ/(1+γ) = -normV x (z i) (z j) e := by
  dsimp only
  rw [normV_div]
  have hi := sub_ne_zero.mpr (f.sep i e)
  have hj := sub_ne_zero.mpr (f.sep j e).symm
  have hi' := sub_ne_zero.mpr (f.sep i e).symm
  have he : 1+(z j-z i)/(x e-z j)=(x e-z i)/(x e-z j) := by
    field_simp
    ring
  rw [he]
  field_simp
  ring

omit [DecidableEq ι] in
private theorem normV_hyp (f : Frame x z l r) (i j : Z) (hij : i ≠ j)
    (h : ∃ k, 1 < (z k-z i)/(z j-z i)) :
    let e := if z i < z j then r else l
    let v := normV x (z i) (z j)
    (-1 < v e ∧ v e < 0) ∧
    (∀ u, v u < 0 → v u ≤ v e) ∧
    (∃ u, 0 < v u) ∧
    (∃ u, v u < -1) ∧
    (∃ u, u ≠ e ∧ -1 < v u ∧ v u < 0) := by
  obtain ⟨k,hk⟩ := h
  dsimp only
  rcases (f.zeros.ne hij).lt_or_gt with h|h
  · rw [if_pos h]
    have hd := sub_pos.mpr h
    rw [lt_div_iff₀ hd] at hk
    have hjk : z j < z k := by linarith
    obtain ⟨p,hp,hp'⟩ := f.between i j h
    obtain ⟨q,hq,hq'⟩ := f.between j k hjk
    have hr := (f.inside i).2
    have hl := (f.inside i).1
    have hqr : q ≠ r := fun e => by
      rw [e] at hq'
      exact lt_irrefl _ (hq'.trans (f.inside k).2)
    refine ⟨⟨?_,?_⟩,?_,⟨l,?_⟩,⟨p,?_⟩,⟨q,hqr,?_,?_⟩⟩
    · rw [normV_div,lt_div_iff_of_neg (sub_neg.mpr hr)]
      linarith only [(f.inside j).2]
    · rw [normV_div]
      exact div_neg_of_pos_of_neg hd (sub_neg.mpr hr)
    · intro u hu
      rw [normV_div] at hu
      have hu' : z i - x u < 0 := by
        by_contra! he
        exact hu.not_ge (div_nonneg hd.le he)
      unfold normV vel
      apply mul_le_mul_of_nonneg_left _ hd.le
      rcases (f.ext u).2.eq_or_lt with he|he
      · rw [he]
      · exact (one_div_lt_one_div_of_neg_of_lt hu' (by linarith)).le
    · rw [normV_div]
      exact div_pos hd (sub_pos.mpr hl)
    · rw [normV_div,div_lt_iff_of_neg (sub_neg.mpr hp)]
      linarith
    · rw [normV_div,lt_div_iff_of_neg (sub_neg.mpr (h.trans hq))]
      linarith
    · rw [normV_div]
      exact div_neg_of_pos_of_neg hd (sub_neg.mpr (h.trans hq))

  · rw [if_neg h.not_gt]
    have hd := sub_neg.mpr h
    rw [lt_div_iff_of_neg hd] at hk
    have hkj : z k < z j := by linarith
    obtain ⟨p,hp,hp'⟩ := f.between j i h
    obtain ⟨q,hq,hq'⟩ := f.between k j hkj
    have hr := (f.inside i).2
    have hl := (f.inside i).1
    have hql : q ≠ l := fun e => by
      rw [e] at hq
      exact lt_irrefl _ (hq.trans (f.inside k).1)
    refine ⟨⟨?_,?_⟩,?_,⟨r,?_⟩,⟨p,?_⟩,⟨q,hql,?_,?_⟩⟩
    · rw [normV_div,lt_div_iff₀ (sub_pos.mpr hl)]
      linarith only [(f.inside j).1]
    · rw [normV_div]
      exact div_neg_of_neg_of_pos hd (sub_pos.mpr hl)
    · intro u hu
      rw [normV_div] at hu
      have hu' : 0 < z i - x u := by
        by_contra! he
        exact hu.not_ge (div_nonneg_of_nonpos hd.le he)
      unfold normV vel
      apply mul_le_mul_of_nonpos_left _ hd.le
      exact one_div_le_one_div_of_le hu' (sub_le_sub_left (f.ext u).1 _)
    · rw [normV_div]
      exact div_pos_of_neg_of_neg hd (sub_neg.mpr hr)
    · rw [normV_div,div_lt_iff₀ (sub_pos.mpr hp')]
      linarith
    · rw [normV_div,lt_div_iff₀ (sub_pos.mpr (hq'.trans h))]
      linarith
    · rw [normV_div]
      exact div_neg_of_neg_of_pos hd (sub_pos.mpr (hq'.trans h))

/-- The two critical-point cardinal bounds imply the complete moment
hypothesis in both orientations. Interlacing follows internally. -/
theorem Frame.criticalMoment (f : Frame x z l r)
    (hc : ∀ i, (∑ q, cardPoly x q (z i)^2) ≤ 3/2) :
    CriticalMoment x z l r := by
  intro i j hij hk
  let e := if z i < z j then r else l
  let v := normV x (z i) (z j)
  have hd := sub_ne_zero.mpr (f.zeros.ne hij.symm)
  have h0 : ∑ q, v q = 0 := by
    unfold v normV
    rw [← mul_sum, f.crit, mul_zero]
  have h1 : ∑ q, v q / (1+v q) = 0 := by
    change (univ.sum (fun q => normV x (z i) (z j) q /
      (1+normV x (z i) (z j) q))) = 0
    rw [normV_shift f, ← mul_sum, f.crit, mul_zero]
  have h2 : ∑ q, Moment.cardAt univ v q ^ 2 ≤ 3/2 := by
    change ∑ q, Moment.cardAt univ (fun u => (z j-z i) * vel x (z i) u) q ^ 2 ≤ 3/2
    simpa only [Moment.scale_cardAt hd,f.reciprocal_cardinal] using hc i
  have h3 : ∑ q, Moment.cardAt univ (fun d => v d/(1+v d)) q ^ 2 ≤ 3/2 := by
    unfold v
    rw [normV_shift f]
    simpa only [Moment.scale_cardAt hd,f.reciprocal_cardinal] using hc j
  obtain ⟨he,hm,hp,hn,hx⟩ := normV_hyp f i j hij hk
  have result := Moment.criterion v e (normV_inj f hij) h0 h1 h2 h3 he hm hp hn hx
  have hb : (if z i < z j then x r else x l) = x e := by unfold e; split <;> rfl
  have heta := normV_eta f i j e
  dsimp only at heta ⊢
  rw [hb,heta]
  exact result

#print axioms Frame.criticalMoment

end
end Nodes1131
