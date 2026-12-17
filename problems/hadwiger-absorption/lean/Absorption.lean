import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
Integer implications of the spanning test and the scalar form of
the direction-count recurrence for an absorbed coordinate.
-/
namespace Absorption

def cutoff (n : ℕ) := (n-1)/2

theorem proper (n w p a c : ℕ) (hw : w < n) (ha : cutoff n < a)
    (hc : c ≤ cutoff (n-w)) (h : a ≤ p+c) : w < 2*p := by
  unfold cutoff at *
  omega

theorem entire (n p a : ℕ) (hn : 0 < n) (ha : cutoff n < a) (h : a ≤ p) :
    n < 2*p ∨ (n = 2*p ∧ n % 2 = 0) := by
  unfold cutoff at *
  omega

theorem split (n p q : ℕ) (hp : p ≤ 2*n) (hq : q ≤ n) :
    p+2*q ≤ 4*n ∧ (p < 2*n → p+2*q < 4*n) := by omega

theorem conflict (d h k : ℕ) (hd : 0 < d) (hk : k ≤ cutoff d)
    (hp : h < k) : 2*h+3 ≤ d := by
  unfold cutoff at *
  omega

#print axioms proper
#print axioms entire
#print axioms split
#print axioms conflict
end Absorption
