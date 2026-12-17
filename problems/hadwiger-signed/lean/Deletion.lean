import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
Scalar and counting implications in the deletion and upper-set tests.
The hypotheses about ranks, tight sets and their orders are derived
in the paper.
-/
namespace Deletion

def threshold (k : ℕ) := (k-1)/2

/-- The number of positive coordinates in a proper intersection W is
strictly greater than half its size. Here a is g(X), c is g(X\A),
n is the size of X, w the size of W and p the positive count in W. -/
theorem proper {a c : ℝ} {n w p : ℕ} (hn : w < n)
    (ha : (threshold n : ℝ) < a) (hc : c ≤ (threshold (n-w) : ℝ))
    (hp : a-c ≤ (p : ℝ)) : w < 2*p := by
  have hi : (threshold n : ℝ) < (p : ℝ) + (threshold (n-w) : ℝ) := by linarith
  have h : threshold n < p + threshold (n-w) := by exact_mod_cast hi
  unfold threshold at h
  omega

/-- If the whole block is included, a tie requires an even size. -/
theorem whole {a : ℝ} {n p : ℕ} (hn : 0 < n)
    (ha : (threshold n : ℝ) < a) (hp : a ≤ (p : ℝ)) :
    n < 2*p ∨ (n = 2*p ∧ n % 2 = 0) := by
  have h : threshold n < p := by exact_mod_cast lt_of_lt_of_le ha hp
  unfold threshold at h
  omega

/-- A nonempty upper set with h unit entries and positive remaining
mass has at least 2h+3 entries in the case without deletion. -/
theorem partial_mass {m : ℝ} {n h : ℕ} (hn : 0 < n)
    (hm : (h : ℝ) < m) (ht : m ≤ (threshold n : ℝ)) :
    2*h+3 ≤ n := by
  have h' : h < threshold n := by exact_mod_cast lt_of_lt_of_le hm ht
  unfold threshold at h'
  omega

#print axioms proper
#print axioms whole
#print axioms partial_mass
end Deletion
