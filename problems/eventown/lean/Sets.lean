import CubeForm
import Mathlib.Data.Fintype.Powerset

/-! Finite families of distinct even subsets and ordered odd pairs. -/
namespace Eventown
variable {n d : ℕ}

abbrev SubsetN (n : ℕ) := Finset (Fin n)
abbrev Family (n : ℕ) := Finset (SubsetN n)
def AllEven (S : Family n) : Prop := ∀ x ∈ S, Even x.card

def orderedOdd (S : Family n) : ℕ :=
  ((S ×ˢ S).filter (fun p => Odd (p.1 ∩ p.2).card)).card

def chi (x : SubsetN n) : Cube n := fun i => if i ∈ x then 1 else 0
def support (x : Cube n) : SubsetN n := Finset.univ.filter (fun i => x i = 1)

@[simp] lemma chi_support (x : Cube n) : chi (support x) = x := by
  ext i
  rcases bit_cases (x i) with h|h <;> simp [chi,support,h]
@[simp] lemma support_chi (x : SubsetN n) : support (chi x) = x := by
  ext
  simp [support,chi]

lemma par_chi (x : SubsetN n) : par (chi x) = x.card := by
  simp only [par,chi,Finset.sum_boole]
  simp

lemma even_iff (x : SubsetN n) : Even x.card ↔ par (chi x) = 0 := by
  rw [par_chi,ZMod.natCast_eq_zero_iff,even_iff_two_dvd]

lemma dot_chi (x y : SubsetN n) : dot (chi x) (chi y) = (x ∩ y).card := by
  rw [← par_chi]
  unfold dot par
  apply Finset.sum_congr rfl
  intro i _
  by_cases hx : i ∈ x <;> by_cases hy : i ∈ y <;> simp [chi,hx,hy]

def count (x y : SubsetN n) : ℤ := 1 - eps (dot (chi x) (chi y))

lemma count_odd (x y : SubsetN n) :
    count x y = if Odd (x ∩ y).card then 2 else 0 := by
  simp only [count,dot_chi,eps,ZMod.natCast_eq_zero_iff,← even_iff_two_dvd,
    ← Nat.not_even_iff_odd]
  by_cases h : Even (x ∩ y).card <;> norm_num [h]

lemma sum_count (S : Family n) : (∑ x ∈ S, ∑ y ∈ S, count x y) = 2 * (orderedOdd S : ℤ) := by
  rw [orderedOdd,Finset.card_filter,Finset.sum_product,Nat.cast_sum,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro x _
  rw [Nat.cast_sum,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro y _
  rw [count_odd]
  split <;> simp_all

lemma count_comm (x y : SubsetN n) : count x y = count y x := by
  rw [count,count,dot_comm]

structure Code (n d : ℕ) (U : Type) where
  pack : U → Cube (d+d) → Cube n
  label : Cube n → U
  proj : Cube n → Cube (d+d)
  valid : ∀ a x, par (pack a x) = 0
  labels : ∀ a x, label (pack a x) = a
  projs : ∀ a x, proj (pack a x) = x
  recover : ∀ x, par x = 0 → pack (label x) (proj x) = x
  inner : ∀ a b x y, dot (pack a x) (pack b y) = alt x y

def oddCode (d : ℕ) : Code (d+d+1) d Unit where
  pack _ x := extend x
  label _ := ()
  proj := rest
  valid _ := par_extend
  labels _ _ := rfl
  projs _ x := by simp [extend]
  recover := extend_rest
  inner _ _ := dot_extend

def evenCode (d : ℕ) : Code (d+d+2) d Bit where
  pack a x := inflate a (extend x)
  label := head
  proj z := rest (normalize z)
  valid a x := by rw [par_inflate,par_extend]
  labels a x := by rw [inflate,head_join]
  projs a x := by rw [normalize_inflate,extend,rest_join]
  recover z hz := by
    rw [extend_rest _ ((par_normalize z).trans hz),inflate_normalize]
  inner a b x y := by rw [dot_inflate a b _ _ (par_extend _) (par_extend _),dot_extend]

namespace Code
variable {U : Type} (C : Code n d U)

def point (a : U) (x : Cube (d+d)) : SubsetN n := support (C.pack a x)

lemma point_even (a : U) (x : Cube (d+d)) : Even (C.point a x).card := by
  rw [even_iff,point,chi_support,C.valid]

lemma point_inj {a b : U} {x y : Cube (d+d)} (hh : C.point a x = C.point b y) :
    a = b ∧ x = y := by
  have h := congrArg chi hh
  rw [point,point,chi_support,chi_support] at h
  exact ⟨by rw [← C.labels a x,h,C.labels],by rw [← C.projs a x,h,C.projs]⟩

lemma point_count (a b : U) (x y : Cube (d+d)) :
    count (C.point a x) (C.point b y) = 1 - eps (alt x y) := by
  rw [count,point,point,chi_support,chi_support,C.inner]

lemma recover_set (x : SubsetN n) (hx : Even x.card) :
    C.point (C.label (chi x)) (C.proj (chi x)) = x := by
  rw [point,C.recover _ ((even_iff x).mp hx),support_chi]

end Code
end Eventown
