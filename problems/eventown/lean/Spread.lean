import Lower

/-!
Combinatorics of taking whole parts and a portion of one further part
of a symplectic spread. The finite-field construction is separate.
-/
namespace Eventown

structure Spread (n b q : ℕ) (I : Type) where
  center : Family n
  part : I → Family n
  center_size : center.card = b
  part_size : ∀ i, (part i).card = b*(q-1)
  center_even : AllEven center
  part_even : ∀ i, AllEven (part i)
  center_disjoint : ∀ i, Disjoint center (part i)
  parts_disjoint : ∀ i j, i ≠ j → Disjoint (part i) (part j)
  silent : ∀ x ∈ center, ∀ y, Even y.card → count x y = 0
  within : ∀ i, ∀ x ∈ part i, ∀ y ∈ part i, count x y = 0
  across : ∀ i j, i ≠ j → ∀ x ∈ part i, (∑ y ∈ part j, count x y) = b*(q:ℤ)

variable {n b q : ℕ} {I : Type}

namespace Spread
variable (P : Spread n b q I)

def whole (L : Finset I) : Family n := P.center ∪ L.biUnion P.part

lemma disj (L : Finset I) : (↑L : Set I).PairwiseDisjoint P.part :=
  fun i _ j _ hn => P.parts_disjoint i j hn

lemma disj_center (L : Finset I) : Disjoint P.center (L.biUnion P.part) :=
  (Finset.disjoint_biUnion_right ..).mpr (fun i _ => P.center_disjoint i)

lemma whole_card (L : Finset I) :
    (P.whole L).card = b + L.card * (b*(q-1)) := by
  rw [whole,Finset.card_union_of_disjoint (P.disj_center L),P.center_size,
    Finset.card_biUnion (P.disj L)]
  simp [P.part_size]

lemma whole_even (L : Finset I) : AllEven (P.whole L) := by
  intro x hx
  rcases Finset.mem_union.mp hx with h|h
  · exact P.center_even x h
  obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
  exact P.part_even i x hi

lemma whole_disjoint (L : Finset I) {j : I} (hj : j ∉ L) :
    Disjoint (P.whole L) (P.part j) := by
  rw [whole,Finset.disjoint_union_left,Finset.disjoint_biUnion_left]
  exact ⟨P.center_disjoint j,fun i hi => P.parts_disjoint i j (fun e => hj (e ▸ hi))⟩

lemma row [DecidableEq I] (L : Finset I) (i : I) (x : SubsetN n) (hx : x ∈ P.part i) :
    (∑ y ∈ P.whole L, count x y) =
      L.card * b * (q:ℤ) - if i ∈ L then b*(q:ℤ) else 0 := by
  rw [whole,Finset.sum_union (P.disj_center L),Finset.sum_biUnion (P.disj L)]
  have h0 : ∑ y ∈ P.center, count x y = 0 := Finset.sum_eq_zero (fun y hy => by
    rw [count_comm,P.silent y hy x (P.part_even i x hx)])
  have hi : ∀ j, (∑ y ∈ P.part j, count x y) =
      b*(q:ℤ) - if i = j then b*(q:ℤ) else 0 := by
    intro j
    by_cases h : i = j
    · subst j
      rw [if_pos rfl,sub_self]
      exact Finset.sum_eq_zero (P.within i x hx)
    · rw [P.across i j h x hx,if_neg h,sub_zero]
  simp only [h0,zero_add,hi,Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul,
    Finset.sum_ite_eq,mul_assoc]

lemma whole_count (L : Finset I) :
    (∑ x ∈ P.whole L, ∑ y ∈ P.whole L, count x y) =
      L.card * (b*(q-1):ℕ) * (L.card * b * (q:ℤ) - b*(q:ℤ)) := by
  classical
  have hv (x) (hx : x ∈ P.center) : ∑ y ∈ P.whole L, count x y = 0 :=
    Finset.sum_eq_zero (fun y hy => P.silent x hx y (P.whole_even L y hy))
  have hi (i : I) (h : i ∈ L) :
      (∑ x ∈ P.part i, ∑ y ∈ P.whole L, count x y) =
      ((b*(q-1):ℕ):ℤ) * (L.card * b * (q:ℤ) - b*(q:ℤ)) := by
    rw [← P.part_size i,← nsmul_eq_mul,← Finset.sum_const]
    apply Finset.sum_congr rfl
    intro x hx
    rw [P.row L i x hx, if_pos h]
  calc
    _ = (∑ x ∈ P.center, ∑ y ∈ P.whole L, count x y) +
        ∑ x ∈ L.biUnion P.part, ∑ y ∈ P.whole L, count x y :=
      Finset.sum_union (P.disj_center L)
    _ = _ := by
      rw [Finset.sum_eq_zero hv,zero_add,Finset.sum_biUnion (P.disj L),
        Finset.sum_congr rfl hi,Finset.sum_const,nsmul_eq_mul]
      push_cast
      ring

lemma partial_count (L : Finset I) (j : I) (hj : j ∉ L)
    (T : Family n) (ht : T ⊆ P.part j) :
    2 * (orderedOdd (P.whole L ∪ T) : ℤ) =
      L.card * (b*(q-1):ℕ) * (L.card * b * (q:ℤ) - b*(q:ℤ)) +
        2*T.card*(L.card*b*(q:ℤ)) := by
  classical
  have hd := (P.whole_disjoint L hj).mono_right ht
  have h₁ : ∑ x ∈ T, ∑ y ∈ P.whole L, count x y = T.card*(L.card*b*(q:ℤ)) := by
    rw [← nsmul_eq_mul,← Finset.sum_const]
    apply Finset.sum_congr rfl
    intro x hx
    rw [P.row L j x (ht hx),if_neg hj,sub_zero]
  have h₂ : ∑ x ∈ P.whole L, ∑ y ∈ T, count x y = T.card*(L.card*b*(q:ℤ)) := by
    rw [Finset.sum_comm,← h₁]
    exact Finset.sum_congr rfl (fun _ _ => Finset.sum_congr rfl (fun _ _ => count_comm ..))
  have h₀ : ∑ x ∈ T, ∑ y ∈ T, count x y = 0 := Finset.sum_eq_zero (fun x hx =>
    Finset.sum_eq_zero (fun y hy => P.within j x (ht hx) y (ht hy)))
  rw [← sum_count]
  simp only [Finset.sum_union hd,Finset.sum_add_distrib,h₀,h₁,h₂,P.whole_count]
  ring

include P in
theorem attain [Fintype I] (hc : Fintype.card I = q+1) (hq : 1 ≤ q)
    (l a : ℕ) (hl : l ≤ q) (ha : a ≤ b*(q-1)) :
    ∃ S : Family n, AllEven S ∧ S.card = b + l*(b*(q-1)) + a ∧
      2 * (orderedOdd S : ℤ) = Model.line q b l S.card := by
  have hu : l < (Finset.univ : Finset I).card := by rw [Finset.card_univ,hc]; omega
  obtain ⟨L,_,hL⟩ := Finset.exists_subset_card_eq hu.le
  obtain ⟨j,_,hj⟩ := Finset.exists_mem_notMem_of_card_lt_card (hL.trans_lt hu)
  obtain ⟨T,ht,ha'⟩ := Finset.exists_subset_card_eq (ha.trans_eq (P.part_size j).symm)
  have hh : (P.whole L ∪ T).card = b + l*(b*(q-1)) + a := by
    rw [Finset.card_union_of_disjoint ((P.whole_disjoint L hj).mono_right ht),
      P.whole_card,hL,ha']
  refine ⟨P.whole L ∪ T,?_,hh,?_⟩
  · intro x hx
    rcases Finset.mem_union.mp hx with h|h
    · exact P.whole_even L x h
    · exact P.part_even j x (ht h)
  · rw [P.partial_count L j hj T ht,hh,ha',hL,Model.line]
    simp only [Nat.cast_add,Nat.cast_mul,Nat.cast_sub hq,Nat.cast_one]
    ring

end Spread
end Eventown
