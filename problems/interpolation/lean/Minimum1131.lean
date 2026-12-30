import Equation
import FreeNodes
import Endpoint
import Functional
import Symmetry1131

/-!
# A unique exact answer for all orders

The rational balance equations have one ordered solution, and all
minimizers of the unrestricted integral are precisely its permutations.
The number of nodes in the main theorem here is n + 2.
-/
noncomputable section
namespace Nodes1131
variable {n : ℕ}

theorem balanced_iff {v : Fin n → ℝ} (hv : v ∈ chamber n) :
    Balanced (extend v) ↔ ∀ w ∈ chamber n, free v ≤ free w := by
  unfold Balanced
  rw [rationalB_eq, residual_iff, stationary_iff hv, free_min_iff hv]
  have hs : StrictMono (extend v) := hv
  simp only [hs, extend_left, extend_right, true_and]

/-- Existence and uniqueness with no minimization in the defining condition. -/
theorem unique_balanced (n : ℕ) : ∃! x : Fin (n+2) → ℝ, Balanced x := by
  obtain ⟨v, ⟨hv, hm⟩, hu⟩ := free_unique n
  refine ⟨extend v, (balanced_iff hv).mpr hm, ?_⟩
  intro x hx
  obtain ⟨w, hw, rfl⟩ := exists_extend hx.1 hx.2.1 hx.2.2.1
  exact congrArg extend (hu w ⟨hw, (balanced_iff hw).mp hx⟩)

theorem Balanced.inside {x : Fin (n+2) → ℝ} (hx : Balanced x) :
    ∀ i, x i ∈ Set.Icc (-1 : ℝ) 1 := by
  intro i
  rw [Set.mem_Icc, ← hx.2.1, ← hx.2.2.1]
  exact ⟨hx.1.monotone (Fin.zero_le i), hx.1.monotone (Fin.le_last i)⟩

theorem Balanced.ordered {x : Fin (n+2) → ℝ} (hx : Balanced x)
    (y : Fin (n+2) → ℝ) (hy : StrictMono y) (hI : ∀ i, y i ∈ Set.Icc (-1 : ℝ) 1) :
    integralSum x ≤ integralSum y ∧ (integralSum y = integralSum x → y = x) := by
  obtain ⟨v, hv, rfl⟩ := exists_extend hx.1 hx.2.1 hx.2.2.1
  have hm := (balanced_iff hv).mp hx
  have hc (w : Fin n → ℝ) : integralSum (extend w) = free w := integralSum_eq_objective _
  by_cases h : y 0 ≠ -1 ∨ y (Fin.last (n+1)) ≠ 1
  · obtain ⟨w, hw, he⟩ := endpoint_reduction hy hI h
    rw [hc] at he
    have hlt := lt_of_le_of_lt (hm w hw) he
    rw [hc v]
    exact ⟨hlt.le, fun h' => (hlt.ne' h').elim⟩
  push Not at h
  obtain ⟨w, hw, rfl⟩ := exists_extend hy h.1 h.2
  rw [hc v, hc w]
  refine ⟨hm w hw, fun he => ?_⟩
  exact (unique_balanced n).unique
    ((balanced_iff hw).mpr fun z hz => he.trans_le (hm z hz)) hx

theorem Balanced.symmetry {x : Fin (n+2) → ℝ} (hx : Balanced x) :
    ∀ i, x i = -x i.rev :=
  orderedSymmetry hx.1 hx.inside fun y hy hI => (hx.ordered y hy hI).2


theorem Balanced.optimal {x : Fin (n+2) → ℝ} (hx : Balanced x)
    (y : Fin (n+2) → ℝ) (hy : Function.Injective y) (hI : ∀ i, y i ∈ Set.Icc (-1 : ℝ) 1) :
    integralSum x ≤ integralSum y ∧
      (integralSum y = integralSum x ↔ ∃ σ : Equiv.Perm (Fin (n+2)), y = x ∘ σ) :=
  unorderedMinimum (fun z hz h => (hx.ordered z hz h).1)
    (fun z hz h => (hx.ordered z hz h).2) y hy hI

theorem unique_ordered (n : ℕ) :
    ∃! x : Fin (n+2) → ℝ, StrictMono x ∧ (∀ i, x i ∈ Set.Icc (-1 : ℝ) 1) ∧
      ∀ y : Fin (n+2) → ℝ, Function.Injective y →
        (∀ i, y i ∈ Set.Icc (-1 : ℝ) 1) → integralSum x ≤ integralSum y := by
  obtain ⟨x, hx, _⟩ := unique_balanced n
  refine ⟨x, ⟨hx.1, hx.inside, fun y hy hI => (hx.optimal y hy hI).1⟩, ?_⟩
  rintro y ⟨hy, hI, hm⟩
  have h := hx.ordered y hy hI
  exact h.2 ((hm x hx.1.injective hx.inside).antisymm h.1)

end Nodes1131
