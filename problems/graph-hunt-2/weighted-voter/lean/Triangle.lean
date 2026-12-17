import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
The weighted voter model on the triangle with options `0, 1, 2` and update rates `1, 4, 5`.
A configuration `(a, b, c)` lists the options of the three vertices. A vertex holding option `x`
updates at rate `rate x` and copies one of its two neighbours, each with probability one half.
The probability `h s` of consensus on an option other than `0`, started from `s`, is a solution of
the first-step equations `gen h s = 0` with the boundary values `0, 1, 1` at the three consensus
configurations. The theorem shows that every such solution equals `47/217` at `(0, 1, 2)`, which is
above the bound `(4 ^ ((1 / (1 + 1)) * 3) - 1) / (4 ^ 3 - 1)` of Conjecture 1 of Ganesh, Hauert and
Valla for `N = 3`, `N₁ = N₂ = 1` and second rate `4`.
-/

namespace WeightedVoter

/-- Update rates of the three options. -/
def rate : Fin 3 → ℝ := ![1, 4, 5]

/-- Generator of the process on the triangle: six ordered pairs (updating vertex, copied vertex). -/
noncomputable def gen (h : Fin 3 → Fin 3 → Fin 3 → ℝ) (a b c : Fin 3) : ℝ :=
  rate a / 2 * (h b b c - h a b c) + rate a / 2 * (h c b c - h a b c) +
  rate b / 2 * (h a a c - h a b c) + rate b / 2 * (h a c c - h a b c) +
  rate c / 2 * (h a b a - h a b c) + rate c / 2 * (h a b b - h a b c)

/-- `h` satisfies the first-step equations for the probability of an erroneous consensus. -/
structure IsErrorProbability (h : Fin 3 → Fin 3 → Fin 3 → ℝ) : Prop where
  step : ∀ a b c, gen h a b c = 0
  good : h 0 0 0 = 0
  bad₁ : h 1 1 1 = 1
  bad₂ : h 2 2 2 = 1

theorem error_eq {h : Fin 3 → Fin 3 → Fin 3 → ℝ} (H : IsErrorProbability h) :
    h 0 1 2 = 47 / 217 := by
  have e := H.step
  have g := H.good
  have b₁ := H.bad₁
  have b₂ := H.bad₂
  have r0 : rate 0 = 1 := rfl
  have r1 : rate 1 = 4 := rfl
  have r2 : rate 2 = 5 := rfl
  have e012 := e 0 1 2
  have p1 := e 0 1 1; have p2 := e 1 0 1; have p3 := e 1 1 0
  have p4 := e 1 0 0; have p5 := e 0 1 0; have p6 := e 0 0 1
  have q1 := e 0 2 2; have q2 := e 2 0 2; have q3 := e 2 2 0
  have q4 := e 2 0 0; have q5 := e 0 2 0; have q6 := e 0 0 2
  have s1 := e 1 2 2; have s2 := e 2 1 2; have s3 := e 2 2 1
  have s4 := e 2 1 1; have s5 := e 1 2 1; have s6 := e 1 1 2
  simp only [gen, r0, r1, r2] at e012 p1 p2 p3 p4 p5 p6 q1 q2 q3 q4 q5 q6 s1 s2 s3 s4 s5 s6
  linarith

theorem bound_eq :
    ((4 : ℝ) ^ ((1 : ℝ) / (1 + 1) * 3) - 1) / ((4 : ℝ) ^ (3 : ℝ) - 1) = 1 / 9 := by
  have h1 : (4 : ℝ) ^ ((1 : ℝ) / (1 + 1) * 3) = 8 := by
    rw [show (4 : ℝ) = 2 ^ (2 : ℝ) by norm_num, ← Real.rpow_mul (by norm_num)]
    norm_num
  have h2 : (4 : ℝ) ^ (3 : ℝ) = 64 := by norm_num
  rw [h1, h2]; norm_num

/-- The value at a configuration with `i` vertices at option `0` and `j` at option `1`. -/
noncomputable def value : ℕ → ℕ → ℝ
  | 0, _ => 1
  | 1, 0 => 6 / 31
  | 1, 1 => 47 / 217
  | 1, _ => 5 / 21
  | 2, 0 => 1 / 31
  | 2, _ => 1 / 21
  | _, _ => 0

/-- Number of vertices of a configuration holding option `x`. -/
def count (x a b c : Fin 3) : ℕ :=
  (if a = x then 1 else 0) + (if b = x then 1 else 0) + (if c = x then 1 else 0)

/-- The first-step equations have a solution, so the statements here are not vacuous. -/
theorem exists_solution : ∃ h, IsErrorProbability h := by
  refine ⟨fun a b c => value (count 0 a b c) (count 1 a b c), ?_, ?_, ?_, ?_⟩
  · intro a b c
    fin_cases a <;> fin_cases b <;> fin_cases c <;>
      simp [gen, rate, value, count] <;> norm_num
  all_goals simp [value, count]

/-- The conjectured upper bound fails on the triangle. -/
theorem conjecture_fails {h : Fin 3 → Fin 3 → Fin 3 → ℝ} (H : IsErrorProbability h) :
    ((4 : ℝ) ^ ((1 : ℝ) / (1 + 1) * 3) - 1) / ((4 : ℝ) ^ (3 : ℝ) - 1) < h 0 1 2 := by
  rw [bound_eq, error_eq H]; norm_num

end WeightedVoter

#print axioms WeightedVoter.conjecture_fails
#print axioms WeightedVoter.exists_solution
