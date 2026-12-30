import Sets

/-! From a family of even subsets to weights on the symplectic quotient. -/

namespace Eventown
variable {n d : ℕ} {U : Type}

namespace Code
variable (C : Code n d U)
def imageOf (x : SubsetN n) := C.proj (chi x)
def fieldWeight (S : Family n) : Vec (d+d) :=
  fun i => ∑ x ∈ S, if C.imageOf x = i then 1 else 0

lemma weight_range [Fintype U] (S : Family n) (he : AllEven S) (i : Cube (d+d)) :
    0 ≤ C.fieldWeight S i ∧ C.fieldWeight S i ≤ Fintype.card U := by
  rw [fieldWeight,Finset.sum_boole]
  let T := S.filter (fun x => C.imageOf x = i)
  have h : T.card ≤ Finset.univ.card (α := U) := by
    refine Finset.card_le_card_of_injOn (fun x => C.label (chi x))
      (fun x _ => Finset.mem_univ _) ?_
    intro x hx y hy h
    obtain ⟨hx',hxi⟩ := Finset.mem_filter.mp hx
    obtain ⟨hy',hyi⟩ := Finset.mem_filter.mp hy
    have hv : C.proj (chi x) = C.proj (chi y) := hxi.trans hyi.symm
    exact (C.recover_set x (he x hx')).symm.trans
      ((congrArg₂ C.point h hv).trans (C.recover_set y (he y hy')))
  rw [Finset.card_univ] at h
  exact ⟨by positivity,Int.ofNat_le.mpr h⟩

lemma change_sum (S : Family n) (g : Cube (d+d) → ℤ) :
    (∑ i, C.fieldWeight S i * g i) = ∑ x ∈ S, g (C.imageOf x) := by
  unfold fieldWeight
  simp only [Finset.sum_mul]
  rw [Finset.sum_comm]
  simp

lemma weight_mass (S : Family n) : mass (C.fieldWeight S) = S.card := by
  simpa [mass] using C.change_sum S (fun _ => 1)

lemma weight_pairs (S : Family n) (he : AllEven S) :
    (symplectic d).pairs4 (C.fieldWeight S) = 2 * (orderedOdd S : ℤ) := by
  have hi : ∀ i, (symplectic d).H (C.fieldWeight S) i =
      ∑ y ∈ S, eps (alt i (C.imageOf y)) := by
    intro i
    rw [Model.H,W,← C.change_sum S (fun j => eps (alt i j))]
    apply Finset.sum_congr rfl
    intro j _
    change eps (dot (dual i) j) * _ = _
    rw [dot_dual,mul_comm]
  have h0 : (S.card : ℤ)^2 = ∑ _x ∈ S, ∑ _y ∈ S, (1 : ℤ) := by
    simp [pow_two]
  rw [Model.pairs4,C.weight_mass,ip,C.change_sum,← sum_count,h0]
  simp only [hi,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro x hx
  apply Finset.sum_congr rfl
  intro y hy
  have ht := C.point_count (C.label (chi x)) (C.label (chi y)) (C.imageOf x) (C.imageOf y)
  unfold imageOf at ht
  rw [C.recover_set _ (he _ hx),C.recover_set _ (he _ hy)] at ht
  exact ht.symm

include C in
theorem lower [Fintype U] (hb : Fintype.card U = 1 ∨ Fintype.card U = 2)
    (S : Family n) (he : AllEven S) (l : ℕ) :
    Model.line (2^d) (Fintype.card U) l S.card ≤ 2 * (orderedOdd S : ℤ) := by
  rw [← C.weight_pairs S he,← C.weight_mass S]
  exact (symplectic d).weight_bound (symplectic_zero d) (by positivity)
    (pow_add (2:ℤ) d d).symm (by positivity) (by omega) _ (C.weight_range S he)

end Code

def R (n : ℕ) : ℤ := 2^(n / 2)
def rad (n : ℕ) : ℤ := if n % 2 = 0 then 2 else 1
def atLine (n l m : ℕ) : ℤ :=
  l * R n * (2*((m : ℤ)-rad n) - ((l : ℤ)+1)*(R n - rad n))

lemma odd_line (d l m : ℕ) : atLine (d+d+1) l m = Model.line (2^d) 1 l m := by
  rw [atLine,R,rad,show (d+d+1)/2 = d by omega,if_neg (by omega),Model.line]
  ring

lemma even_line (d l m : ℕ) : atLine (d+d+2) l m = Model.line (2^d) 2 l m := by
  rw [atLine,R,rad,show (d+d+2)/2 = d+1 by omega,if_pos (by omega),Model.line,pow_succ]
  ring

lemma parity_split (hn : 1 ≤ n) : ∃ d : ℕ, n = d+d+1 ∨ n = d+d+2 := by
  exact ⟨(n-1)/2,by omega⟩

theorem lower_bound (hn : 1 ≤ n) (S : Family n) (he : AllEven S) (l : ℕ) :
    atLine n l S.card ≤ 2 * (orderedOdd S : ℤ) := by
  obtain ⟨d,h|h⟩ := parity_split hn
  · subst n
    rw [odd_line]
    simpa using (oddCode d).lower (by simp) S he l
  · subst n
    rw [even_line]
    simpa only [ZMod.card,Nat.cast_ofNat] using (evenCode d).lower
      (Or.inr (ZMod.card 2)) S he l

theorem oneill (hn : 1 ≤ n) (S : Family n) (he : AllEven S) (s : ℕ)
    (hs : 2^(n/2) + s ≤ S.card) :
    2^(n/2) * s ≤ orderedOdd S := by
  have hb := lower_bound hn S he 1
  unfold atLine R at hb
  push_cast at hb
  have h : (2:ℤ)^(n/2) + s ≤ S.card := by exact_mod_cast hs
  have hm := mul_le_mul_of_nonneg_left h (show (0:ℤ) ≤ 2^(n/2) by positivity)
  have ht : (2:ℤ)^(n/2) * s ≤ orderedOdd S := by linarith
  exact_mod_cast ht

#print axioms oneill
#print axioms lower_bound

end Eventown
