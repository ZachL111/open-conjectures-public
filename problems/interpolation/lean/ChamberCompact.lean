import Chamber
import Mathlib.MeasureTheory.Integral.DominatedConvergence

/-! Compact sublevels of the integral criterion. The continuous inequalities
C_i ≤ r P_i(x_i)^2 exclude collisions even though Lean totalizes division. -/

namespace Nodes1131
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem momentC_pos (x : ι → ℝ) (i : ι) : 0 < momentC x i := by
  have hp : Continuous (omitP x i) :=
    continuous_finsetProd _ (f:=fun j t => t-x j)
      (fun _ _ => continuous_id.sub continuous_const)
  have hab : (-1:ℝ) < 1 := by norm_num
  obtain ⟨t,ht,hn⟩ := (Set.Ioo_infinite hab).exists_notMem_finset (univ.image x)
  have he : omitP x i t ≠ 0 := by
    apply prod_ne_zero_iff.mpr
    intro j _
    exact sub_ne_zero.mpr (fun he => hn (mem_image.mpr ⟨j,mem_univ _,he.symm⟩))
  have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (f:=fun _ => (0:ℝ)) (g:=fun y => omitP x i y ^ 2) hab
    continuous_const.continuousOn (hp.pow 2).continuousOn
    (fun _ _ => sq_nonneg _) ⟨t,⟨ht.1.le,ht.2.le⟩,sq_pos_of_ne_zero he⟩
  rw [intervalIntegral.integral_zero] at h
  exact h

theorem continuous_momentC (i : ι) : Continuous (fun x => momentC x i) := by
  apply intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (f:=fun x t => omitP x i t ^ 2)
  apply Continuous.pow
  unfold omitP
  apply continuous_finsetProd _ (f:=fun j (p : (ι → ℝ) × ℝ) => p.2-p.1 j)
  exact fun j _ => continuous_snd.sub ((continuous_apply j).comp continuous_fst)

theorem continuous_omit_diag (i : ι) : Continuous (fun x => omitP x i (x i)) :=
  continuous_finsetProd (univ.erase i) (f:=fun j (x : ι → ℝ) => x i-x j)
    (fun _ _ => (continuous_apply _).sub (continuous_apply _))

theorem objective_continuousAt {x : ι → ℝ} (hx : Function.Injective x) :
    ContinuousAt objective x := by
  unfold ContinuousAt objective nodeQ
  apply tendsto_finsetSum
  intro i _
  have he : omitP x i (x i) ≠ 0 :=
    prod_ne_zero_iff.mpr fun j hj => sub_ne_zero.mpr (hx.ne (ne_of_mem_erase hj).symm)
  exact (continuousAt_const.div ((continuous_omit_diag i).pow 2).continuousAt
    (pow_ne_zero _ he)).mul (continuous_momentC i).continuousAt

private theorem bounded_terms {x : ι → ℝ} {r : ℝ}
    (hx : Function.Injective x) (hr : objective x ≤ r) (i : ι) :
    momentC x i ≤ r * omitP x i (x i)^2 := by
  have hn : ∀ j ∈ univ, 0 ≤ nodeQ x j * momentC x j :=
    fun j _ => mul_nonneg (div_nonneg zero_le_one (sq_nonneg _)) (momentC_pos x j).le
  have hh := (single_le_sum hn (mem_univ i)).trans hr
  have he : omitP x i (x i) ≠ 0 :=
    prod_ne_zero_iff.mpr fun j hj => sub_ne_zero.mpr (hx.ne (ne_of_mem_erase hj).symm)
  apply (div_le_iff₀ (sq_pos_of_ne_zero he)).mp
  unfold nodeQ at hh
  simpa only [one_div,div_eq_mul_inv,mul_comm,mul_one] using hh

private theorem no_collisions {x : ι → ℝ} {r : ℝ}
    (h : ∀ i, momentC x i ≤ r * omitP x i (x i)^2) :
    Function.Injective x := by
  intro i j hij
  by_contra he
  have h0 : omitP x i (x i) = 0 :=
    prod_eq_zero (mem_erase.mpr ⟨Ne.symm he,mem_univ j⟩) (sub_eq_zero.mpr hij)
  have h1 := h i
  rw [h0,zero_pow (by decide : (2:ℕ) ≠ 0),mul_zero] at h1
  exact (momentC_pos x i).not_ge h1

theorem compact_ordered_sublevel {Y : Type*} [TopologicalSpace Y] [T2Space Y]
    {K : Set Y} (hK : IsCompact K) {g : Y → ι → ℝ} (hg : Continuous g) (r : ℝ) :
    IsCompact {u | u ∈ K ∧ Function.Injective (g u) ∧ objective (g u) ≤ r} := by
  let S := {u | ∀ i, momentC (g u) i ≤ r * omitP (g u) i (g u i)^2}
  have hs : IsClosed S := by
    unfold S
    rw [Set.ofPred_forall]
    apply isClosed_iInter
    intro i
    exact isClosed_le ((continuous_momentC i).comp hg)
      (continuous_const.mul (((continuous_omit_diag i).comp hg).pow 2))
  have ht : ContinuousOn (fun u => objective (g u)) (K ∩ S) := by
    intro u hu
    exact ((objective_continuousAt (no_collisions (r:=r) (x:=g u) hu.2)).comp
      hg.continuousAt).continuousWithinAt
  have he : {u | u ∈ K ∧ Function.Injective (g u) ∧ objective (g u) ≤ r} =
      {u | u ∈ K ∩ S ∧ objective (g u) ≤ r} := by
    ext u
    exact ⟨fun h => ⟨⟨h.1,bounded_terms h.2.1 h.2.2⟩,h.2.2⟩,
      fun h => ⟨h.1.1,no_collisions (r:=r) h.1.2,h.2⟩⟩
  rw [he]
  exact (hK.inter_right hs).of_isClosed_subset
    ((hK.isClosed.inter hs).isClosed_le ht continuousOn_const) (fun _ h => h.1)

theorem compact_weak_chamber (n : ℕ) :
    IsCompact {u : Fin n → ℝ | Monotone (extend u)} := by
  let K := Set.univ.pi (fun _ : Fin n => Set.Icc (-1:ℝ) 1)
  have hk : IsCompact K := isCompact_univ_pi fun _ => isCompact_Icc
  apply hk.of_isClosed_subset
  · have he : {u : Fin n → ℝ | Monotone (extend u)} =
        ⋂ i, ⋂ j, ⋂ (_ : i ≤ j), {u : Fin n → ℝ | extend u i ≤ extend u j} := by
      ext u
      simp only [Set.mem_ofPred_eq,Set.mem_iInter]
      exact ⟨fun h _ _ he => h he, fun h _ _ he => h _ _ he⟩
    rw [he]
    exact isClosed_iInter fun i => isClosed_iInter fun j => isClosed_iInter fun _ =>
      isClosed_le ((continuous_apply i).comp (continuous_extend n))
        ((continuous_apply j).comp (continuous_extend n))
  · intro u hu
    change Monotone (extend u) at hu
    apply Set.mem_univ_pi.mpr
    intro i
    have h1 := hu (Fin.zero_le i.castSucc.succ)
    have h2 := hu (Fin.le_last i.castSucc.succ)
    simpa only [extend_left,extend_right,extend_mid,Set.mem_Icc] using And.intro h1 h2

theorem chamber_sublevel (n : ℕ) (r : ℝ) :
    IsCompact {u | u ∈ chamber n ∧ objective (extend u) ≤ r} := by
  have he : {u | u ∈ chamber n ∧ objective (extend u) ≤ r} =
      {u : Fin n → ℝ | Monotone (extend u) ∧ Function.Injective (extend u) ∧
        objective (extend u) ≤ r} := by
    ext u
    change (StrictMono (extend u) ∧ _) ↔ Monotone (extend u) ∧ _
    exact ⟨fun h => ⟨h.1.monotone,h.1.injective,h.2⟩,
      fun h => ⟨h.1.strictMono_of_injective h.2.1,h.2.2⟩⟩
  rw [he]
  exact compact_ordered_sublevel (compact_weak_chamber n) (continuous_extend n) r

theorem chamber_continuous (n : ℕ) :
    ContinuousOn (fun u => objective (extend u)) (chamber n) := by
  intro u hu
  change StrictMono (extend u) at hu
  exact ((objective_continuousAt hu.injective).comp
    (continuous_extend n).continuousAt).continuousWithinAt

#print axioms chamber_sublevel

end Nodes1131
