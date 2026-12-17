import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-!
Fifth-power projection and explicit fourth- and fifth-power lower bounds.
Words are nested products of copies of Fin 9. Close means that no coordinate
separates the words by more than one cyclic step. Codes have no distinct close pair.
-/
open Finset
namespace CycleProjection
abbrev Z := Fin 9
abbrev Pair := Z × Z
abbrev Four := Pair × Pair
abbrev Five := Four × Z

def near (x y : Z) := y = x ∨ y = x+1 ∨ x = y+1
def both {A B : Type} (r : A → A → Prop) (s : B → B → Prop) (x y : A × B) :=
  r x.1 y.1 ∧ s x.2 y.2
def close2 := both near near
def close4 := both close2 close2
def close5 := both close4 near

def Code {A : Type} (r : A → A → Prop) (S : Finset A) :=
  ∀ x ∈ S, ∀ y ∈ S, r x y → x = y

def strip (t x : Z) := x = t ∨ x = t+1
instance (t x : Z) : Decidable (strip t x) := by unfold strip; infer_instance

lemma twice (x : Z) : ∑ t : Z, (if strip t x then 1 else 0 : ℕ) = 2 := by
  revert x
  decide +kernel

/-- Project the restriction to two adjacent values in the last coordinate.
Projection is injective on this restriction. -/
theorem projection {A : Type} [DecidableEq A] (r : A → A → Prop)
    (refl : ∀ x, r x x) (S : Finset (A × Z)) (good : Code (both r near) S)
    (B : ℕ) (bound : ∀ T : Finset A, Code r T → T.card ≤ B) :
    2*S.card ≤ 9*B := by
  let L (t : Z) := S.filter (fun p => strip t p.2)
  have localBound (t : Z) : (L t).card ≤ B := by
    have proj : ∀ x ∈ L t, ∀ y ∈ L t, r x.1 y.1 → x = y := by
      intro x hx y hy h
      obtain ⟨hx₁,hx₂⟩ := mem_filter.mp hx
      obtain ⟨hy₁,hy₂⟩ := mem_filter.mp hy
      apply good x hx₁ y hy₁
      refine ⟨h, ?_⟩
      rcases hx₂ with h₁|h₁ <;> rcases hy₂ with h₂|h₂ <;> simp [near, h₁, h₂]
    have inj : Set.InjOn Prod.fst (L t : Set (A × Z)) := by
      intro x hx y hy h
      apply proj x hx y hy
      rw [show x.1 = y.1 from h]
      exact refl _
    rw [← card_image_of_injOn inj]
    apply bound
    intro a ha b hb h
    obtain ⟨x,hx,rfl⟩ := mem_image.mp ha
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hb
    exact congrArg Prod.fst (proj x hx y hy h)
  calc
    _ = ∑ p ∈ S, ∑ t : Z, (if strip t p.2 then 1 else 0 : ℕ) := by simp only [twice]; simp [mul_comm]
    _ = ∑ t : Z, (L t).card := by
      rw [sum_comm]
      simp [L, Finset.sum_boole]
    _ ≤ ∑ _t : Z, B := sum_le_sum fun t _ => localBound t
    _ = 9*B := by simp [Z]

theorem fifth_upper (four : ∀ T : Finset Four, Code close4 T → T.card ≤ 341)
    (S : Finset Five) (good : Code close5 S) : S.card ≤ 1534 := by
  have h := projection close4 (fun x => by simp [close4,close2,both,near]) S good 341 four
  omega

def mask (x : Z × Fin 2) : Pair :=
  (x.1, 2*x.1 + (if x.2.val = 0 then 0 else 4))
def plane (x : Pair) : Pair × Z := (x, 2*x.1 + 4*x.2)

set_option maxHeartbeats 4000000 in
theorem mask_ok : ∀ x y, close2 (mask x) (mask y) → x = y := by
  unfold close2 both near
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem plane_ok : ∀ x y, both close2 near (plane x) (plane y) → x = y := by
  unfold close2 both near
  decide +kernel

lemma image_code {A B : Type} [Fintype A] [DecidableEq B] (r : B → B → Prop)
    (refl : ∀ z, r z z) (f : A → B) (sep : ∀ x y, r (f x) (f y) → x=y) :
    ∃ S : Finset B, Code r S ∧ S.card = Fintype.card A := by
  refine ⟨univ.image f, ?_, ?_⟩
  · intro x hx y hy h
    obtain ⟨i,_,rfl⟩ := mem_image.mp hx
    obtain ⟨j,_,rfl⟩ := mem_image.mp hy
    exact congrArg f (sep i j h)
  · rw [card_image_of_injective _ (fun i j h => sep i j (by rw [h]; exact refl _)), card_univ]

theorem fourth_lower : ∃ S : Finset Four, Code close4 S ∧ S.card = 324 := by
  let f := fun x : (Z × Fin 2) × (Z × Fin 2) => (mask x.1,mask x.2)
  have h : ∀ x y, close4 (f x) (f y) → x=y := by
    intro x y e
    exact Prod.ext (mask_ok _ _ e.1) (mask_ok _ _ e.2)
  simpa [Z] using image_code close4 (fun x => by simp [close4,close2,both,near]) f h

theorem fifth_lower : ∃ S : Finset Five, Code close5 S ∧ S.card = 1458 := by
  let f := fun x : (Z × Fin 2) × Pair => ((mask x.1,(plane x.2).1),(plane x.2).2)
  have h : ∀ x y, close5 (f x) (f y) → x=y := by
    intro x y e
    exact Prod.ext (mask_ok _ _ e.1.1) (plane_ok _ _ ⟨e.1.2,e.2⟩)
  simpa [Pair,Z] using image_code close5 (fun x => by simp [close5,close4,close2,both,near]) f h

#print axioms projection
#print axioms fourth_lower
#print axioms fifth_lower
#print axioms fifth_upper
end CycleProjection
