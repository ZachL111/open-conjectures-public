import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! A deterministic pruning theorem for inverse trees. The initial budget,
weight growth on children and supply of seeds are hypotheses. -/

namespace InverseTree

open Finset
open scoped Classical
noncomputable section

variable (D : ℕ → ℕ) (K : ℕ → Finset ℕ) (w : ℕ → ℝ) (E : ℕ → Prop)

def cut : ℕ → ℕ → Prop
  | 0 => E
  | j + 1 => fun n => E n ∨ 2 * w n ≤ ∑ m ∈ (K n).filter (cut j), w m

def removed (n : ℕ) := ∃ j, cut K w E j n

theorem persists (hw : ∀ i, 0 ≤ w i) {i j : ℕ} (h : i ≤ j) (n : ℕ)
    (hn : cut K w E i n) : cut K w E j n := by
  have step (k : ℕ) (m : ℕ) (hm : cut K w E k m) : cut K w E (k+1) m := by
    induction k generalizing m with
    | zero => exact Or.inl hm
    | succ k ih =>
      rcases hm with hm | hm
      · exact Or.inl hm
      · apply Or.inr
        exact hm.trans (sum_le_sum_of_subset_of_nonneg
          (fun x hx => mem_filter.mpr ⟨(mem_filter.mp hx).1, ih x (mem_filter.mp hx).2⟩) fun x _ _ => hw x)
  induction h with
  | refl => exact hn
  | step _ ih => exact step _ _ ih

theorem budget (hD : ∀ n, ∀ m ∈ K n, D m = n)
    (B : ℝ) (hB : 0 ≤ B) (hE : ∀ I : Finset ℕ, (∀ n ∈ I, E n) → ∑ n ∈ I, w n ≤ B)
    (j : ℕ) (I : Finset ℕ) (hI : ∀ n ∈ I, cut K w E j n) :
    ∑ n ∈ I, w n ≤ 2 * B := by
  induction j generalizing I with
  | zero =>
    have h := hE I hI
    linarith
  | succ j ih =>
    let A := I.filter (fun n => ¬ E n)
    let T (n : ℕ) := (K n).filter (cut K w E j)
    have disj : Set.PairwiseDisjoint (A : Set ℕ) T := by
      intro x _ y _ h
      apply disjoint_left.mpr
      intro m hx hy
      exact h ((hD x m (mem_filter.mp hx).1).symm.trans (hD y m (mem_filter.mp hy).1))
    have hu : ∑ m ∈ A.biUnion T, w m ≤ 2 * B := by
      apply ih
      intro m hm
      obtain ⟨n, _, hn⟩ := mem_biUnion.mp hm
      exact (mem_filter.mp hn).2
    rw [sum_biUnion disj] at hu
    have ha : 2 * ∑ n ∈ A, w n ≤ 2 * B := by
      rw [mul_sum]
      refine le_trans (sum_le_sum ?_) hu
      intro n hn
      obtain ⟨hin, he⟩ := mem_filter.mp hn
      exact (hI n hin).resolve_left he
    have hb := hE (I.filter E) (fun _ h => (mem_filter.mp h).2)
    rw [← sum_filter_add_sum_filter_not I E w]
    change (∑ n ∈ I.filter E, w n) + (∑ n ∈ A, w n) ≤ _
    linarith

theorem common_stage (hw : ∀ i, 0 ≤ w i) (I : Finset ℕ)
    (hI : ∀ n ∈ I, removed K w E n) : ∃ j, ∀ n ∈ I, cut K w E j n := by
  induction I using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert a I _ ih =>
    obtain ⟨k, hk⟩ := hI a (mem_insert_self a I)
    obtain ⟨j, hj⟩ := ih (fun n hn => hI n (mem_insert_of_mem hn))
    refine ⟨max k j, ?_⟩
    intro n hn
    rcases mem_insert.mp hn with rfl | hn
    · exact persists K w E hw (le_max_left _ _) _ hk
    · exact persists K w E hw (le_max_right _ _) _ (hj n hn)

theorem retained (hw : ∀ i, 0 ≤ w i) (n : ℕ) (hn : ¬ removed K w E n) :
    ∑ m ∈ (K n).filter (removed K w E), w m < 2 * w n := by
  obtain ⟨j, hj⟩ := common_stage K w E hw ((K n).filter (removed K w E))
    (fun _ h => (mem_filter.mp h).2)
  by_contra! h
  refine hn ⟨j+1, Or.inr (h.trans ?_)⟩
  apply sum_le_sum_of_subset_of_nonneg _ (fun m _ _ => hw m)
  exact fun m hm => mem_filter.mpr ⟨(mem_filter.mp hm).1, hj m hm⟩

theorem chain (hD : ∀ n, ∀ m ∈ K n, D m = n) (hinc : ∀ n, ∀ m ∈ K n, n < m)
    (hw : ∀ i, 0 ≤ w i)
    (hg : ∀ n, ¬ E n → 2 * w n ≤ ∑ m ∈ K n, w m)
    (B : ℝ) (hB : 0 ≤ B) (hE : ∀ I : Finset ℕ, (∀ n ∈ I, E n) → ∑ n ∈ I, w n ≤ B)
    (P : Finset ℕ) (hP : ∀ p ∈ P, 1 < p ∧ D p = 1) (hbig : 2 * B < ∑ p ∈ P, w p) :
    ∃ a : ℕ → ℕ, a 0 = 1 ∧ StrictMono a ∧ (∀ i, D (a (i+1)) = a i) ∧
      a 1 ∈ P ∧ ∀ i, a (i+2) ∈ K (a (i+1)) := by
  have seed : ∃ p ∈ P, ¬ removed K w E p := by
    by_contra! hf
    obtain ⟨j, hj⟩ := common_stage K w E hw P hf
    exact hbig.not_ge (budget D K w E hD B hB hE j P hj)
  obtain ⟨p, hp, hs⟩ := seed
  let S := {n : ℕ // ¬ removed K w E n}
  have step : ∀ n : S, ∃ m : S, m.val ∈ K n.val := by
    intro n
    by_contra fail
    have heq : (K n.val).filter (removed K w E) = K n.val := by
      refine filter_true_of_mem ?_
      intro m hm
      by_contra h
      exact fail ⟨⟨m, h⟩, hm⟩
    have ht := retained K w E hw n.val n.property
    rw [heq] at ht
    exact ht.not_ge (hg _ (fun h => n.property ⟨0, h⟩))
  let f (n : S) := Classical.choose (step n)
  let b : ℕ → S := Nat.rec ⟨p, hs⟩ (fun _ s => f s)
  have edge (i : ℕ) : (b (i+1)).val ∈ K (b i).val := Classical.choose_spec (step (b i))
  let a : ℕ → ℕ := fun t => Nat.casesOn t 1 (fun k => (b k).val)
  refine ⟨a, rfl, strictMono_nat_of_lt_succ ?_, ?_, hp, edge⟩
  · rintro (_ | i)
    · exact (hP p hp).1
    · exact hinc _ _ (edge i)
  · rintro (_ | i)
    · exact (hP p hp).2
    · exact hD _ _ (edge i)

#print axioms budget
#print axioms retained
#print axioms chain

end
end InverseTree
