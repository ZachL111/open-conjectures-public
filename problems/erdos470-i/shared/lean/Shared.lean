import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
# Residual divisibility in the two-index determinant

A local factor of geometric length gcd(i+1,j+1) can be removed while
retaining the entire product over primes exclusive to one side.
-/

namespace SharedFactors
open Finset

def geometric (p a : ℕ) := ∑ i ∈ range a, p^i

theorem geometric_dvd (p : ℕ) {a b : ℕ} (h : a ∣ b) :
    geometric p a ∣ geometric p b := by
  obtain ⟨r, rfl⟩ := h
  induction r with
  | zero => simp [geometric]
  | succ r ih =>
    unfold geometric at *
    rw [Nat.mul_succ, sum_range_add]
    apply dvd_add ih
    simp_rw [pow_add]
    rw [← mul_sum]
    exact dvd_mul_left _ _

def base (s : Finset ℕ) (i j : ℕ → ℕ) :=
  ∏ p ∈ s, geometric p (Nat.gcd (i p+1) (j p+1))

def full (s : Finset ℕ) (i : ℕ → ℕ) :=
  ∏ p ∈ s, geometric p (i p+1)

def exclusive (s : Finset ℕ) (i j : ℕ → ℕ) :=
  ∏ p ∈ s, if j p = 0 then geometric p (i p+1) else 1

theorem remove_base (s : Finset ℕ) (i j : ℕ → ℕ) :
    base s i j * exclusive s i j ∣ full s i := by
  unfold base exclusive full
  rw [← prod_mul_distrib]
  apply prod_dvd_prod_of_dvd
  intro p _
  by_cases h : j p = 0
  · simp [h, geometric]
  · rw [if_neg h, mul_one]
    exact geometric_dvd p (Nat.gcd_dvd_left _ _)

/-- Common factors in the two exclusive products supply additional
divisibility, even if they also occur in the local geometric sums. -/
theorem extra_factor (s : Finset ℕ) (i j : ℕ → ℕ)
    {U V D : ℕ} (h₁ : D ∣ exclusive s i j) (h₂ : D ∣ exclusive s j i) :
    ((Nat.gcd U V * base s i j * D : ℕ) : ℤ) ∣
      ((full s i : ℤ) - 2*U)*V - ((full s j : ℤ) - 2*V)*U := by
  have d₁ := (mul_dvd_mul (dvd_refl (base s i j)) h₁).trans (remove_base s i j)
  have d₂ := (mul_dvd_mul (dvd_refl (base s j i)) h₂).trans (remove_base s j i)
  have eq : base s j i = base s i j := by
    unfold base
    exact prod_congr rfl (fun p _ => congrArg (geometric p) (Nat.gcd_comm _ _))
  rw [eq] at d₂
  rw [show ((full s i : ℤ) - 2*U)*V - ((full s j : ℤ) - 2*V)*U =
      V*(full s i : ℤ) - U*(full s j : ℤ) by ring, mul_assoc]
  apply dvd_sub
  · exact_mod_cast (mul_dvd_mul (Nat.gcd_dvd_right U V) d₁)
  · exact_mod_cast (mul_dvd_mul (Nat.gcd_dvd_left U V) d₂)

def weight (i j : ℕ) := i + j + min i j + (Nat.gcd (i+1) (j+1) - 1)
def charge (i j : ℕ) := if i % 2 = 0 ∧ j % 2 = 0 then 2 else 1

theorem shared_charge {i j : ℕ} (hi : 0 < i) (hj : 0 < j) :
    4 * charge i j ≤ weight i j := by
  unfold charge weight
  by_cases h : i = j
  · subst i
    rw [Nat.gcd_self]
    split <;> omega
  · split <;> omega

theorem exclusive_charge {i : ℕ} (hi : 0 < i) :
    charge i 0 ≤ weight i 0 := by
  unfold charge weight
  split <;> omega

#print axioms geometric_dvd
#print axioms remove_base
#print axioms extra_factor
#print axioms shared_charge
#print axioms exclusive_charge

end SharedFactors
