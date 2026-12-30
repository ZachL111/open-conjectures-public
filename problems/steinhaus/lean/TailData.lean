import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
The scalar estimates for the measurable Steinhaus problem.
Here x is log radius, and m x is the measure outside the disk of radius exp x.
This module states the required analytic inputs, including all constants
affecting the four consecutive smoothing scales. Existence of these estimates
for a putative tiling is proved in the paper, not assumed as an axiom in Lean.
-/
open Real Filter Topology
namespace Steinhaus

def p : ℝ := 2.95
noncomputable def decay (a x : ℝ) : ℝ := exp (-a * x)
def Power (m : ℝ → ℝ) (a : ℝ) : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∀ᶠ x in atTop, m x ≤ C * decay a x

/-- Squared form of the pairing bound with two different powers of the tail. -/
def Pairing (C A B t : ℝ) : Prop :=
  t ^ 2 ≤ C * (A * t ^ ((2 : ℝ) - p⁻¹) + B * t)

/-- The four error terms from the mollifications and the Fourier remainder. -/
noncomputable def errors (γ x : ℝ) : ℝ :=
  decay (1.8 + 0.99 * γ) x + decay (0.425 + 2.15 * γ) x +
    decay (0.385 + 2.236 * γ) x + decay (0.328 + 2.278 * γ) x +
    decay (0.311 + 2.311 * γ) x

/-- The initial estimate, with 0.35 in place of 0.36 after passing from
dyadic to arbitrary radii and decreasing the unspecified positive error exponent. -/
def Initial (m : ℝ → ℝ) : Prop :=
  ∃ C δ : ℝ, 0 < C ∧ 0 < δ ∧ ∀ᶠ x in atTop,
    Pairing C (m (0.35 * x) + decay δ x) (decay 0.15 x) (m x)

/-- The refined estimate supplied by a power bound for the tail. -/
def Refined (m : ℝ → ℝ) : Prop :=
  ∀ a : ℝ, 0 < a → a ≤ 2.01 → Power m a → ∃ C : ℝ, 0 < C ∧
    ∀ᶠ x in atTop, Pairing C (decay (0.99 * (0.369 * a)) x)
      (errors (0.369 * a) x) (m x)

/-- The formal target concerns the bootstrap and dyadic moment only. -/
def Conclusion (m : ℝ → ℝ) : Prop :=
  (∃ a : ℝ, 2 < a ∧ Power m a) ∧
    Summable (fun n : ℕ => (4 : ℝ) ^ n * m (n * log 2))

end Steinhaus
