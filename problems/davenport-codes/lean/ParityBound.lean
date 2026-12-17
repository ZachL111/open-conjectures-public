import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
A finite factorization proof of the parity bound for ternary syndromes.
All sums involving the binary labels have coefficients in ZMod 2.
-/
namespace ParityBound

abbrev F := ZMod 2

/-- A decomposition of the identity into rank-one summands. -/
theorem identity_bound {X I : Type} [Fintype X] [DecidableEq X] [Fintype I]
    (l r : X → I → F)
    (h : ∀ x y, ∑ i, l x i * r y i = if x = y then 1 else 0) :
    Fintype.card X ≤ Fintype.card I := by
  classical
  let enc (a : X → F) (i : I) := ∑ x, a x * l x i
  let dec (b : I → F) (y : X) := ∑ i, b i * r y i
  have left : Function.LeftInverse dec enc := by
    intro a
    funext y
    dsimp [dec, enc]
    simp only [Finset.sum_mul, mul_assoc]
    rw [Finset.sum_comm]
    simp [← Finset.mul_sum, h]
  have hh := Fintype.card_le_of_injective _ left.injective
  simp only [Fintype.card_fun, F, ZMod.card] at hh
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hh

abbrev Term (m : ℕ) := Option (Fin m × Bool)
def u (x : Fin 3) : F := if x = 0 then 1 else 0
def v (x : Fin 3) : F := if x = 1 then 1 else 0
def w (x : Fin 3) : F := if x = 2 then 1 else 0

lemma diff : ∀ x y : Fin 3,
    (u x + w x) * (v y + w y) + (v x + w x) * (u y + w y) =
    if x = y then (0 : F) else 1 := by decide

variable {m q r : ℕ}
abbrev Word (n : ℕ) := Fin n → Fin 3

def L (x : Word m) : Term m → F
  | none => 1
  | some (i,true) => u (x i) + w (x i)
  | some (i,false) => v (x i) + w (x i)

def R (b : Fin m → F) (y : Word m) : Term m → F
  | none => 1
  | some (i,true) => (v (y i) + w (y i)) * b i
  | some (i,false) => (u (y i) + w (y i)) * b i

def parity (b : Fin m → F) (x y : Word m) : F :=
  ∑ i, (if x i = y i then 0 else 1) * b i

lemma factor (b : Fin m → F) (x y : Word m) :
    ∑ i, L x i * R b y i = 1 + parity b x y := by
  rw [Fintype.sum_option, Fintype.sum_prod_type]
  simp only [Fintype.sum_bool, L, R, one_mul, ← mul_assoc, ← add_mul, diff, parity]

/-- Two different words in the same ternary fiber must differ in positions
whose binary labels sum to a nonzero vector. -/
theorem syndrome_bound (f : Word m → Word r) (b : Fin q → Fin m → F)
    (sep : ∀ x y : Word m, x ≠ y → f x = f y → ∃ j, parity (b j) x y = 1) :
    3 ^ m ≤ 3 ^ r * (2 * m + 1) ^ q := by
  let l (x : Word m) (p : Word r × (Fin q → Term m)) : F :=
    if f x = p.1 then ∏ j, L x (p.2 j) else 0
  let right (y : Word m) (p : Word r × (Fin q → Term m)) : F :=
    if f y = p.1 then ∏ j, R (b j) y (p.2 j) else 0
  have h : ∀ x y, ∑ i, l x i * right y i = if x = y then 1 else 0 := by
    intro x y
    rw [Fintype.sum_prod_type]
    simp only [l, right, ite_mul, zero_mul, Finset.sum_ite_irrel, Finset.sum_const_zero]
    rw [Finset.sum_ite_eq (Finset.univ : Finset (Word r)) (f x)]
    simp only [Finset.mem_univ, ↓reduceIte]
    by_cases hy : f x = f y
    · simp only [← hy, ↓reduceIte, ← Finset.prod_mul_distrib]
      rw [← Fintype.prod_sum (fun j i => L x i * R (b j) y i)]
      simp only [factor]
      by_cases he : x = y
      · subst y
        simp [parity]
      · obtain ⟨j, hj⟩ := sep x y he hy
        rw [if_neg he]
        exact Finset.prod_eq_zero (Finset.mem_univ j) (by rw [hj]; decide)
    · have ne : x ≠ y := fun e => hy (congrArg f e)
      simp [Ne.symm hy, ne]
  simpa [Word, Term, Fintype.card_fun, Nat.mul_comm m 2] using identity_bound l right h

#print axioms syndrome_bound
end ParityBound

namespace SevenColumns

/-- Values 0, 1, 2 stand for the coefficients 0, 1, -1. -/
def s (x : Fin 3) : Nat := if x = 2 then 8 else x.val

/- The displayed matrix has no nonzero signed relation modulo 3,3,3,9. -/
set_option maxHeartbeats 8000000 in
theorem independent :
    ∀ a b c d e f g : Fin 3,
    c = a + b → d = b - a → f = b + e →
    (4 * s a + s b + s c + s d + s e + s f + s g) % 9 = 0 →
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 := by
  intro a b c d e f g hc hd hf
  subst c d f
  revert a b e g
  decide +kernel

#print axioms independent
end SevenColumns
