import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
At a marked point, I indexes the marked directions and w i is a witness.
Coordinate a i carries the anchor of the i-th direction.
-/
namespace ProductStability
open Finset

/-- Counting ordered incidences. The diagonal is always present,
and each unordered off-diagonal pair contributes at least one. -/
theorem incidence {I : Type} [Fintype I] [DecidableEq I]
    (b : I → I → ℕ) (k : ℕ) (hk : 1 ≤ k)
    (row : ∀ i, ∑ j, b i j ≤ k)
    (pair : ∀ i j, 1 + (if i = j then 1 else 0) ≤ b i j + b j i) :
    Fintype.card I + 1 ≤ 2 * k := by
  have h1 := sum_le_sum (s := (univ : Finset I)) (fun i _ =>
    sum_le_sum (s := (univ : Finset I)) (fun j _ => pair i j))
  simp only [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one,
    sum_ite_eq, mem_univ, if_true] at h1
  rw [sum_comm (f := fun i j => b j i)] at h1
  have h2 := sum_le_sum (s := (univ : Finset I)) (fun i _ => row i)
  simp only [sum_const, card_univ, nsmul_eq_mul] at h2
  by_cases hz : Fintype.card I = 0
  · omega
  have hp : 0 < Fintype.card I := Nat.pos_of_ne_zero hz
  apply Nat.le_of_mul_le_mul_left _ hp
  nlinarith

/-- At most 2k−1 directions can share a point. The hypotheses here
record how the witnesses at that point meet its coordinate cliques. -/
theorem competing {I V : Type} [Fintype I] [DecidableEq I]
    (close : V → V → Prop) (a : I → V) (w : I → I → V)
    (off : I → I → Prop) [DecidableRel off] (k : ℕ) (hk : 1 ≤ k)
    (cost : ∀ i, ∑ j, (if off i j then 1 else 0 : ℕ) ≤ k)
    (changed : ∀ i, off i i)
    (agree : ∀ i j, ¬off i j → w i j = a j)
    (touch : ∀ i, close (w i i) (a i))
    (separate : ∀ i j, i ≠ j →
       ¬ close (w i i) (w j i) ∨ ¬ close (w j j) (w i j)) :
    Fintype.card I + 1 ≤ 2 * k := by
  apply incidence (fun i j => if off i j then 1 else 0) k hk cost
  intro i j
  by_cases e : i = j
  · subst j
    simp [changed]
  by_cases h : off i j
  · simp [h, e]
  by_cases g : off j i
  · simp [g, e]
  have sep := separate i j e
  rw [agree i j h, agree j i g] at sep
  exact (sep.elim (fun s => s (touch i)) (fun s => s (touch j))).elim

/-- The one-line count underlying the lower bound on the number of marks.
A is the code on the line outside the anchors. N is a set of anchors
containing every anchor close to a letter of A. -/
theorem extra_anchor {V : Type} [DecidableEq V]
    (close : V → V → Prop)
    (code : Finset V → Prop)
    (independent : ∀ X, code X ↔
        ∀ x ∈ X, ∀ y ∈ X, x ≠ y → ¬close x y)
    (symm : ∀ x y, close x y → close y x)
    (P A N : Finset V)
    (unique : ∀ X, code X → X ≠ P → X.card < P.card)
    (hp : code P) (ha : code A) (ne : A.Nonempty)
    (dis : Disjoint A P) (sub : N ⊆ P)
    (cover : ∀ a ∈ A, ∀ p ∈ P, close a p → p ∈ N) :
    A.card + 1 ≤ N.card := by
  have hp' := (independent P).mp hp
  have ha' := (independent A).mp ha
  have hcode : code (A ∪ (P \ N)) := by
    apply (independent _).mpr
    intro x hx y hy hxy hc
    rcases mem_union.mp hx with xA|xC <;> rcases mem_union.mp hy with yA|yC
    · exact ha' x xA y yA hxy hc
    · exact (mem_sdiff.mp yC).2 (cover x xA y (mem_sdiff.mp yC).1 hc)
    · exact (mem_sdiff.mp xC).2 (cover y yA x (mem_sdiff.mp xC).1 (symm _ _ hc))
    · exact hp' x (mem_sdiff.mp xC).1 y (mem_sdiff.mp yC).1 hxy hc
  have hne : A ∪ (P \ N) ≠ P := by
    intro eq
    obtain ⟨a,ha⟩ := ne
    apply disjoint_left.mp dis ha
    rw [←eq]
    exact mem_union_left _ ha
  have h := unique _ hcode hne
  have hs := card_le_card sub
  rw [card_union_of_disjoint (dis.mono_right sdiff_subset), card_sdiff_of_subset sub] at h
  omega

/-- Algebra for the mass estimate, clearing the box volume in the grid.
For each direction, the sum over the grid of low incidences is bounded
by q−1 times the number of marks. -/
theorem sum_marks {X I : Type} [Fintype X] [Fintype I]
    (low marks : X → I → ℕ) (u : X → ℕ) (q k : ℕ)
    (by_dir : ∀ i, ∑ x, low x i ≤ (q-1) * ∑ x, marks x i)
    (by_pt : ∀ x, ∑ i, marks x i ≤ (2*k-1) * u x) :
    ∑ x, ∑ i, low x i ≤ (q-1) * (2*k-1) * ∑ x, u x := by
  have h := sum_le_sum (s := (univ : Finset I)) (fun i _ => by_dir i)
  have g := sum_le_sum (s := (univ : Finset X)) (fun x _ => by_pt x)
  rw [← mul_sum, sum_comm (f := fun i x => marks x i)] at h
  rw [← mul_sum] at g
  rw [sum_comm, mul_assoc]
  exact h.trans (Nat.mul_le_mul_left _ g)

end ProductStability
#print axioms ProductStability.incidence
#print axioms ProductStability.competing
#print axioms ProductStability.extra_anchor
#print axioms ProductStability.sum_marks
