import FieldLines
import Spread

/-! The explicit finite-field spread in the original family of subsets. -/

namespace Eventown
namespace Code
variable {n d : ℕ} {U K : Type} [Fintype U] [Field K] [Algebra Bit K] [Fintype K]
  [DecidableEq K] (C : Code n d U) (F : Frame K d)

def zeros : Family n := Finset.univ.image (fun a => C.point a 0)
def param (U K : Type) [Fintype U] [Fintype K] [Zero K] [DecidableEq K] :=
  (Finset.univ : Finset U) ×ˢ Finset.univ.erase (0:K)
noncomputable def fromLine (i : Option K) (p : U × K) := C.point p.1 (F.along i p.2)
noncomputable def lineSets (i : Option K) : Family n := (param U K).image (C.fromLine F i)

omit [Algebra Bit K] in
lemma param_ne {p : U × K} (hp : p ∈ param U K) : p.2 ≠ 0 :=
  (Finset.mem_erase.mp (Finset.mem_product.mp hp).2).1

lemma fromLine_inj (i : Option K) :
    Set.InjOn (C.fromLine F i) ↑(param U K) := by
  intro p hp r hr h
  obtain ⟨h₁,h₂⟩ := C.point_inj h
  exact Prod.ext h₁ (F.along_inj (param_ne hp) (param_ne hr) h₂).2

lemma zeros_card : C.zeros.card = Fintype.card U := by
  rw [zeros,Finset.card_image_of_injective,Finset.card_univ]
  exact fun _ _ h => (C.point_inj h).1
lemma line_card (i : Option K) :
    (C.lineSets F i).card = Fintype.card U * (Fintype.card K - 1) := by
  rw [lineSets,Finset.card_image_of_injOn (C.fromLine_inj F i)]
  simp [param,Finset.card_erase_of_mem]

lemma line_row (i j : Option K) (hij : i ≠ j) (x : SubsetN n) (hx : x ∈ C.lineSets F i) :
    (∑ y ∈ C.lineSets F j, count x y) = Fintype.card U * (Fintype.card K : ℤ) := by
  obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hx
  rw [lineSets,Finset.sum_image (C.fromLine_inj F j),param,Finset.sum_product]
  have hne := param_ne hp
  simp only [fromLine,C.point_count,F.along_sum i j hij p.2 hne,Finset.sum_const,
    Finset.card_univ,nsmul_eq_mul]

noncomputable def fieldSpread :
    Spread n (Fintype.card U) (Fintype.card K) (Option K) where
  center := C.zeros
  part := C.lineSets F
  center_size := C.zeros_card
  part_size := C.line_card F
  center_even := by
    intro x hx
    obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp hx
    exact C.point_even a _
  part_even := by
    intro i x hx
    obtain ⟨p,_,rfl⟩ := Finset.mem_image.mp hx
    exact C.point_even p.1 _
  center_disjoint := by
    intro i
    apply Finset.disjoint_left.mpr
    intro x hx hy
    obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨p,hp,he⟩ := Finset.mem_image.mp hy
    exact F.along_nonzero i p.2 (param_ne hp) (C.point_inj he).2
  parts_disjoint := by
    intro i j hn
    apply Finset.disjoint_left.mpr
    intro x hx hy
    obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨r,hr,h⟩ := Finset.mem_image.mp hy
    exact hn (F.along_inj (param_ne hp) (param_ne hr) (C.point_inj h.symm).2).1
  silent := by
    intro x hx y hy
    obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp hx
    rw [← C.recover_set y hy,point_count]
    simp [alt,dot,par]
  within := by
    intro i x hx y hy
    obtain ⟨p,_,rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨r,_,rfl⟩ := Finset.mem_image.mp hy
    rw [fromLine,fromLine,point_count,F.along_zero,eps_zero,sub_self]
  across := C.line_row F

include C in
theorem spread_family (hd : 0 < d) (l a : ℕ) (hl : l ≤ 2^d)
    (ha : a ≤ Fintype.card U * (2^d-1)) :
    ∃ S : Family n, AllEven S ∧ S.card = Fintype.card U + l*(Fintype.card U*(2^d-1)) + a ∧
      2 * (orderedOdd S : ℤ) = Model.line (2^d) (Fintype.card U) l S.card := by
  classical
  let _ := Fintype.ofFinite (GaloisField 2 d)
  have hg : Fintype.card (GaloisField 2 d) = 2^d :=
    Fintype.card_eq_nat_card.trans (GaloisField.card 2 d hd.ne')
  have hp := (C.fieldSpread (frameOf d hd.ne')).attain
    Fintype.card_option (by rw [hg]; exact Nat.one_le_pow _ _ (by decide))
    l a (by rwa [hg]) (by rwa [hg])
  simpa only [hg,Nat.cast_pow,Nat.cast_ofNat] using hp

end Code
end Eventown
