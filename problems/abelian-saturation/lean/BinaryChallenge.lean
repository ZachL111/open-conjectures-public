import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Order.Interval.Finset.Nat

/-!
For a binary word a vector of counts is determined by its length and
its count of ones. For each positive length ℓ ≤ n, the available offsets
in a window of length n are 0, …, n - ℓ. The score sums the number of
distinct counts at each length. Only nonempty factors contribute.
-/

namespace BinarySaturation
open Finset

abbrev Word := ℕ → Fin 2

def ones (w : Word) (a l : ℕ) : ℕ := ∑ i ∈ range l, (w (a+i)).val

def values (w : Word) (a n l : ℕ) : Finset ℕ :=
  (range (n + 1 - l)).image (fun i => ones w (a+i) l)

def score (w : Word) (a n : ℕ) : ℕ :=
  ∑ t ∈ range n, (values w a n (t+1)).card

def Attains (f : ℕ → ℝ) : Prop :=
  ∃ w : Word, ∃ c : ℝ, 0 < c ∧ ∀ a n : ℕ, 0 < n → c * f n ≤ (score w a n : ℝ)

noncomputable def rate (f : ℕ → ℝ) (k : ℕ) : ℝ :=
  f (2^k) / ((2 : ℝ)^k)^2

def ExactCriterion : Prop :=
  ∀ f : ℕ → ℝ, Monotone f → (∀ n, 0 ≤ f n) → (Attains f ↔ Summable (rate f))

end BinarySaturation
