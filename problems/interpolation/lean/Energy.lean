import Edges

noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem energyB_symm (x b u v : ι → ℝ) :
    energyB x b u v = energyB x b v u := by
  unfold energyB
  refine Finset.sum_congr rfl fun i _ => congrArg (nodeQ x i * ·) ?_
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => by ring

omit [DecidableEq ι] in
theorem Frame.slope_exp (f : Frame x z l r) (u : ι → ℝ) (i a : ι) :
    slope x u i a =
      ∑ j, mass x (z j) * ell x u (z j) * slope x (vel x (z j)) i a := by
  unfold slope
  rw [f.parseval u i, f.parseval u a, add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
  simp only [div_eq_mul_inv, Finset.sum_mul]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem Frame.energy_exp (f : Frame x z l r) (b u v : ι → ℝ) :
    energyB x b u v =
      ∑ j, mass x (z j) * ell x u (z j) * energyB x b (vel x (z j)) v := by
  unfold energyB
  simp only [Finset.mul_sum]
  conv_rhs => rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  conv_rhs => rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  conv_rhs => rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro c _
  rw [f.slope_exp u i a, f.slope_exp u i c, ← Finset.sum_sub_distrib]
  simp only [Finset.mul_sum, Finset.sum_mul]
  exact Finset.sum_congr rfl fun j _ => by ring

omit [DecidableEq ι] in
theorem Frame.ellx (f : Frame x z l r) (j : Z) :
    ell x x (z j) = -(Fintype.card ι : ℝ) := by
  have e i : vel x (z j) i * x i = vel x (z j) i * z j - 1 := by
    have hn := sub_ne_zero.mpr (f.sep j i)
    unfold vel
    field_simp
    ring
  simp only [ell, e, Finset.sum_sub_distrib]
  rw [← Finset.sum_mul, f.crit]
  simp


theorem Frame.zero_x (f : Frame x z l r) (b v : ι → ℝ) :
    energyB x b x v = 0 := by
  refine Finset.sum_eq_zero ?_
  intro i _
  apply mul_eq_zero_of_right
  refine Finset.sum_eq_zero fun j hj => Finset.sum_eq_zero fun k hk => ?_
  have e (a) (ha : a ∈ Finset.univ.erase i) : slope x x i a = 1 :=
    div_self (sub_ne_zero.mpr (f.nodes.ne (Finset.mem_erase.mp ha).1.symm))
  rw [e j hj, e k hk, sub_self, mul_zero, zero_mul]

def coefB (x b : ι → ℝ) (z : Z → ℝ) (j k : Z) : ℝ :=
  mass x (z j) * mass x (z k) * energyB x b (vel x (z j)) (vel x (z k))

theorem Frame.row_sum (f : Frame x z l r) (b : ι → ℝ) (i : Z) :
    ∑ j, coefB x b z i j = 0 := by
  have h := f.energy_exp b x (vel x (z i))
  rw [f.zero_x] at h
  have hn : -(Fintype.card ι : ℝ) ≠ 0 := by rw [neg_ne_zero, f.card]; positivity
  apply mul_left_cancel₀ hn
  rw [mul_zero, Finset.mul_sum]
  rw [← mul_zero (mass x (z i)), h, Finset.mul_sum]
  refine Finset.sum_congr rfl ?_
  intro j _
  dsimp [coefB]
  rw [f.ellx, energyB_symm x b (vel x (z j))]
  ring

theorem Frame.energy_eq (f : Frame x z l r) (b u : ι → ℝ) :
    2 * energyB x b u u = ∑ j, ∑ k,
      -coefB x b z j k * (ell x u (z j) - ell x u (z k))^2 := by
  let C := coefB x b z
  let t j := ell x u (z j)
  have e j k : C j k = C k j := by
    unfold C coefB
    rw [energyB_symm, mul_comm (mass x (z j))]
  have p : energyB x b u u = ∑ j, ∑ k, C j k * t j * t k := by
    rw [f.energy_exp]
    apply Finset.sum_congr rfl
    intro j _
    rw [energyB_symm, f.energy_exp, Finset.mul_sum]
    refine Finset.sum_congr rfl ?_
    intro k _
    dsimp [C,t,coefB]
    rw [energyB_symm]
    ring
  have w : (∑ j, ∑ k, C j k * t j ^ 2) = 0 := by
    refine Finset.sum_eq_zero ?_
    intro j _
    rw [← Finset.sum_mul, show ∑ k, C j k = 0 from f.row_sum b j, zero_mul]
  have v : (∑ j, ∑ k, C j k * t k ^ 2) = 0 := by
    rw [Finset.sum_comm]
    convert w using 1
    apply Finset.sum_congr rfl
    intro j _
    exact Finset.sum_congr rfl fun k _ => by rw [e]
  calc
    2 * energyB x b u u =
        2 * (∑ j, ∑ k, C j k * t j * t k) -
        (∑ j, ∑ k, C j k * t j ^ 2) -
        (∑ j, ∑ k, C j k * t k ^ 2) := by rw [p, w, v]; ring
    _ = _ := by
      simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => ?_
      dsimp [C,t]
      ring

omit [DecidableEq ι] in
theorem Frame.not_constant (f : Frame x z l r) [Nonempty Z] (u : ι → ℝ)
    (hul : u l = 0) (hur : u r = 0) (hu : u ≠ 0) :
    ∃ j k, ell x u (z j) ≠ ell x u (z k) := by
  by_contra! he
  obtain ⟨j⟩ := ‹Nonempty Z›
  have hn : (Fintype.card ι : ℝ) ≠ 0 := by rw [f.card]; positivity
  let a := ell x u (z j) / (Fintype.card ι : ℝ)
  let w (i) := u i + a * x i
  have hw (k) : ell x w (z k) = 0 := by
    have h : ell x w (z k) = ell x u (z k) + a * ell x x (z k) := by
      unfold ell
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => by unfold w; ring
    rw [h, he k j, f.ellx]
    unfold a
    field_simp
    ring
  have hconst (i k : ι) : w i = w k := by
    rw [f.parseval w i, f.parseval w k]
    simp [hw]
  have ha := hconst l r
  simp only [w, hul,hur,zero_add] at ha
  have hx := (f.inside j).1.trans (f.inside j).2
  have heq : a = 0 := (mul_eq_zero.mp (show a * (x l-x r) = 0 by
    rw [mul_sub, ha, sub_self])).resolve_right (sub_ne_zero.mpr hx.ne)
  apply hu
  ext i
  simpa [w, heq, hul] using hconst i l

theorem Frame.energy_pos (f : Frame x z l r) [Nonempty Z] (b u : ι → ℝ)
    (hul : u l = 0) (hur : u r = 0) (hu : u ≠ 0)
    (hl : ∀ i, 0 < ell x b (z i))
    (hq : ∀ i j, i ≠ j → gramQ x (z i) (z j) < gramQ x (z i) (z i)) :
    0 < 2 * energyB x b u u := by
  have he {i j : Z} (h : i ≠ j) : 0 < -coefB x b z i j := by
    have hc : gramQ x (z i) (z j) = gramQ x (z j) (z i) :=
      Finset.sum_congr rfl fun _ _ => by ring
    have h1 := sub_pos.mpr (hq i j h)
    have h2 := sub_pos.mpr (hc.trans_lt (hq j i h.symm))
    apply neg_pos.mpr
    unfold coefB
    rw [f.cross b i j h]
    have hm k : 0 < mass x (z k) := one_div_pos.mpr (f.pos k)
    apply mul_neg_of_pos_of_neg (mul_pos (hm i) (hm j))
    exact mul_neg_of_neg_of_pos
      (div_neg_of_neg_of_pos (by norm_num) (sq_pos_of_ne_zero (sub_ne_zero.mpr (f.zeros.ne h.symm))))
      (add_pos (mul_pos (hl j) h1) (mul_pos (hl i) h2))
  have hn (j k) : 0 ≤ -coefB x b z j k * (ell x u (z j) - ell x u (z k))^2 := by
    by_cases h : j = k
    · simp [h]
    exact mul_nonneg (he h).le (sq_nonneg _)
  obtain ⟨j,k,hjk⟩ := f.not_constant u hul hur hu
  have h : j ≠ k := by rintro rfl; exact hjk rfl
  rw [f.energy_eq]
  refine Finset.sum_pos' (fun i _ => Finset.sum_nonneg (fun a _ => hn i a)) ?_
  refine ⟨j, Finset.mem_univ _, Finset.sum_pos' (fun a _ => hn j a) ?_⟩
  exact ⟨k, Finset.mem_univ _, mul_pos (he h) (sq_pos_of_ne_zero (sub_ne_zero.mpr hjk))⟩

end Nodes1131
