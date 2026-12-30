import Objective
import Mathlib.Analysis.Convex.Basic

/-! Fixed-endpoint configurations and their free coordinates. -/

namespace Nodes1131
variable {n : ℕ}

@[simp] theorem extend_left (u : Fin n → ℝ) : extend u 0 = -1 := by
  simp [extend]

@[simp] theorem extend_right (u : Fin n → ℝ) : extend u (Fin.last (n+1)) = 1 := by
  rw [← Fin.succ_last]
  simp only [extend, Fin.cons_succ, Fin.snoc_last]

@[simp] theorem extend_mid (u : Fin n → ℝ) (i : Fin n) :
    extend u i.castSucc.succ = u i := by
  simp only [extend, Fin.cons_succ, Fin.snoc_castSucc]

theorem exists_extend {x : Fin (n+2) → ℝ} (h : StrictMono x)
    (hl : x 0 = -1) (hr : x (Fin.last (n+1)) = 1) :
    ∃ u ∈ chamber n, extend u = x := by
  let u := fun i : Fin n => x i.castSucc.succ
  have he : extend u = x := by
    funext i
    refine Fin.cases (by simp [hl]) (fun j => ?_) i
    refine Fin.lastCases (by rw [Fin.succ_last, extend_right, hr]) (fun k => ?_) j
    exact extend_mid u k
  exact ⟨u, show StrictMono (extend u) from he.symm ▸ h, he⟩

theorem extend_injective (n : ℕ) : Function.Injective (@extend n) := by
  intro x y h
  funext i
  simpa only [extend_mid] using congrFun h i.castSucc.succ

theorem continuous_extend (n : ℕ) : Continuous (@extend n) := by
  apply continuous_pi
  intro i
  refine Fin.cases (by simp only [extend_left]; exact continuous_const) (fun j => ?_) i
  refine Fin.lastCases (by simp only [Fin.succ_last,extend_right]; exact continuous_const)
    (fun k => ?_) j
  simpa only [extend_mid] using (continuous_apply (A:=fun _ : Fin n => ℝ) k)

theorem extend_affine {a b : ℝ} (h : a+b=1) (u v : Fin n → ℝ) :
    extend (a • u + b • v) = a • extend u + b • extend v := by
  funext i
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  refine Fin.cases (by simp only [extend_left]; linarith) (fun j => ?_) i
  refine Fin.lastCases (by simp only [Fin.succ_last,extend_right]; linarith)
    (fun k => ?_) j
  simp only [extend_mid,Pi.add_apply,Pi.smul_apply,smul_eq_mul]

theorem chamber_open (n : ℕ) : IsOpen (chamber n) := by
  have he : chamber n = ⋂ i : Fin (n+1), {u : Fin n → ℝ |
      extend u i.castSucc < extend u i.succ} := by
    ext u
    simp only [chamber, Set.mem_ofPred_eq, Set.mem_iInter, Fin.strictMono_iff_lt_succ]
  rw [he]
  exact isOpen_iInter_of_finite fun i => isOpen_lt
    ((continuous_apply _).comp (continuous_extend n))
    ((continuous_apply _).comp (continuous_extend n))

theorem chamber_convex (n : ℕ) : Convex ℝ (chamber n) := by
  intro u hu v hv a b ha hb hs
  change StrictMono (extend u) at hu
  change StrictMono (extend v) at hv
  change StrictMono (extend (a • u + b • v))
  rw [extend_affine hs]
  intro i j hij
  simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul]
  rcases ha.eq_or_lt with h|h
  · have hb' : 0 < b := by linarith
    exact add_lt_add_of_le_of_lt (mul_le_mul_of_nonneg_left (hu hij).le ha)
      (mul_lt_mul_of_pos_left (hv hij) hb')
  · exact add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_left (hu hij) h)
      (mul_le_mul_of_nonneg_left (hv hij).le hb)

theorem chamber_nonempty (n : ℕ) : (chamber n).Nonempty := by
  let x := fun i : Fin (n+2) => -1 + 2*(i.val:ℝ) / (n+1:ℝ)
  have hd : 0 < (n+1:ℝ) := by positivity
  have hx : StrictMono x := by
    intro i j hij
    have h : (i.val:ℝ) < (j.val:ℝ) := by exact_mod_cast Fin.val_strictMono hij
    unfold x
    gcongr
  have hl : x 0 = -1 := by simp [x]
  have hr : x (Fin.last (n+1)) = 1 := by
    simp only [x, Fin.val_last, Nat.cast_add,Nat.cast_one]
    field_simp
    ring
  obtain ⟨u,h,_⟩ := exists_extend hx hl hr
  exact ⟨u,h⟩

end Nodes1131
