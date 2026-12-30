import Fejer
open Set Filter Topology Metric
open MeasureTheory

/-!
Reduction to the fixed-endpoint chamber by affine stretching.

A configuration whose integral is at most two improves strictly when its
proper hull is stretched to the whole interval. Above two, Fejér's node
set supplies a better configuration, stretched if necessary.
-/
noncomputable section
namespace Nodes1131
namespace Endpoint

variable {n : ℕ} {x : Fin (n+2) → ℝ} {t : ℝ}

private def S {ι : Type*} [Fintype ι] [DecidableEq ι] (x : ι → ℝ) (t : ℝ) :=
  ∑ i, cardPoly x i t ^ 2

private theorem cont (x : Fin (n+2) → ℝ) : Continuous (S x) := by
  unfold S cardPoly omitP
  exact continuous_finsetSum _ fun _ _ ↦
    ((continuous_finsetProd _ fun _ _ ↦ continuous_id.sub continuous_const).div_const _).pow 2

private theorem single_le (x : Fin (n+2) → ℝ) (i : Fin (n+2)) (t : ℝ) :
    cardPoly x i t ^ 2 ≤ S x t :=
  Finset.single_le_sum (fun j _ ↦ sq_nonneg (cardPoly x j t)) (Finset.mem_univ i)

private theorem at_node (hx : StrictMono x) (i : Fin (n+2)) : 1 ≤ S x (x i) := by
  have h := single_le x i (x i)
  simpa [cardPoly, Fejer.omit_ne hx.injective i] using h

private theorem exterior (i : Fin (n+2))
    (h : ∀ j, j ≠ i → 1 < (t - x j) / (x i - x j)) :
    1 < S x t := by
  have hne : (Finset.univ.erase i).Nonempty := by
    obtain ⟨j, hj⟩ := exists_ne i
    exact ⟨j, Finset.mem_erase.mpr ⟨hj, Finset.mem_univ _⟩⟩
  have hlt : 1 < cardPoly x i t := by
    rw [cardPoly, omitP, omitP, ← Finset.prod_div_distrib]
    simpa only [Finset.prod_const_one] using Finset.prod_lt_prod_of_nonempty
      (f := fun _ ↦ (1 : ℝ)) (g := fun j ↦ (t - x j) / (x i - x j))
      (fun _ _ ↦ zero_lt_one) (fun j hj ↦ h j (Finset.mem_erase.mp hj).1) hne
  exact lt_of_lt_of_le (by nlinarith [sq_nonneg (cardPoly x i t - 1)]) (single_le x i t)

private theorem left_exterior (hx : StrictMono x) (ht : t < x 0) : 1 < S x t := by
  refine exterior 0 fun j hj ↦ ?_
  apply (one_lt_div_of_neg (sub_neg.mpr (hx ((Fin.zero_le j).lt_of_ne hj.symm)))).mpr
  exact sub_lt_sub_right ht _

private theorem right_exterior (hx : StrictMono x) (ht : x (Fin.last (n+1)) < t) :
    1 < S x t := by
  refine exterior (Fin.last (n+1)) fun j hj ↦ ?_
  apply (one_lt_div (sub_pos.mpr (hx ((Fin.le_last j).lt_of_ne hj)))).mpr
  exact sub_lt_sub_right ht _


private theorem tail {a b : ℝ} (hab : a ≤ b)
    (hle : ∀ t ∈ Icc a b, 1 ≤ S x t) (hlt : ∀ t ∈ Ioo a b, 1 < S x t) :
    b - a ≤ (∫ t in a..b, S x t) ∧ (a < b → b - a < ∫ t in a..b, S x t) := by
  have hstrict : a < b → b - a < ∫ t in a..b, S x t := by
    intro h
    obtain ⟨t, ha, hb⟩ := exists_between h
    have hI := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
      (f := fun _ ↦ (1 : ℝ)) (g := S x) h continuousOn_const (cont x).continuousOn
      (fun t ht ↦ hle t ⟨ht.1.le, ht.2⟩) ⟨t, ⟨ha.le, hb.le⟩, hlt t ⟨ha, hb⟩⟩
    simpa [intervalIntegral.integral_const] using hI
  refine ⟨?_, hstrict⟩
  rcases hab.eq_or_lt with h | h
  · simp [h]
  · exact (hstrict h).le

private theorem hull_lt (hx : StrictMono x) (hb : ∀ i, x i ∈ Icc (-1 : ℝ) 1)
    (hmiss : x 0 ≠ -1 ∨ x (Fin.last (n+1)) ≠ 1)
    (hle : integralSum x ≤ 2) :
    (∫ t in x 0..x (Fin.last (n+1)), S x t) <
      (x (Fin.last (n+1)) - x 0) / 2 * integralSum x := by
  let a := x 0
  let b := x (Fin.last (n+1))
  have ha : -1 ≤ a := (hb 0).1
  have hb' : b ≤ 1 := (hb _).2
  obtain ⟨hL, hL'⟩ := tail (x := x) ha (by
    intro t ht
    rcases ht.2.eq_or_lt with he | he
    · rw [he]
      exact at_node hx _
    · exact (left_exterior hx he).le) (fun _ ht ↦ left_exterior hx ht.2)
  obtain ⟨hR, hR'⟩ := tail (x := x) hb' (by
    intro t ht
    rcases ht.1.eq_or_lt with he | he
    · rw [← he]
      exact at_node hx _
    · exact (right_exterior hx he).le) (fun _ ht ↦ right_exterior hx ht.1)
  have htail : a - (-1) + (1 - b) <
      (∫ t in (-1 : ℝ)..a, S x t) + (∫ t in b..1, S x t) := by
    rcases hmiss with h | h
    · exact add_lt_add_of_lt_of_le (hL' (ha.lt_of_ne h.symm)) hR
    · exact add_lt_add_of_le_of_lt hL (hR' (hb'.lt_of_ne h))
  have hint : ∀ c d, IntervalIntegrable (S x) volume c d :=
    fun c d ↦ (cont x).intervalIntegrable c d
  have hi : (∫ t in (-1 : ℝ)..a, S x t) + (∫ t in a..b, S x t) +
      (∫ t in b..1, S x t) = integralSum x := by
    rw [intervalIntegral.integral_add_adjacent_intervals (hint _ _) (hint _ _),
      intervalIntegral.integral_add_adjacent_intervals (hint _ _) (hint _ _)]
    rfl
  have hg : 0 ≤ a - (-1) + (1 - b) := add_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb')
  change (∫ t in a..b, S x t) < (b-a) / 2 * integralSum x
  nlinarith only [htail, hi, mul_nonneg hg (sub_nonneg.mpr hle)]


private theorem card_rescale (x : Fin (n+2) → ℝ) {c : ℝ} (hc : 0 < c) (d t : ℝ)
    (i : Fin (n+2)) :
    cardPoly (fun j ↦ (x j - d) / c) i t = cardPoly x i (c*t+d) := by
  simp only [cardPoly, omitP, ← Finset.prod_div_distrib]
  refine Finset.prod_congr rfl fun j _ ↦ ?_
  rw [show c*t+d - x j = c * (t - (x j - d) / c) by field_simp; ring,
    show x i - x j = c * ((x i - d) / c - (x j - d) / c) by field_simp; ring,
    mul_div_mul_left _ _ hc.ne']

private theorem stretch (hx : StrictMono x) (hb : ∀ i, x i ∈ Icc (-1 : ℝ) 1)
    (hmiss : x 0 ≠ -1 ∨ x (Fin.last (n+1)) ≠ 1)
    (hle : integralSum x ≤ 2) :
    ∃ u ∈ chamber n, integralSum (extend u) < integralSum x := by
  let a := x 0
  let b := x (Fin.last (n+1))
  let c := (b - a) / 2
  let d := (b + a) / 2
  have hab : a < b := hx (show (0 : Fin (n+2)) < Fin.last (n+1) from Nat.succ_pos n)
  have hc : 0 < c := half_pos (sub_pos.mpr hab)
  let y := fun i ↦ (x i - d) / c
  have hy : StrictMono y := by
    intro i j hij
    exact div_lt_div_of_pos_right (sub_lt_sub_right (hx hij) _) hc
  have hyl : y 0 = -1 := by
    change (a - d) / c = -1
    rw [div_eq_iff hc.ne']
    unfold c d
    ring
  have hyr : y (Fin.last (n+1)) = 1 := by
    change (b - d) / c = 1
    rw [div_eq_iff hc.ne']
    unfold c d
    ring
  obtain ⟨u, hu, hu'⟩ := exists_extend hy hyl hyr
  refine ⟨u, hu, ?_⟩
  have hI : integralSum y = c⁻¹ * ∫ t in a..b, S x t := by
    change (∫ t in (-1 : ℝ)..1, S y t) = _
    have hSy : S y = fun t ↦ S x (c*t+d) :=
      funext fun t ↦ Finset.sum_congr rfl fun i _ ↦ congrArg (· ^ 2) (card_rescale x hc d t i)
    rw [hSy, intervalIntegral.integral_comp_mul_add (S x) hc.ne' d,
      show c * (-1) + d = a by unfold c d; ring,
      show c * 1 + d = b by unfold c d; ring, smul_eq_mul]
  rw [hu', hI, inv_mul_lt_iff₀ hc]
  exact hull_lt hx hb hmiss hle

/-- A fixed-endpoint competitor with criterion at most two. -/
theorem exists_competitor (n : ℕ) : ∃ u ∈ chamber n, integralSum (extend u) ≤ 2 := by
  obtain ⟨x, hx, hb, hS⟩ := Fejer.exists_nodes n
  have hI : integralSum x ≤ 2 := by
    have hi := intervalIntegral.integral_mono_on
      (μ := volume) (f := S x) (g := fun _ ↦ (1 : ℝ)) (by norm_num : (-1 : ℝ) ≤ 1)
      ((cont x).intervalIntegrable _ _) (continuous_const.intervalIntegrable _ _) hS
    change (∫ t in (-1 : ℝ)..1, S x t) ≤ 2
    norm_num [intervalIntegral.integral_const] at hi
    exact hi
  by_cases he : x 0 ≠ -1 ∨ x (Fin.last (n+1)) ≠ 1
  · obtain ⟨u, hu, hu'⟩ := stretch hx hb he hI
    exact ⟨u, hu, hu'.le.trans hI⟩
  · push Not at he
    obtain ⟨u, hu, hu'⟩ := exists_extend hx he.1 he.2
    exact ⟨u, hu, hu' ▸ hI⟩

end Endpoint

/-- Any ordered configuration omitting an endpoint admits a strictly better
configuration with both endpoints fixed. -/
theorem endpoint_reduction {n : ℕ} {x : Fin (n+2) → ℝ} (hx : StrictMono x)
    (hb : ∀ i, x i ∈ Icc (-1 : ℝ) 1)
    (hmiss : x 0 ≠ -1 ∨ x (Fin.last (n+1)) ≠ 1) :
    ∃ u ∈ chamber n, integralSum (extend u) < integralSum x := by
  rcases le_or_gt (integralSum x) 2 with h | h
  · exact Endpoint.stretch hx hb hmiss h
  · obtain ⟨u, hu, hu'⟩ := Endpoint.exists_competitor n
    exact ⟨u, hu, hu'.trans_lt h⟩

end Nodes1131
end
