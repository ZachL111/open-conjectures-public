import Edges

/-! A divided-difference identity and symmetrization of the second variation. -/
noncomputable section
namespace Nodes1131
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ}

omit [Fintype ι] [DecidableEq ι] in
lemma partial_term (hx : Function.Injective x) (b u : ι → ℝ)
    {i j k : ι} (hij : i ≠ j) (hik : i ≠ k) :
    (medge x b i k * (u i - u k) - medge x b j k * (u j - u k)) / (x i - x j) =
    medge x b i j * slope x u i k + medge x b j k * (slope x u i j - slope x u i k) := by
  by_cases hjk : j = k
  · subst k
    simp [slope, mul_div_assoc]
  have h₁ := sub_ne_zero.mpr (hx.ne hij)
  have h₂ := sub_ne_zero.mpr (hx.ne hik)
  have h₄ := sub_ne_zero.mpr (hx.ne hij.symm)
  have h₅ := sub_ne_zero.mpr (hx.ne hik.symm)
  have h₆ := sub_ne_zero.mpr (hx.ne (Ne.symm hjk))
  unfold medge slope
  field_simp
  ring

lemma partial_slope (hx : Function.Injective x) (b u : ι → ℝ)
    {i j : ι} (hij : i ≠ j) :
    slope x (lap (medge x b) u) i j -
      medge x b i j * (slope x u i j + ∑ k, slope x u i k) =
    ∑ k ∈ Finset.univ.erase i, medge x b j k * (slope x u i j - slope x u i k) := by
  let f (k : ι) :=
    (medge x b i k * (u i - u k) - medge x b j k * (u j - u k)) / (x i - x j)
  have he : slope x (lap (medge x b) u) i j = ∑ k, f k := by
    unfold slope lap f
    rw [← Finset.sum_sub_distrib, div_eq_mul_inv, Finset.sum_mul]
    simp only [div_eq_mul_inv]
  have hi : f i = medge x b i j * slope x u i j := by
    unfold f slope
    rw [medge_symm x b j i]
    ring
  have hr : ∑ k ∈ Finset.univ.erase i, f k =
      ∑ k ∈ Finset.univ.erase i, (medge x b i j * slope x u i k +
        medge x b j k * (slope x u i j - slope x u i k)) :=
    Finset.sum_congr rfl fun k hk => partial_term hx b u hij (Finset.mem_erase.mp hk).1.symm
  rw [he, ← Finset.add_sum_erase _ f (Finset.mem_univ i), hi, hr, Finset.sum_add_distrib,
    ← Finset.mul_sum, Finset.sum_erase_eq_sub (Finset.mem_univ i)]
  have hz : slope x u i i = 0 := by simp [slope]
  rw [hz]
  ring

omit [Fintype ι] [DecidableEq ι] in
lemma double_slope (x b d : ι → ℝ) (s : Finset ι) :
    2 * (∑ j ∈ s, d j * ∑ k ∈ s, medge x b j k * (d j - d k)) =
    ∑ j ∈ s, ∑ k ∈ s, medge x b j k * (d j - d k) * (d j - d k) := by
  let F (j k) := d j * (medge x b j k * (d j - d k))
  have hh : (∑ j ∈ s, ∑ k ∈ s, F j k) = ∑ j ∈ s, ∑ k ∈ s, F k j := Finset.sum_comm
  rw [two_mul]
  have hs (j) : d j * (∑ k ∈ s, medge x b j k * (d j - d k)) = ∑ k ∈ s, F j k :=
    Finset.mul_sum _ _ _
  simp_rw [hs]
  conv_lhs => rhs; rw [hh]
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  unfold F
  rw [medge_symm x b k j]
  ring

lemma variation_row (hx : Function.Injective x) (b u : ι → ℝ) (i : ι) :
    (-2 * nodeQ x i * ∑ k, slope x u i k) * varRow x b u i +
    nodeQ x i * ∑ j, ((2 * slope x (lap (medge x b) u) i j -
      medge x b i j * slope x u i j) * slope x u i j +
        medge x b i j * (-(slope x u i j ^ 2))) =
    nodeQ x i * ∑ j ∈ Finset.univ.erase i, ∑ k ∈ Finset.univ.erase i,
      medge x b j k * (slope x u i j - slope x u i k) *
        (slope x u i j - slope x u i k) := by
  rw [← double_slope x b (slope x u i)]
  let F (j : ι) := slope x u i j *
    (slope x (lap (medge x b) u) i j - medge x b i j *
      (slope x u i j + ∑ k, slope x u i k))
  have h : (∑ j ∈ Finset.univ.erase i, slope x u i j *
      ∑ k ∈ Finset.univ.erase i, medge x b j k * (slope x u i j - slope x u i k)) =
      ∑ j, F j := by
    rw [← Finset.add_sum_erase _ F (Finset.mem_univ i),
        show F i = 0 by simp [F, slope], zero_add]
    refine Finset.sum_congr rfl fun j hj => ?_
    unfold F
    rw [partial_slope hx b u (Finset.mem_erase.mp hj).1.symm]
  rw [h, varRow, Finset.mul_sum, Finset.mul_sum _ _ (nodeQ x i), ← Finset.sum_add_distrib]
  conv_rhs => rw [← mul_assoc, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by unfold F; ring

end Nodes1131
