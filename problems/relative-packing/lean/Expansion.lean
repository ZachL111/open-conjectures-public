import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! A counterexample with two pentagons versus five isolated points.
Relations represent equality or adjacency. -/
namespace Expansion
open Finset
abbrev P := Fin 5
abbrev V := Fin 2 × P
def near (x y : P) := x = y ∨ x = y+1 ∨ y = x+1
def G (x y : V) := x.1 = y.1 ∧ near x.2 y.2
def ProdRel {A B : Type} (f : A → A → Prop) (g : B → B → Prop) (x y : A × B) :=
  f x.1 y.1 ∧ g x.2 y.2
def Code {A : Type} (r : A → A → Prop) (S : Finset A) :=
  ∀ x ∈ S, ∀ y ∈ S, r x y → x = y
def Below {A B : Type} (f : A → A → Prop) (g : B → B → Prop) :=
  ∀ (X : Type) [Fintype X] (r : X → X → Prop), (∀ x, r x x) →
    ∀ S : Finset (A × X), Code (ProdRel f r) S →
    ∃ T : Finset (B × X), Code (ProdRel g r) T ∧ S.card ≤ T.card

def hits (a b : V) := a.1 = b.1 ∧ (b.2 = a.2 ∨ b.2 = a.2+1)
instance (a b : V) : Decidable (hits a b) := by unfold hits; infer_instance
lemma twice (x : V) : ∑ a : V, (if hits a x then 1 else 0 : ℕ) = 2 := by
  revert x
  decide +kernel

theorem domination : Below G (@Eq P) := by
  classical
  intro X _ r refl S good
  let L (a : V) := S.filter (fun p => hits a p.1)
  obtain ⟨a,_,hmax⟩ := exists_max_image univ (fun i => (L i).card) univ_nonempty
  have proj : ∀ x ∈ L a, ∀ y ∈ L a, r x.2 y.2 → x = y := by
    intro x hx y hy h
    obtain ⟨hx₁,hx₂,hx₃⟩ := mem_filter.mp hx
    obtain ⟨hy₁,hy₂,hy₃⟩ := mem_filter.mp hy
    apply good x hx₁ y hy₁
    refine ⟨⟨hx₂.symm.trans hy₂,?_⟩,h⟩
    rcases hx₃ with h₁|h₁ <;> rcases hy₃ with h₂|h₂ <;> simp [near,h₁,h₂]
  let I := (L a).image Prod.snd
  have ic : Code r I := by
    intro b hb c hc h
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hb
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hc
    exact congrArg Prod.snd (proj x hx y hy h)
  have eq : I.card = (L a).card := by
    apply card_image_of_injOn
    intro x hx y hy h
    apply proj x hx y hy
    rw [show x.2 = y.2 from h]
    exact refl _
  have bound : 2*S.card ≤ 10*(L a).card := by
    calc
      _ = ∑ p ∈ S, ∑ i : V, (if hits i p.1 then 1 else 0 : ℕ) := by
        simp only [twice]; simp [mul_comm]
      _ = ∑ i : V, (L i).card := by rw [sum_comm]; simp [L, Finset.sum_boole]
      _ ≤ ∑ _i : V, (L a).card := sum_le_sum hmax
      _ = _ := by simp [V,P]
  refine ⟨(univ : Finset P) ×ˢ I,?_,?_⟩
  · intro x hx y hy h
    exact Prod.ext h.1 (ic _ (mem_product.mp hx).2 _ (mem_product.mp hy).2 h.2)
  · rw [card_product,eq,card_univ,Fintype.card_fin]
    omega

/-- Any map preserving separation is a homomorphism on complements. -/
def CanMap {A B : Type} (f : A → A → Prop) (g : B → B → Prop) :=
  ∃ c : A → B, ∀ x y, g (c x) (c y) → f x y

lemma three (c : P → P) (h : ∀ x y, c x = c y → near x y) :
    3 ≤ (univ.image c).card := by
  classical
  have h02 := mt (h 0 2) (by unfold near; decide)
  have h24 := mt (h 2 4) (by unfold near; decide)
  have h41 := mt (h 4 1) (by unfold near; decide)
  have h13 := mt (h 1 3) (by unfold near; decide)
  have h30 := mt (h 3 0) (by unfold near; decide)
  have enough (x y z : P) (xy : c x ≠ c y) (yz : c y ≠ c z) (xz : c x ≠ c z) :
      3 ≤ (univ.image c).card := by
    have sub : ({c x,c y,c z} : Finset P) ⊆ univ.image c := by
      intro w hw
      simp only [mem_insert,mem_singleton] at hw
      rcases hw with e|e|e <;> subst w <;> exact mem_image_of_mem c (mem_univ _)
    have b := card_le_card sub
    simpa [xy,yz,xz] using b
  by_cases e : c 0 = c 4
  · by_cases f : c 2 = c 1
    · exact enough 0 2 3 h02 (by rw [f]; exact h13) (Ne.symm h30)
    · exact enough 2 4 1 h24 h41 f
  · exact enough 0 2 4 h02 h24 e

theorem no_map : ¬ CanMap G (@Eq P) := by
  classical
  rintro ⟨c,h⟩
  let L (a : Fin 2) := univ.image (fun x : P => c (a,x))
  have size (a : Fin 2) : 3 ≤ (L a).card :=
    three _ (fun x y e => (h (a,x) (a,y) e).2)
  have dj : Disjoint (L 0) (L 1) := by
    apply disjoint_left.mpr
    intro x hx hy
    obtain ⟨u,_,hu⟩ := mem_image.mp hx
    obtain ⟨v,_,hv⟩ := mem_image.mp hy
    exact absurd (h (0,u) (1,v) (hu.trans hv.symm)).1 (by change (0 : Fin 2) ≠ 1; decide)
  have b := card_le_univ (L 0 ∪ L 1)
  rw [card_union_of_disjoint dj,Fintype.card_fin] at b
  have := size 0
  have := size 1
  omega

theorem counterexample : Below G (@Eq P) ∧ ¬ CanMap G (@Eq P) :=
  ⟨domination,no_map⟩
#print axioms counterexample

/-- Rounding simultaneously on every edge with zero deficiency. -/
theorem round_edges {A B : Type} (E : A → A → Prop) (R : B → B → Prop)
    (p q : B) (hpq : R p q) (hqp : R q p) (a : ℕ) (ha : 2 ≤ a)
    (S : A → Finset B)
    (ok : ∀ x y, E x y → ∀ b ∈ S x, ∀ c ∈ S y, R b c) :
    ∃ f : A → B, ∀ x y, E x y → (S x).card + (S y).card = a → R (f x) (f y) := by
  classical
  let f (x : A) := if (S x).card = 0 then p else
    if (S x).card = a then q else
    if h : 0 < (S x).card then Classical.choose (card_pos.mp h) else p
  have zero (x : A) (hx : (S x).card = 0) : f x = p := by dsimp [f]; rw [if_pos hx]
  have full (x : A) (hx : (S x).card = a) : f x = q := by
    dsimp [f]; rw [if_neg (by omega),if_pos hx]
  have mid (x : A) (hx : 0 < (S x).card) (h : (S x).card < a) : f x ∈ S x := by
    dsimp [f]
    rw [if_neg (by omega),if_neg (by omega),dif_pos hx]
    exact Classical.choose_spec (card_pos.mp hx)
  refine ⟨f,?_⟩
  intro x y e b
  by_cases X : (S x).card = 0
  · rw [zero x X,full y (by omega)]
    exact hpq
  by_cases Y : (S y).card = 0
  · rw [zero y Y,full x (by omega)]
    exact hqp
  exact ok x y e _ (mid x (by omega) (by omega)) _ (mid y (by omega) (by omega))

#print axioms round_edges
end Expansion
