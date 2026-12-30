import Plane
import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.LinearAlgebra.Dimension.Free

/-!
Finite-field lines and the alternating pairing.
A pair (x,y) is represented by the coefficients of x and the values
of v ↦ L(v*y) on a basis.
-/
namespace Eventown
variable {d : ℕ} {K : Type} [Field K] [Algebra Bit K]

structure Frame (K : Type) [Field K] [Algebra Bit K] (d : ℕ) where
  B : Module.Basis (Fin d) Bit K
  L : K →ₗ[Bit] Bit
  nonzero : ∃ z : K, L z = 1

namespace Frame
noncomputable section

variable (F : Frame K d)

def dualCoords (y : K) : Cube d := fun i => F.L (F.B i * y)
def pt (x y : K) := plane (F.B.equivFun x) (F.dualCoords y)
lemma dual_coords_eval (x y : K) :
    dot (F.B.equivFun x) (F.dualCoords y) = F.L (x*y) := by
  calc
    _ = F.L ((∑ i, F.B.equivFun x i • F.B i) * y) := by
      simp only [Finset.sum_mul,smul_mul_assoc,dot,dualCoords,map_sum,map_smul,smul_eq_mul]
    _ = _ := by rw [F.B.sum_equivFun]

lemma dual_injective : Function.Injective F.dualCoords := by
  intro y z h
  by_contra hn
  obtain ⟨a,ha⟩ := F.nonzero
  let t := a / (y-z)
  have h1 : F.L (t*y) = F.L (t*z) := by
    rw [← dual_coords_eval,← dual_coords_eval,h]
  have h2 : F.L (t*(y-z)) = 0 := by rw [mul_sub,map_sub,h1,sub_self]
  rw [show t*(y-z)=a from div_mul_cancel₀ _ (sub_ne_zero.mpr hn),ha] at h2
  exact one_ne_zero h2

lemma pt_injective {x y u v : K} (h : F.pt x y = F.pt u v) : x = u ∧ y = v := by
  obtain ⟨hx,hy⟩ := plane_inj h
  exact ⟨F.B.equivFun.injective hx,F.dual_injective hy⟩

lemma pt_alt (x y u v : K) : alt (F.pt x y) (F.pt u v) = F.L (x*v - u*y) := by
  have h (c : Bit) : -c = c := neg_eq_of_add_eq_zero_left (bit_add_self c)
  rw [pt,pt,plane_alt,dual_coords_eval,dual_coords_eval,map_sub,sub_eq_add_neg,h]

lemma pt_zero : F.pt 0 0 = 0 := by
  have hz : F.dualCoords 0 = 0 := by ext; simp [dualCoords]
  rw [pt,hz,map_zero,plane_zero]

def along (i : Option K) (t : K) : Cube (d+d) :=
  match i with
  | none => F.pt 0 t
  | some c => F.pt t (c*t)

lemma along_inj {i j : Option K} {s t : K} (hs : s ≠ 0) (ht : t ≠ 0)
    (he : F.along i s = F.along j t) : i = j ∧ s = t := by
  cases i with
  | none =>
    cases j with
    | none => exact ⟨rfl,(F.pt_injective he).2⟩
    | some c => exact (ht (F.pt_injective he).1.symm).elim
  | some c =>
    cases j with
    | none => exact (hs (F.pt_injective he).1).elim
    | some e =>
      obtain ⟨h₁,h₂⟩ := F.pt_injective he
      subst t
      exact ⟨congrArg some (mul_right_cancel₀ hs h₂),rfl⟩

lemma along_nonzero (i : Option K) (s : K) (hs : s ≠ 0) : F.along i s ≠ 0 := by
  intro he
  rw [← F.pt_zero] at he
  cases i with
  | none => exact hs (F.pt_injective he).2
  | some c => exact hs (F.pt_injective he).1

lemma along_zero (i : Option K) (s t : K) : alt (F.along i s) (F.along i t) = 0 := by
  cases i <;> simp only [along,pt_alt] <;> convert map_zero F.L using 2 <;> ring

lemma along_other (i j : Option K) (hij : i ≠ j) (s : K) (hs : s ≠ 0) :
    ∃ c : K, c ≠ 0 ∧ ∀ t, alt (F.along i s) (F.along j t) = F.L (c*t) := by
  cases i with
  | none =>
    cases j with
    | none => exact (hij rfl).elim
    | some c =>
      refine ⟨-s,neg_ne_zero.mpr hs,fun t => ?_⟩
      rw [along,along,pt_alt]
      congr 1
      ring
  | some u =>
    cases j with
    | none =>
      refine ⟨s,hs,fun t => ?_⟩
      rw [along,along,pt_alt]
      congr 1
      ring
    | some v =>
      have hn : v ≠ u := fun h => hij (congrArg some h.symm)
      refine ⟨s*(v-u),mul_ne_zero hs (sub_ne_zero.mpr hn),fun t => ?_⟩
      rw [along,along,pt_alt]
      congr 1
      ring

variable [Fintype K]
lemma cancel_sum : (∑ x, eps (F.L x)) = 0 := by
  obtain ⟨z,hz⟩ := F.nonzero
  have he := Equiv.sum_comp (Equiv.addRight z) (fun x => eps (F.L x))
  simp only [Equiv.coe_addRight,map_add,hz,eps_add,eps_one,mul_neg_one,
    Finset.sum_neg_distrib] at he
  linarith

lemma along_sum [DecidableEq K] (i j : Option K) (hij : i ≠ j) (s : K) (hs : s ≠ 0) :
    (∑ t ∈ Finset.univ.erase (0:K), (1 - eps (alt (F.along i s) (F.along j t)))) =
      (Fintype.card K : ℤ) := by
  obtain ⟨c,hc,he⟩ := F.along_other i j hij s hs
  have hz := Equiv.sum_comp (Equiv.mulLeft₀ c hc) (fun x => eps (F.L x))
  rw [F.cancel_sum] at hz
  change (∑ t, eps (F.L (c*t))) = 0 at hz
  simp only [he]
  have h := Finset.sum_erase_add Finset.univ
    (fun t => 1 - eps (F.L (c*t))) (Finset.mem_univ 0)
  conv_rhs at h => rw [Finset.sum_sub_distrib,hz]
  simpa using h

end
end Frame

noncomputable def frameOf (d : ℕ) (hd : d ≠ 0) : Frame (GaloisField 2 d) d :=
  let B := Module.finBasisOfFinrankEq Bit (GaloisField 2 d) (GaloisField.finrank 2 hd)
  let i : Fin d := ⟨0,Nat.pos_of_ne_zero hd⟩
  ⟨B,B.coord i,⟨B i,by simp⟩⟩

end Eventown
