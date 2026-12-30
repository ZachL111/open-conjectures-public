import Nodes
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add

namespace Nodes1131
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- On a gap, the derivative of the nodal polynomial is the polynomial
times its sum of reciprocal distances. -/
theorem poly_hasDerivAt_gap (x : ι → ℝ) (t : ℝ) (ht : ∀ i, t ≠ x i) :
    HasDerivAt (poly x) (poly x t * ∑ i, vel x t i) t := by
  have h : ∀ i ∈ (univ : Finset ι), HasDerivAt (fun y => y - x i) (1:ℝ) t :=
    fun i _ => (hasDerivAt_id' t).sub_const (x i)
  have h' := HasDerivAt.fun_finsetProd (f:=fun i y => y-x i)
    (f':=fun _ => (1:ℝ)) h
  have he : (∑ i, (∏ j ∈ univ.erase i, (t-x j)) • (1:ℝ)) =
      poly x t * ∑ i, vel x t i := by
    rw [mul_sum]
    apply sum_congr rfl
    intro i _
    unfold poly vel
    rw [← mul_prod_erase _ _ (mem_univ i), smul_eq_mul]
    have hi := sub_ne_zero.mpr (ht i)
    field_simp
  rw [he] at h'
  exact h'

theorem poly_rolle {x : ι → ℝ} {p q : ι} (hpq : x p < x q)
    (hn : ∀ t, x p < t → t < x q → ∀ i, t ≠ x i) :
    ∃ t, x p < t ∧ t < x q ∧ ∑ i, vel x t i = 0 := by
  have hc : Continuous (poly x) :=
    continuous_finsetProd _ (f:=fun i t => t-x i)
      (fun _ _ => continuous_id.sub continuous_const)
  have he : poly x (x p) = poly x (x q) := by
    have hz : ∀ i, poly x (x i) = 0 :=
      fun i => prod_eq_zero (mem_univ i) (sub_self _)
    rw [hz, hz]
  obtain ⟨t,ht,hz⟩ := exists_hasDerivAt_eq_zero
    (f':=fun t => poly x t * ∑ i, vel x t i) hpq hc.continuousOn he
      (fun t ht => poly_hasDerivAt_gap x t (hn t ht.1 ht.2))
  have hp : poly x t ≠ 0 :=
    prod_ne_zero_iff.mpr (fun i _ => sub_ne_zero.mpr (hn t ht.1 ht.2 i))
  exact ⟨t,ht.1,ht.2,(mul_eq_zero.mp hz).resolve_left hp⟩

/-- Every strictly increasing list of at least two real nodes admits an
interlacing frame of critical points. -/
theorem exists_frame {n : ℕ} {x : Fin (n+2) → ℝ} (hx : StrictMono x) :
    ∃ z : Fin (n+1) → ℝ, Frame x z 0 (Fin.last (n+1)) := by
  have hgap : ∀ (j : Fin (n+1)) t, x j.castSucc < t → t < x j.succ →
      ∀ i, t ≠ x i := by
    intro j t hl hr i
    rcases le_or_gt i j.castSucc with h|h
    · exact ((hx.monotone h).trans_lt hl).ne'
    · exact (hr.trans_le (hx.monotone (Fin.castSucc_lt_iff_succ_le.mp h))).ne
  have hroot (j : Fin (n+1)) :
      ∃ t, x j.castSucc < t ∧ t < x j.succ ∧ ∑ i, vel x t i = 0 :=
    poly_rolle (hx Fin.castSucc_lt_succ) (hgap j)
  obtain ⟨z,hz⟩ := Classical.axiomOfChoice hroot
  have hmono : StrictMono z := by
    intro i j hij
    exact ((hz i).2.1.trans_le (hx.monotone (Fin.succ_le_castSucc_iff.mpr hij))).trans
      (hz j).1
  refine ⟨z, ?_, hx.injective, hmono.injective, ?_, ?_, ?_, ?_⟩
  · simp
  · exact fun j => hgap j (z j) (hz j).1 (hz j).2.1
  · exact fun i => ⟨hx.monotone (Fin.zero_le i),hx.monotone (Fin.le_last i)⟩
  · exact fun j => ⟨(hx.monotone (Fin.zero_le _)).trans_lt (hz j).1,
      (hz j).2.1.trans_le (hx.monotone (Fin.le_last _))⟩
  · exact fun j => (hz j).2.2

#print axioms exists_frame
end Nodes1131
