import Mathlib.Data.Nat.Digits.Defs
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
# The second equality of Guo, Jouhet and Zeng, Conjecture 5.4, is false

V. J. W. Guo, F. Jouhet, J. Zeng, Factors of alternating sums of products of binomial and
q-binomial coefficients, Acta Arith. 127 (2007), Conjecture 5.4 (arXiv math/0511635, p. 13):
for every positive integer `n`,

  gcd ( ∑_{k=-n}^{n} (-1)^k C(2n, n+k)^(3r+1) , r = 1, 2, ... ) = C(2n, n) 7^β(n) 13^γ(n).

We define the sum over the integers `k ∈ [-n, n]`, the statistics `β` and `γ` from
`Nat.digits`, and state the equality as: the predicted number is a greatest common
divisor of the family, i.e. it divides every member and every common divisor divides it.
The statement fails at `n = 74`.
-/

namespace GJZ
open Finset

/-- `S s n = ∑_{k=-n}^{n} (-1)^k C(2n, n+k)^s`, summed over integers `k`.
For `k ∈ [-n, n]` we have `(-1)^k = (-1)^|k|` and `n + k ≥ 0`. -/
def S (s n : ℕ) : ℤ :=
  ∑ k ∈ Icc (-(n : ℤ)) n, (-1 : ℤ) ^ k.natAbs * ((Nat.choose (2 * n) ((n : ℤ) + k).toNat : ℕ) : ℤ) ^ s

/-- The paper writes `n = [b₁ ⋯ bₛ]₇`, most significant digit first. `betaAux` takes the
digits in that order and counts the digits `1` that are not immediately followed by
`4`, `5` or `6`. -/
def betaAux : List ℕ → ℕ
  | [] => 0
  | d :: rest =>
      (if d = 1 ∧ ¬ (rest.head? = some 4 ∨ rest.head? = some 5 ∨ rest.head? = some 6) then 1 else 0)
        + betaAux rest

/-- `β(n)`: `Nat.digits 7 n` lists the digits least significant first, so we reverse it. -/
def beta (n : ℕ) : ℕ := betaAux (Nat.digits 7 n).reverse

/-- `sixesThenBig l` holds when `l` begins with zero or more `6`s followed by one of
`7, …, 12`. -/
def sixesThenBig : List ℕ → Bool
  | [] => false
  | d :: rest => if d = 6 then sixesThenBig rest else (decide (7 ≤ d) && decide (d ≤ 12))

/-- Counts the digits `1` immediately followed by one of `7, …, 12`, or immediately followed
by a number of `6`s and then one of `7, …, 12` (digits most significant first). -/
def gammaAux : List ℕ → ℕ
  | [] => 0
  | d :: rest => (if d = 1 ∧ sixesThenBig rest = true then 1 else 0) + gammaAux rest

/-- `γ(n)`, from the base 13 digits written most significant first. -/
def gamma (n : ℕ) : ℕ := gammaAux (Nat.digits 13 n).reverse

/-- `g` is a greatest common divisor of the family `f r`, `r ≥ 1`. -/
def IsGcdOfFamily (g : ℤ) (f : ℕ → ℤ) : Prop :=
  (∀ r, 1 ≤ r → g ∣ f r) ∧ ∀ d : ℤ, (∀ r, 1 ≤ r → d ∣ f r) → d ∣ g

/-- The second equality of Conjecture 5.4. -/
def SecondEquality : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    IsGcdOfFamily (((Nat.choose (2 * n) n : ℕ) : ℤ) * 7 ^ beta n * 13 ^ gamma n)
      (fun r => S (3 * r + 1) n)

/-! The worked examples printed in the paper, as a check of the definitions. -/
example : beta 2480 = 1 := by norm_num [beta, betaAux]
example : beta 400 = 4 := by simp [beta, betaAux]
example : gamma 3296 = 1 := by norm_num [gamma, gammaAux, sixesThenBig]
example : gamma 97110800 = 4 := by norm_num [gamma, gammaAux, sixesThenBig]

theorem beta_74 : beta 74 = 1 := by norm_num [beta, betaAux]
theorem gamma_74 : gamma 74 = 0 := by norm_num [gamma, gammaAux, sixesThenBig]

/-- The same sum with each binomial coefficient written through factorials, which the
kernel evaluates quickly. -/
def Sf (s n : ℕ) : ℤ :=
  ∑ k ∈ Icc (-(n : ℤ)) n, (-1 : ℤ) ^ k.natAbs *
    (((2 * n).factorial /
        (((n : ℤ) + k).toNat.factorial * (2 * n - ((n : ℤ) + k).toNat).factorial) : ℕ) : ℤ) ^ s

theorem S_eq_Sf (s n : ℕ) : S s n = Sf s n := by
  unfold S Sf
  refine Finset.sum_congr rfl ?_
  intro k hk
  rw [Finset.mem_Icc] at hk
  rw [Nat.choose_eq_factorial_div_factorial (by omega)]

theorem central_74 :
    Nat.choose 148 74 = Nat.factorial 148 / (Nat.factorial 74 * Nat.factorial 74) := by
  have h : (148 : ℕ) - 74 = 74 := by norm_num
  rw [Nat.choose_eq_factorial_div_factorial (by norm_num : 74 ≤ 148), h]

set_option maxRecDepth 100000 in
/-- `S₄(74) ≡ 5·C(148,74) (mod 7·C(148,74))`, by kernel evaluation of exact integers. -/
theorem Sf_4_74 :
    Sf 4 74 % (7 * ((Nat.factorial 148 / (Nat.factorial 74 * Nat.factorial 74) : ℕ) : ℤ)) =
      5 * ((Nat.factorial 148 / (Nat.factorial 74 * Nat.factorial 74) : ℕ) : ℤ) := by
  decide +kernel

theorem central_74_pos : 0 < Nat.choose 148 74 := Nat.choose_pos (by norm_num)

/-- `7·C(148,74)` does not divide `S₄(74)`. -/
theorem not_dvd_S_4_74 : ¬ ((((Nat.choose 148 74 : ℕ) : ℤ) * 7) ∣ S 4 74) := by
  intro h
  have h0 := Int.emod_eq_zero_of_dvd h
  rw [S_eq_Sf, central_74, mul_comm, Sf_4_74] at h0
  have hpos := central_74_pos
  rw [central_74] at hpos
  omega

/-- The second equality of Conjecture 5.4 is false (it fails at `n = 74`, `r = 1`). -/
theorem second_equality_false : ¬ SecondEquality := by
  intro h
  have h1 := (h 74 (by norm_num)).1 1 le_rfl
  rw [beta_74, gamma_74] at h1
  norm_num at h1
  exact not_dvd_S_4_74 h1

end GJZ
