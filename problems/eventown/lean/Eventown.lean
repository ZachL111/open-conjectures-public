import Construct

/-!
Exact supersaturation in Eventown. The count in IsMinimum is twice the
number of ordered pairs, hence four times the unordered count of the paper.
-/
namespace Eventown

variable {n m l a : ℕ}

def IsMinimum (n m : ℕ) (w : ℤ) : Prop :=
  (∃ S : Family n, AllEven S ∧ S.card = m ∧ 2 * (orderedOdd S : ℤ) = w) ∧
  (∀ S : Family n, AllEven S → S.card = m → w ≤ 2 * (orderedOdd S : ℤ))

def bSize (n : ℕ) : ℕ := if n % 2 = 0 then 2 else 1
def width (n : ℕ) : ℕ := 2^(n/2) - bSize n
def qSize (n : ℕ) : ℕ := 2^((n-1)/2)

lemma odd_sizes (d : ℕ) :
    bSize (d+d+1) = 1 ∧ width (d+d+1) = 1*(2^d-1) ∧ qSize (d+d+1) = 2^d := by
  unfold width bSize qSize
  rw [if_neg (by omega),show (d+d+1)/2 = d by omega,show (d+d+1-1)/2 = d by omega,one_mul]
  simp

lemma even_sizes (d : ℕ) :
    bSize (d+d+2) = 2 ∧ width (d+d+2) = 2*(2^d-1) ∧ qSize (d+d+2) = 2^d := by
  unfold width bSize qSize
  rw [if_pos (by omega),show (d+d+2)/2 = d+1 by omega,show (d+d+2-1)/2 = d by omega,pow_succ]
  omega

lemma spread_attains (hn : 3 ≤ n) (hl : l ≤ qSize n) (ha : a ≤ width n) :
    ∃ S : Family n, AllEven S ∧ S.card = bSize n + l*width n + a ∧
      2 * (orderedOdd S : ℤ) = atLine n l S.card := by
  obtain ⟨d,h|h⟩ := parity_split (show 1 ≤ n by omega)
  · subst n
    obtain ⟨hb,hw,hq⟩ := odd_sizes d
    rw [hw] at ha
    rw [hq] at hl
    simp only [hb,hw,odd_line]
    simpa only [Fintype.card_unit,Nat.cast_one] using
      (oddCode d).spread_family (by omega) l a hl (by simpa only [Fintype.card_unit] using ha)
  · subst n
    obtain ⟨hb,hw,hq⟩ := even_sizes d
    rw [hw] at ha
    rw [hq] at hl
    simp only [hb,hw,even_line]
    simpa only [ZMod.card,Nat.cast_ofNat] using
      (evenCode d).spread_family (by omega) l a hl (by simpa only [ZMod.card] using ha)

lemma b_int (n : ℕ) : (bSize n : ℤ) = rad n := by
  unfold bSize rad
  split <;> norm_num

lemma width_int (hn : 1 ≤ n) : (width n : ℤ) = R n - rad n := by
  have h : bSize n ≤ 2^(n/2) := by
    by_cases hh : n = 1
    · subst n; decide
    have hm := Nat.pow_le_pow_right (show 0 < 2 by decide) (show 1 ≤ n/2 by omega)
    unfold bSize
    split <;> omega
  rw [width,Nat.cast_sub h,b_int,R]
  push_cast
  rfl

def formula (n l a : ℕ) : ℤ :=
  l*((l:ℤ)-1)*R n*(R n-rad n) + 2*l*R n*a

lemma at_knot (hn : 1 ≤ n) (hm : m = bSize n + l * width n + a) :
    atLine n l m = formula n l a := by
  rw [atLine,hm,Nat.cast_add,Nat.cast_add,b_int,Nat.cast_mul,width_int hn,formula]
  ring

/-- Equality for all intervals including their right endpoints. -/
theorem exact_interval (hn : 3 ≤ n) (hl : l ≤ qSize n) (ha : a ≤ width n)
    (hm : m = bSize n + l * width n + a) : IsMinimum n m (formula n l a) := by
  obtain ⟨S,he,hs,hw⟩ := spread_attains hn hl ha
  have hm' : S.card = m := hs.trans hm.symm
  have hn' : 1 ≤ n := by omega
  rw [← at_knot hn' hm]
  refine ⟨⟨S,he,hm',by rw [hw,hm']⟩,?_⟩
  intro T ht hc
  rw [← hc]
  exact lower_bound hn' T ht l

lemma last_size (hn : 1 ≤ n) :
    bSize n + (qSize n + 1) * width n = 2^(n-1) := by
  obtain ⟨d,h|h⟩ := parity_split hn
  · subst n
    obtain ⟨hb,hw,hq⟩ := odd_sizes d
    rw [hb,hw,hq,Nat.add_sub_cancel,pow_add]
    have : 1 ≤ 2^d := Nat.one_le_pow d 2 (by decide)
    nlinarith [Nat.sub_add_cancel this]
  · subst n
    obtain ⟨hb,hw,hq⟩ := even_sizes d
    rw [hb,hw,hq,show d+d+2-1 = d+d+1 by omega,pow_succ,pow_add]
    have : 1 ≤ 2^d := Nat.one_le_pow d 2 (by decide)
    nlinarith [Nat.sub_add_cancel this]

/-- Theorem 1, with the same half-open interval convention as the paper. -/
theorem exact_minimum (hn : 3 ≤ n) (hmax : m ≤ 2^(n-1))
    (hm : m = bSize n + l * width n + a) (ha : a < width n) :
    IsMinimum n m (formula n l a) := by
  by_cases hl : l ≤ qSize n
  · exact exact_interval hn hl ha.le hm
  have hn' : 1 ≤ n := by omega
  rw [← last_size hn'] at hmax
  have hh : (qSize n + 1) * width n ≤ l * width n :=
    Nat.mul_le_mul_right _ (by omega)
  have hl' : l = qSize n + 1 := by
    by_contra h
    have ht : (qSize n+1)*width n < l * width n :=
      Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    omega
  have hz : a = 0 := by omega
  have hval : formula n l a = formula n (qSize n) (width n) := by
    rw [formula,hl',hz,formula,width_int hn']
    push_cast
    ring
  rw [hval]
  apply exact_interval hn le_rfl le_rfl
  rw [hm,hl',hz]
  ring

lemma zero_via_code {d : ℕ} {U : Type} [Fintype U] (C : Code n d U)
    (hm : m ≤ Fintype.card U) : IsMinimum n m 0 := by
  obtain ⟨S,hs,he⟩ := Finset.exists_subset_card_eq (hm.trans_eq C.zeros_card.symm)
  refine ⟨⟨S,?_,he,?_⟩,fun T _ _ => by positivity⟩
  · intro x hx
    obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp (hs hx)
    exact C.point_even _ _
  · rw [← sum_count]
    refine Finset.sum_eq_zero (fun x hx => Finset.sum_eq_zero (fun y hy => ?_))
    obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp (hs hx)
    obtain ⟨b,_,rfl⟩ := Finset.mem_image.mp (hs hy)
    rw [C.point_count]
    simp [alt,dot,par]

theorem zero_families (hn : 1 ≤ n) (hm : m ≤ bSize n) : IsMinimum n m 0 := by
  obtain ⟨d,h|h⟩ := parity_split hn
  · subst n
    apply zero_via_code (oddCode d)
    rwa [Fintype.card_unit,← (odd_sizes d).1]
  · subst n
    apply zero_via_code (evenCode d)
    rwa [ZMod.card,← (even_sizes d).1]

theorem small_ground (hn : 1 ≤ n) (hh : n ≤ 2) (hm : m ≤ 2^(n-1)) :
    IsMinimum n m 0 := by
  apply zero_families hn
  have h : n = 1 ∨ n = 2 := by omega
  rcases h with rfl|rfl <;> norm_num [bSize] at * <;> omega

#print axioms exact_minimum
#print axioms zero_families
#print axioms small_ground

end Eventown
