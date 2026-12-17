import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-!
A weighted splitting lemma for symmetrized matroid bodies.
q is the dual rank, D a dual basis and X a minimal dense set.
A sign assignment is represented by its set of positive coordinates.
The proof uses precisely the rank inequalities displayed below.
-/

namespace MatroidWeights
open Finset
variable {α : Type} [DecidableEq α]

/-- The part of a dual basis in a tight set stays independent
after contracting the complement, even on restriction to X. -/
theorem contracted_bound {V D A X : Finset α} {q : Finset α → ℕ}
    (submod : ∀ S T, q (S ∪ T) + q (S ∩ T) ≤ q S + q T)
    (indep : ∀ S, (D ∩ S).card ≤ q S)
    (hx : X ⊆ V) (hd : D ⊆ V) (basis : D.card = q V)
    (tight : q (V \ A) + (D ∩ A).card = q V) :
    (D ∩ (X ∩ A)).card + q (X \ A) ≤ q X := by
  have hs := submod X (V \ A)
  have hi : X ∩ (V \ A) = X \ A := by
    ext u
    simp only [mem_inter, mem_sdiff]
    exact ⟨fun h => ⟨h.1, h.2.2⟩, fun h => ⟨h.1, hx h.1, h.2⟩⟩
  rw [hi] at hs
  have hdis : Disjoint (D \ A) (D ∩ (X ∩ A)) := by
    rw [disjoint_left]
    intro u hu hv
    exact (mem_sdiff.mp hu).2 (mem_inter.mp (mem_inter.mp hv).2).2
  have hsub : (D \ A) ∪ (D ∩ (X ∩ A)) ⊆ D ∩ (X ∪ (V \ A)) := by
    intro u hu
    simp only [mem_union, mem_inter, mem_sdiff] at hu ⊢
    rcases hu with h | h
    · exact ⟨h.1, .inr ⟨hd h.1, h.2⟩⟩
    · exact ⟨h.1, .inl h.2.1⟩
  have hcount := (card_le_card hsub).trans (indep _)
  rw [card_union_of_disjoint hdis] at hcount
  have hsplit := card_sdiff_add_card_inter D A
  omega

/-- Weight 2 on each coordinate, with an adjustment on i. -/
def weight (i : α) (s W : Finset α) : ℤ :=
  2 * (W.card : ℤ) + if i ∈ W then (if s.card % 2 = 0 then 1 else -1) else 0

/-- Opposite sign choices yield identical weights on an even block. -/
theorem opposite {s X : Finset α} (hs : s ⊆ X) {b : ℕ} (hx : X.card = 2 * b)
    (i : α) (W : Finset α) : weight i (X \ s) W = weight i s W := by
  have hcard := card_le_card hs
  have heq : (X \ s).card % 2 = s.card % 2 := by
    rw [card_sdiff_of_subset hs]
    omega
  simp only [weight, heq]

/-- Extend the assigned signs so that the total positive/negative
weight comparison on X is strict for every active A meeting X. -/
theorem weighted_split {V D X : Finset α} {i : α} {q : Finset α → ℕ}
    (submod : ∀ S T, q (S ∪ T) + q (S ∩ T) ≤ q S + q T)
    (indep : ∀ S, (D ∩ S).card ≤ q S)
    (hx : X ⊆ V) (hd : D ⊆ V) (basis : D.card = q V)
    (dense : X.card = 2 * q X) (pos : 0 < q X)
    (minimal : ∀ T, T ⊂ X → T.Nonempty → T.card < 2 * q T)
    (hi : i ∈ X) (σ : Finset α) (hσ : σ ⊆ X \ D) :
    ∃ s : Finset α, s ⊆ X ∧ s \ D = σ ∧
      ∀ A : Finset α, q (V \ A) + (D ∩ A).card = q V →
        (X ∩ A).Nonempty →
        2 * weight i s (D ∩ (X ∩ A)) < weight i s (X ∩ A) := by
  have chooseSign : ∃ s : Finset α, s ⊆ X ∧ s \ D = σ ∧
      ((D ∩ X).Nonempty → s.card % 2 = if i ∈ D then 1 else 0) := by
    have hsub := hσ.trans sdiff_subset
    have hdis : Disjoint σ D :=
      disjoint_left.mpr fun _ h => (mem_sdiff.mp (hσ h)).2
    by_cases ha : (D ∩ X).Nonempty
    · obtain ⟨a,ha⟩ := ha
      obtain ⟨haD,haX⟩ := mem_inter.mp ha
      by_cases h : σ.card % 2 = if i ∈ D then 1 else 0
      · exact ⟨σ,hsub,sdiff_eq_self_of_disjoint hdis,fun _ => h⟩
      · refine ⟨insert a σ,insert_subset haX hsub,?_,?_⟩
        · ext u
          simp only [mem_sdiff, mem_insert]
          exact ⟨fun h => h.1.resolve_left (fun eq => h.2 (eq.symm ▸ haD)),
            fun h => ⟨.inr h, disjoint_left.mp hdis h⟩⟩
        · rw [card_insert_of_notMem (fun h => disjoint_left.mp hdis h haD)]
          intro _
          split at h <;> split <;> first | contradiction | omega
    · exact ⟨σ,hsub,sdiff_eq_self_of_disjoint hdis,fun h => (ha h).elim⟩
  obtain ⟨s,hsub,hfix,hpar⟩ := chooseSign
  refine ⟨s,hsub,hfix,?_⟩
  intro A tight meets
  by_cases has : X ⊆ A
  · rw [inter_eq_left.mpr has]
    have hind := indep X
    by_cases h : (D ∩ X).Nonempty
    · specialize hpar h
      by_cases hiD : i ∈ D
      · simp [weight, hi, hiD] at hpar ⊢
        omega
      · simp [weight, hi, hiD] at hpar ⊢
        omega
    · have hz : (D ∩ X).card = 0 := by
        by_contra hne
        exact h (card_pos.mp (by omega))
      unfold weight
      simp only [hz, Int.ofNat_zero]
      split_ifs <;> omega
  · have hub := contracted_bound submod indep hx hd basis tight
    have hstrict : X \ A ⊂ X := by
      refine ⟨sdiff_subset, ?_⟩
      obtain ⟨a,ha⟩ := meets
      obtain ⟨haX,haA⟩ := mem_inter.mp ha
      exact fun h => (mem_sdiff.mp (h haX)).2 haA
    have hne : (X \ A).Nonempty := by
      rw [← card_pos]
      by_contra h
      exact has (sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp (by omega)))
    have hthin := minimal _ hstrict hne
    have hsplit := card_sdiff_add_card_inter X A
    have hlt : 2 * (D ∩ (X ∩ A)).card < (X ∩ A).card := by omega
    by_cases hiW : i ∈ X ∩ A
    · by_cases hiD : i ∈ D
      · simp only [weight, mem_inter.mpr ⟨hiD,hiW⟩, hiW, if_true]
        split <;> omega
      · have hn : i ∉ D ∩ (X ∩ A) := fun h => hiD (mem_inter.mp h).1
        simp only [weight, hn, hiW, if_false, if_true]
        split <;> omega
    · have hn : i ∉ D ∩ (X ∩ A) := fun h => hiW (mem_inter.mp h).2
      simp only [weight, hn, hiW, if_false]
      omega

#print axioms opposite
#print axioms weighted_split

end MatroidWeights

namespace MatroidWeights
/-!
Cleared-denominator checks. A value z in the recurrence represents
a lower probability bound z / 10^6. The first two rows are unused.
-/

def scale : ℕ := 10^6

def lower : ℕ → ℕ → ℕ
  | 0, _ => 0
  | 1, _ => 0
  | 2, r => (2 * scale) / (r + 2)
  | k + 3, r =>
    let n := k + 3
    let b := 2*r / n
    let c := 2*r % n
    ((n-c)*lower (k+2) (r-b) + c*lower (k+2) (r-b-1)) / (n+r)

/-- The final recurrence step with a lower bound a on the
number of fundamental circuits having at least four elements. -/
def improved (k r a : ℕ) : ℕ :=
  let b := (2*r+a) / k
  let c := (2*r+a) % k
  ((k-c)*lower (k-1) (r-b) + c*lower (k-1) (r-b-1)) / (k+r)

/-- At p = z / scale, the normalized failure sum U is < num / den. -/
def test (k r z num den : ℕ) : Bool :=
  let b := scale - z
  decide (z ≤ scale ∧ den * (k+r).choose k * b^(2^r-1) *
    ((2^(k-1)-1)*b+scale) < num * scale^(2^r))

set_option maxHeartbeats 2000000 in
theorem regular_cases : ∀ k : Fin 9, ∀ r : Fin 10,
    4 ≤ k.val → k.val < r.val →
    (k.val, r.val) ≠ (4, 5) → (k.val, r.val) ≠ (5, 6) →
    test k.val r.val (lower k.val r.val)
      (if r.val = 6 then 190 else if r.val = 7 then 770 else if r.val = 8 then 130 else 5)
      1000 = true := by
  decide +kernel

theorem exceptional_cases :
    test 4 5 (improved 4 5 0) 198 100 = true ∧
    test 4 5 (improved 4 5 1) 111 100 = true ∧
    test 4 5 (improved 4 5 2) 62 100 = true ∧
    test 4 5 (improved 4 5 3) 25 100 = true ∧
    test 4 5 184000 5 3 = true ∧
    test 5 6 (improved 5 6 0) 174 100 = true ∧
    test 5 6 (improved 5 6 1) 96 100 = true ∧
    17341 * 3^10 ≤ 2^10 * scale ∧ test 9 10 17341 1 1 = true := by
  decide +kernel

#print axioms regular_cases
#print axioms exceptional_cases
end MatroidWeights
