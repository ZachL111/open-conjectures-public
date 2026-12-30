import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Prod

/-!
A ternary word is a map ℕ → Fin 3. Window (a,n) consists of the n letters at
a, ..., a+n-1. The pair (i,d) gives a nonempty factor of length d starting
at offset i in that window. No hypothesis restricts the position or length.
-/
open Finset
namespace Abelian

def counts (w : ℕ → Fin 3) (start length : ℕ) : Fin 3 → ℕ :=
  fun c => ((range length).filter fun t => w (start+t) = c).card

def distinctCounts (w : ℕ → Fin 3) (a n : ℕ) : Finset (Fin 3 → ℕ) :=
  (((range n ×ˢ Icc 1 n).filter fun p => p.1 + p.2 ≤ n).image
    fun p => counts w (a+p.1) p.2)

def Challenge : Prop :=
  ∃ w : ℕ → Fin 3, ∀ a n : ℕ, n^2 ≤ 2^44 * (distinctCounts w a n).card

end Abelian
