import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Union
import Mathlib.Data.Fintype.Basic
import Mathlib.Logic.Function.Basic

/-!
Finite consistency step of the transposition lifting lemma.
An assignment is specified on the whole index set. On a finite set
the predicate of admissibility depends only on its restriction there.
The alphabet may encode the permutations of a fixed finite set.
-/

namespace DeckPairs
open Finset
variable {α β : Type*} [DecidableEq α] [Fintype β]

def Local (R : Finset α → (α → β) → Prop) : Prop :=
  ∀ S x y, (∀ i ∈ S, x i = y i) → R S x → R S y

def Hereditary (R : Finset α → (α → β) → Prop) : Prop :=
  ∀ S T : Finset α, S ⊆ T → ∀ x, R T x → R S x

noncomputable def choices (R : Finset α → (α → β) → Prop)
    (S : Finset α) (x : α → β) (i : α) : Finset β := by
  classical
  exact univ.filter (fun b => R (insert i S) (Function.update x i b))

lemma mem_choices {R : Finset α → (α → β) → Prop}
    {S : Finset α} {x : α → β} {i : α} {b : β} :
    b ∈ choices R S x i ↔ R (insert i S) (Function.update x i b) := by
  classical
  simp [choices]

/-- A plateau of constant positive branching of width k suffices for
a single assignment locally admissible on every set of at most k indices. -/
theorem glue {R : Finset α → (α → β) → Prop}
    (loc : Local R) (down : Hereditary R)
    (A : Finset α) (x : α → β) (hx : R A x)
    {k b : ℕ} (hk : 0 < k) (hb : 0 < b)
    (plateau : ∀ T : Finset α, A ⊆ T → T.card < A.card + k →
      ∀ y, R T y → ∀ i ∉ T, (choices R T y i).card = b) :
    ∃ y, (∀ i ∈ A, y i = x i) ∧
      ∀ S : Finset α, S.card ≤ k → R S y := by
  classical
  have choose : ∀ i, ∃ v, (i ∈ A → v = x i) ∧
      (i ∉ A → v ∈ choices R A x i) := by
    intro i
    by_cases hi : i ∈ A
    · exact ⟨x i, fun _ => rfl, fun h => (h hi).elim⟩
    · obtain ⟨v, hv⟩ := card_pos.mp (show 0 < (choices R A x i).card by
        rw [plateau A Subset.rfl (by omega) x hx i hi]
        exact hb)
      exact ⟨v, fun h => (hi h).elim, fun _ => hv⟩
  choose y hy using choose
  have ha : ∀ i ∈ A, y i = x i := fun i hi => (hy i).1 hi
  have hyA : R A y := loc A x y (fun i hi => (ha i hi).symm) hx
  have step : ∀ S : Finset α, S.card ≤ k → R (A ∪ S) y := by
    intro S
    induction S using Finset.induction_on with
    | empty =>
      intro _
      simpa using hyA
    | @insert i S hi ih =>
      intro size
      rw [card_insert_of_notMem hi] at size
      have good := ih (by omega)
      have eq : A ∪ insert i S = insert i (A ∪ S) := by
        ext j
        simp only [mem_union, mem_insert]
        tauto
      rw [eq]
      by_cases hm : i ∈ A ∪ S
      · simpa [insert_eq_of_mem hm] using good
      have hia : i ∉ A := fun h => hm (mem_union_left _ h)
      have sub : choices R (A ∪ S) y i ⊆ choices R A x i := by
        intro v hv
        apply mem_choices.mpr
        apply loc (insert i A) (Function.update y i v)
        · intro j hj
          rcases mem_insert.mp hj with hj|hj
          · subst j
            simp
          · have ne : j ≠ i := by
              intro eqji
              subst j
              contradiction
            simp [Function.update_of_ne ne, ha j hj]
        · exact down _ _ (insert_subset_insert i subset_union_left) _ (mem_choices.mp hv)
      have hcard : (A ∪ S).card < A.card + k := by
        have := card_union_le A S
        omega
      have same : choices R (A ∪ S) y i = choices R A x i := by
        apply eq_of_subset_of_card_le sub
        rw [plateau (A ∪ S) subset_union_left hcard y good i hm,
          plateau A Subset.rfl (by omega) x hx i hia]
      have now : y i ∈ choices R (A ∪ S) y i := same.symm ▸ (hy i).2 hia
      simpa using mem_choices.mp now
  exact ⟨y, ha, fun S hS => down _ _ subset_union_right y (step S hS)⟩

end DeckPairs
#print axioms DeckPairs.glue
