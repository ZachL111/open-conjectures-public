import Eventown

/-! Complete coverage and orientation of unordered pairs. -/
namespace Eventown

variable {n m : ℕ}

theorem canonical (hn : 3 ≤ n) (hm : bSize n ≤ m) (hM : m ≤ 2^(n-1)) :
    IsMinimum n m (formula n ((m-bSize n) / width n) ((m-bSize n) % width n)) := by
  have hw : 0 < width n := by
    by_cases h : n = 3
    · subst n; decide
    have hh := Nat.pow_le_pow_right (show 0 < 2 by decide) (show 2 ≤ n/2 by omega)
    unfold width bSize
    split <;> omega
  apply exact_minimum hn hM _ (Nat.mod_lt _ hw)
  rw [mul_comm _ (width n)]
  have := Nat.div_add_mod (m-bSize n) (width n)
  omega

noncomputable def idx (x : SubsetN n) := Fintype.equivFin (SubsetN n) x
noncomputable def unorderedOdd (S : Family n) : ℕ :=
  ((S ×ˢ S).filter (fun p => Odd (p.1 ∩ p.2).card ∧ idx p.1 < idx p.2)).card

theorem ordered_eq_twice (S : Family n) (he : AllEven S) :
    orderedOdd S = 2 * unorderedOdd S := by
  let f := fun x y : SubsetN n => if Odd (x ∩ y).card ∧ idx x < idx y then 1 else (0:ℕ)
  have ha : ∑ x ∈ S, ∑ y ∈ S, f x y = unorderedOdd S := by
    rw [unorderedOdd,Finset.card_filter,Finset.sum_product]
  have hb : ∑ x ∈ S, ∑ y ∈ S, f y x = unorderedOdd S := by rw [Finset.sum_comm,ha]
  rw [two_mul,← ha]
  conv_rhs => rhs; rw [ha,← hb]
  rw [orderedOdd,Finset.card_filter,Finset.sum_product,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro x hx
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro y _
  unfold f
  rw [Finset.inter_comm y x]
  rcases lt_trichotomy (idx x) (idx y) with h|h|h
  · simp [h,not_lt_of_ge h.le]
  · have hxy : x = y := (Fintype.equivFin (SubsetN n)).injective h
    subst y
    simp [← Nat.not_even_iff_odd,he x hx]
  · simp [h,not_lt_of_ge h.le]

theorem oneill_unordered (hn : 1 ≤ n) (S : Family n) (he : AllEven S) (s : ℕ)
    (hs : 2^(n/2) + s ≤ S.card) :
    2^(n/2) * s ≤ 2 * unorderedOdd S := by
  rw [← ordered_eq_twice S he]
  exact oneill hn S he s hs

theorem minimum_unordered (hn : 3 ≤ n) (hm : bSize n ≤ m) (hM : m ≤ 2^(n-1)) :
    let l := (m - bSize n) / width n
    let a := (m - bSize n) % width n
    (∃ S : Family n, AllEven S ∧ S.card = m ∧ 4*(unorderedOdd S : ℤ) = formula n l a) ∧
    (∀ S : Family n, AllEven S → S.card = m → formula n l a ≤ 4*(unorderedOdd S : ℤ)) := by
  obtain ⟨⟨S,he,hc,hs⟩,h⟩ := canonical hn hm hM
  refine ⟨⟨S,he,hc,?_⟩,?_⟩
  · rw [ordered_eq_twice _ he,Nat.cast_mul,Nat.cast_ofNat] at hs
    rw [← hs]
    ring
  · intro T het hct
    have ht := h T het hct
    rw [ordered_eq_twice _ het,Nat.cast_mul,Nat.cast_ofNat] at ht
    exact ht.trans_eq (by ring)

#print axioms oneill_unordered
#print axioms minimum_unordered

end Eventown
