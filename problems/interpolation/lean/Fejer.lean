import Chamber
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Analysis.Normed.Module.FiniteDimension
open Set Filter Topology Metric

/-!
Fejér's inequality for a Vandermonde-maximizing configuration.

For a cardinal polynomial Lⱼ and j≠i let Cᵢⱼ(s)=Lⱼ(s)/(s−xᵢ),
defined even at xᵢ by removing the factor.  Squaring the partition
of unity and pairing the cross terms proves the Hermite identity

  1 = ∑ᵢ Lᵢ(t)² [1 + 2(t−xᵢ) ∑ⱼ≠ᵢ Cᵢⱼ(xᵢ)].

Replacing one node in a Vandermonde maximizer shows each bracket is
at least one throughout the interval. This avoids root multiplicities.
-/
noncomputable section
namespace Nodes1131.Fejer
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ} {i j : ι}

theorem omit_ne (hx : Function.Injective x) (i : ι) : omitP x i (x i) ≠ 0 := by
  refine prod_ne_zero_iff.mpr fun j hj ↦ sub_ne_zero.mpr ?_
  exact hx.ne (mem_erase.mp hj).1.symm

theorem cardinal_sum [Nonempty ι] (hx : Function.Injective x) (t : ℝ) :
    ∑ i, cardPoly x i t = 1 := by
  have h := congrArg (Polynomial.evalRingHom t)
    (Lagrange.sum_basis hx.injOn (univ_nonempty (α := ι)))
  rw [map_sum, map_one] at h
  refine Eq.trans (sum_congr rfl ?_) h
  intro i _
  rw [Lagrange.basis, map_prod, cardPoly, omitP, omitP, ← Finset.prod_div_distrib]
  exact prod_congr rfl fun j _ ↦ by
    simp [Lagrange.basisDivisor, div_eq_inv_mul]

private def twoOmit (x : ι → ℝ) (i j : ι) (s : ℝ) : ℝ :=
  ∏ k ∈ (univ.erase i).erase j, (s - x k)

private theorem twoOmit_symm (x : ι → ℝ) (i j : ι) (s : ℝ) :
    twoOmit x i j s = twoOmit x j i s := by
  unfold twoOmit
  rw [erase_right_comm]

private theorem omit_factor (x : ι → ℝ) (hij : i ≠ j) (s : ℝ) :
    omitP x j s = (s - x i) * twoOmit x i j s := by
  rw [twoOmit_symm]
  exact (mul_prod_erase _ (fun k ↦ s - x k)
    (show i ∈ univ.erase j from mem_erase.mpr ⟨hij, mem_univ _⟩)).symm

private def coeff (x : ι → ℝ) (i j : ι) (s : ℝ) :=
  twoOmit x i j s / omitP x j (x j)

private theorem card_factor (x : ι → ℝ) (hij : i ≠ j) (s : ℝ) :
    cardPoly x j s = (s - x i) * coeff x i j s := by
  rw [cardPoly, omit_factor x hij, coeff, mul_div_assoc]

private def row (x : ι → ℝ) (i : ι) (s : ℝ) :=
  ∑ j ∈ univ.erase i, coeff x i j s

private theorem row_factor [Nonempty ι] (hx : Function.Injective x) (i : ι) (s : ℝ) :
    1 - cardPoly x i s = (s - x i) * row x i s := by
  rw [← cardinal_sum hx s, ← Finset.sum_erase_eq_sub (mem_univ i), row, Finset.mul_sum]
  exact sum_congr rfl fun _ hj ↦ card_factor x (mem_erase.mp hj).1.symm s


private def cross (x : ι → ℝ) (t : ℝ) (i j : ι) :=
  (t - x i) * cardPoly x i t ^ 2 * coeff x i j (x i)

private theorem cross_scaled (hx : Function.Injective x) (hij : i ≠ j) (t : ℝ) :
    (x i - x j) * cross x t i j =
      (t - x j) * cardPoly x i t * cardPoly x j t := by
  have hi := omit_ne hx i
  have hj := omit_ne hx j
  have hfi : (x i - x j) * twoOmit x i j (x i) = omitP x i (x i) := by
    rw [twoOmit_symm]
    exact (omit_factor _ hij.symm _).symm
  have hft : omitP x i t = (t - x j) * twoOmit x i j t := by
    rw [twoOmit_symm]
    exact omit_factor _ hij.symm _
  unfold cross cardPoly coeff
  rw [hft, omit_factor x hij t]
  field_simp
  grind

private theorem cross_pair (hx : Function.Injective x) (hij : i ≠ j) (t : ℝ) :
    cardPoly x i t * cardPoly x j t = cross x t i j + cross x t j i := by
  have h1 := cross_scaled hx hij t
  have h2 := cross_scaled hx hij.symm t
  apply mul_left_cancel₀ (sub_ne_zero.mpr (hx.ne hij))
  grind

private theorem cross_rows (x : ι → ℝ) (t : ℝ) :
    ∑ i, ∑ j ∈ univ.erase i, cross x t j i =
      ∑ i, ∑ j ∈ univ.erase i, cross x t i j := by
  simp_rw [Finset.sum_erase_eq_sub (mem_univ _), Finset.sum_sub_distrib]
  exact congrArg (· - _) sum_comm

private theorem hermite [Nonempty ι] (hx : Function.Injective x) (t : ℝ) :
    1 = (∑ i, cardPoly x i t ^ 2) +
      2 * ∑ i, (t - x i) * cardPoly x i t ^ 2 * row x i (x i) := by
  have hpair : ∀ i : ι, ∑ j ∈ univ.erase i, cardPoly x i t * cardPoly x j t =
      (∑ j ∈ univ.erase i, cross x t i j) + ∑ j ∈ univ.erase i, cross x t j i := by
    intro i
    rw [← Finset.sum_add_distrib]
    exact sum_congr rfl fun _ hj ↦ cross_pair hx (mem_erase.mp hj).1.symm t
  have hrow : ∀ i, (t - x i) * cardPoly x i t ^ 2 * row x i (x i) =
      ∑ j ∈ univ.erase i, cross x t i j := by
    intro i
    rw [row, Finset.mul_sum]
    rfl
  calc
    1 = (∑ i, cardPoly x i t) * (∑ j, cardPoly x j t) := by rw [cardinal_sum hx, one_mul]
    _ = ∑ i, (cardPoly x i t ^ 2 +
        ∑ j ∈ univ.erase i, cardPoly x i t * cardPoly x j t) := by
      rw [Finset.sum_mul]
      refine sum_congr rfl fun i _ ↦ ?_
      rw [Finset.mul_sum, ← add_sum_erase _ _ (mem_univ i), pow_two]
    _ = _ := by
      simp_rw [hpair, hrow, Finset.sum_add_distrib, cross_rows x t, two_mul]


private def volume (x : ι → ℝ) : ℝ := |∏ i, omitP x i (x i)|

private theorem volume_cont : Continuous (volume : (ι → ℝ) → ℝ) :=
  (continuous_finsetProd _ fun i _ ↦ continuous_finsetProd _ fun j _ ↦
    (continuous_apply i).sub (continuous_apply j)).abs

private theorem volume_pos_iff : 0 < volume x ↔ Function.Injective x := by
  rw [volume, abs_pos, Finset.prod_ne_zero_iff]
  refine ⟨fun h i j hij ↦ ?_, fun hx i _ ↦ omit_ne hx i⟩
  by_contra hne
  have h' := Finset.prod_ne_zero_iff.mp (h i (mem_univ i)) j
    (mem_erase.mpr ⟨Ne.symm hne, mem_univ j⟩)
  exact h' (sub_eq_zero.mpr hij)

private theorem update_self_omit (x : ι → ℝ) (i : ι) (s : ℝ) :
    omitP (Function.update x i s) i ((Function.update x i s) i) = omitP x i s := by
  rw [Function.update_self]
  exact prod_congr rfl fun j hj ↦ by rw [Function.update_of_ne (mem_erase.mp hj).1]

private theorem update_other_omit (hx : Function.Injective x) (hij : i ≠ j) (s : ℝ) :
    omitP (Function.update x i s) j ((Function.update x i s) j) =
      ((s - x j) / (x i - x j)) * omitP x j (x j) := by
  have h : twoOmit (Function.update x i s) i j (x j) = twoOmit x i j (x j) := by
    refine prod_congr rfl fun k hk ↦ ?_
    rw [Function.update_of_ne (mem_erase.mp (mem_erase.mp hk).2).1]
  rw [Function.update_of_ne hij.symm, omit_factor _ hij, omit_factor x hij,
    Function.update_self, h]
  have hn := sub_ne_zero.mpr (hx.ne hij)
  field_simp
  ring

private theorem volume_update (hx : Function.Injective x) (i : ι) (s : ℝ) :
    volume (Function.update x i s) = cardPoly x i s ^ 2 * volume x := by
  have h : ∏ j ∈ univ.erase i, omitP (Function.update x i s) j ((Function.update x i s) j) =
      cardPoly x i s * ∏ j ∈ univ.erase i, omitP x j (x j) := by
    rw [cardPoly, omitP, omitP, ← Finset.prod_div_distrib, ← Finset.prod_mul_distrib]
    exact prod_congr rfl fun j hj ↦ update_other_omit hx (mem_erase.mp hj).1.symm s
  have h' : ∏ j, omitP (Function.update x i s) j ((Function.update x i s) j) =
      cardPoly x i s ^ 2 * ∏ j, omitP x j (x j) := by
    rw [← mul_prod_erase _ _ (mem_univ i), h, update_self_omit,
      ← mul_prod_erase univ (fun j ↦ omitP x j (x j)) (mem_univ i), cardPoly]
    have hi := omit_ne hx i
    field_simp
  rw [volume, volume, h', abs_mul, abs_of_nonneg (sq_nonneg _)]


variable {n : ℕ}

private def ordered (n : ℕ) :=
  (Icc (fun _ : Fin (n+2) ↦ (-1 : ℝ)) (fun _ ↦ 1)) ∩ {x | Monotone x}

private theorem ordered_compact (n : ℕ) : IsCompact (ordered n) := by
  apply isCompact_Icc.inter_right
  have he : {x : Fin (n+2) → ℝ | Monotone x} =
      ⋂ i : Fin (n+1), {x | x i.castSucc ≤ x i.succ} := by
    ext x
    simp only [Set.mem_ofPred_eq, Set.mem_iInter, Fin.monotone_iff_le_succ]
  rw [he]
  exact isClosed_iInter fun i ↦ isClosed_le (continuous_apply _) (continuous_apply _)

private theorem strict_open (n : ℕ) : IsOpen {x : Fin (n+2) → ℝ | StrictMono x} := by
  have he : {x : Fin (n+2) → ℝ | StrictMono x} =
      ⋂ i : Fin (n+1), {x | x i.castSucc < x i.succ} := by
    ext x
    simp only [Set.mem_ofPred_eq, Set.mem_iInter, Fin.strictMono_iff_lt_succ]
  rw [he]
  exact isOpen_iInter_of_finite fun i ↦ isOpen_lt (continuous_apply _) (continuous_apply _)

private theorem maximizer (n : ℕ) :
    ∃ x ∈ ordered n, StrictMono x ∧ IsMaxOn volume (ordered n) x := by
  obtain ⟨u, hu⟩ := chamber_nonempty n
  change StrictMono (extend u) at hu
  have hu' : extend u ∈ ordered n := by
    refine ⟨⟨fun i ↦ ?_, fun i ↦ ?_⟩, hu.monotone⟩
    · simpa using hu.monotone (Fin.zero_le i)
    · simpa using hu.monotone (Fin.le_last i)
  obtain ⟨x, hx, hm⟩ := (ordered_compact n).exists_isMaxOn ⟨_, hu'⟩ volume_cont.continuousOn
  have hp := (volume_pos_iff.mpr hu.injective).trans_le (hm hu')
  exact ⟨x, hx, Monotone.strictMono_of_injective hx.2 (volume_pos_iff.mp hp), hm⟩

private theorem row_cont (x : ι → ℝ) (i : ι) : Continuous (row x i) := by
  unfold row coeff twoOmit
  exact continuous_finsetSum _ fun _ _ ↦
    (continuous_finsetProd _ fun _ _ ↦ continuous_id.sub continuous_const).div_const _


private theorem row_sign {x : Fin (n+2) → ℝ} (hx : x ∈ ordered n) (hs : StrictMono x)
    (hm : IsMaxOn volume (ordered n) x) {t : ℝ} (ht : t ∈ Icc (-1 : ℝ) 1)
    (i : Fin (n+2)) : 0 ≤ (t - x i) * row x i (x i) := by
  let p := fun a : ℝ ↦ x i + a * (t - x i)
  let y := fun a ↦ Function.update x i (p a)
  have hp : Continuous p := continuous_const.add (continuous_id.mul continuous_const)
  have hp0 : p 0 = x i := by simp [p]
  have hy : Continuous y := (continuous_update i).comp (continuous_const.prodMk hp)
  have hy0 : y 0 = x := by simp [y, hp0]
  have hys : ∀ᶠ a in 𝓝 (0 : ℝ), StrictMono (y a) :=
    hy.continuousAt.preimage_mem_nhds ((strict_open n).mem_nhds (hy0.symm ▸ hs))
  have hc : Continuous (fun a ↦ (t - x i) * row x i (p a)) :=
    continuous_const.mul ((row_cont x i).comp hp)
  have hl : Tendsto (fun a ↦ (t - x i) * row x i (p a)) (𝓝[>] (0 : ℝ))
      (𝓝 ((t - x i) * row x i (x i))) := by
    simpa only [hp0] using hc.continuousAt.continuousWithinAt
      (x := (0 : ℝ)) (s := Ioi 0) |>.tendsto
  refine ge_of_tendsto hl ?_
  have hpos : ∀ᶠ a : ℝ in 𝓝[>] 0, 0 < a := self_mem_nhdsWithin
  filter_upwards [hpos, (eventually_le_nhds (zero_lt_one : (0:ℝ) < 1)).filter_mono
    nhdsWithin_le_nhds, hys.filter_mono nhdsWithin_le_nhds] with a ha ha' hya
  have hb : ∀ j, y a j ∈ Icc (-1 : ℝ) 1 := by
    intro j
    by_cases h : j = i
    · subst j
      rw [show y a i = p a by simp [y]]
      exact (convex_Icc _ _).add_smul_sub_mem ⟨hx.1.1 i, hx.1.2 i⟩ ht ⟨ha.le, ha'⟩
    · rw [show y a j = x j from Function.update_of_ne h _ _]
      exact ⟨hx.1.1 j, hx.1.2 j⟩
  have hv : volume (Function.update x i (p a)) ≤ volume x :=
    hm (show y a ∈ ordered n from ⟨⟨fun j ↦ (hb j).1, fun j ↦ (hb j).2⟩, hya.monotone⟩)
  rw [volume_update hs.injective] at hv
  have hsq := (mul_le_mul_iff_left₀ (volume_pos_iff.mpr hs.injective)).mp (hv.trans_eq (one_mul (volume x)).symm)
  have hle : 0 ≤ 1 - cardPoly x i (p a) :=
    sub_nonneg.mpr ((le_abs_self _).trans ((sq_le_one_iff_abs_le_one _).mp hsq))
  rw [row_factor hs.injective, show p a - x i = a * (t - x i) by simp [p], mul_assoc] at hle
  exact nonneg_of_mul_nonneg_right hle ha

/-- Existence of a node set on which the sum of squared cardinal polynomials
is at most one at every point of the interval. -/
theorem exists_nodes (n : ℕ) : ∃ x : Fin (n+2) → ℝ,
    StrictMono x ∧ (∀ i, x i ∈ Icc (-1 : ℝ) 1) ∧
    ∀ t ∈ Icc (-1 : ℝ) 1, ∑ i, cardPoly x i t ^ 2 ≤ 1 := by
  obtain ⟨x, hx, hs, hm⟩ := maximizer n
  refine ⟨x, hs, fun i ↦ ⟨hx.1.1 i, hx.1.2 i⟩, ?_⟩
  intro t ht
  have h : 0 ≤ ∑ i, (t - x i) * cardPoly x i t ^ 2 * row x i (x i) := by
    refine sum_nonneg fun i _ ↦ ?_
    rw [mul_right_comm]
    exact mul_nonneg (row_sign hx hs hm ht i) (sq_nonneg _)
  linarith [hermite hs.injective t]

end Nodes1131.Fejer
end
