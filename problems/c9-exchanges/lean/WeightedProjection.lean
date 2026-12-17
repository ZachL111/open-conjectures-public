import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod

/-!
Weighted projection for codes in a product of two reflexive relations.
All weights are scaled to natural numbers using a common denominator.
The application to the nine-cycle and the finite covers are separate.
-/
open Finset
namespace WeightedProjection

def Code {A : Type} (r : A → A → Prop) (s : Finset A) :=
  ∀ x ∈ s, ∀ y ∈ s, r x y → x = y

def joint {A B : Type} (r : A → A → Prop) (t : B → B → Prop) (x y : A × B) :=
  r x.1 y.1 ∧ t x.2 y.2

variable {A B I : Type} [DecidableEq B]

def proj (s : Finset (A × B)) (c : A → Bool) : Finset B :=
  (s.filter fun x => c x.1).image Prod.snd

theorem project {r : A → A → Prop} {t : B → B → Prop} (refl : ∀ b, t b b)
    {s : Finset (A × B)} (hs : Code (joint r t) s)
    {c : A → Bool} (cl : ∀ a a', c a → c a' → r a a') :
    Code t (proj s c) ∧ (proj s c).card = (s.filter fun x => c x.1).card := by
  have h : ∀ x ∈ s.filter (fun p => c p.1), ∀ y ∈ s.filter (fun p => c p.1),
      t x.2 y.2 → x = y := by
    intro x hx y hy ht
    obtain ⟨xs, xc⟩ := mem_filter.mp hx
    obtain ⟨ys, yc⟩ := mem_filter.mp hy
    exact hs x xs y ys ⟨cl _ _ xc yc, ht⟩
  constructor
  · intro a ha b hb hab
    obtain ⟨x, hx, rfl⟩ := mem_image.mp ha
    obtain ⟨y, hy, rfl⟩ := mem_image.mp hb
    exact congrArg Prod.snd (h _ hx _ hy hab)
  · apply card_image_of_injOn
    intro x hx y hy he
    apply h _ hx _ hy
    rw [show x.2 = y.2 from he]
    exact refl _

/-- The total charge on the words plus any certified slice losses is at
most the weighted sum of the per-slice upper bounds. -/
theorem weighted {r : A → A → Prop} {t : B → B → Prop} (refl : ∀ b, t b b)
    {s : Finset (A × B)} (hs : Code (joint r t) s)
    (idx : Finset I) (c : I → A → Bool) (w cap loss : I → ℕ)
    (charge : A → ℕ)
    (cl : ∀ i ∈ idx, ∀ a a', c i a → c i a' → r a a')
    (cover : ∀ x ∈ s, charge x.1 ≤ ∑ i ∈ idx, if c i x.1 then w i else 0)
    (bound : ∀ i ∈ idx, Code t (proj s (c i)) →
      (proj s (c i)).card + loss i ≤ cap i) :
    (∑ x ∈ s, charge x.1) + (∑ i ∈ idx, w i * loss i) ≤
      ∑ i ∈ idx, w i * cap i := by
  have h : (∑ x ∈ s, charge x.1) ≤ ∑ i ∈ idx, w i * (proj s (c i)).card := by
    refine (sum_le_sum cover).trans ?_
    rw [sum_comm]
    apply sum_le_sum
    intro i hi
    rw [(project refl hs (cl i hi)).2, ← sum_filter]
    simp [mul_comm]
  refine (Nat.add_le_add_right h _).trans ?_
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro i hi
  rw [← Nat.left_distrib]
  exact Nat.mul_le_mul_left _ (bound i hi (project refl hs (cl i hi)).1)

#print axioms project
#print axioms weighted
end WeightedProjection
