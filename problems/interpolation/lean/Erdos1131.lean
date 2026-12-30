/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
Definitions Admissible, functional, values, M, and the form of the question
adapted from google-deepmind/formal-conjectures, file
FormalConjectures/ErdosProblems/1131.lean. Modified to use local imports,
to omit the separate asymptotic problem, and to give a value rule and proof.
New proofs and answer for the exact problem by Zachary J. Lewis with
OpenAI Codex. The adapted statement is covered by LICENSE.txt.
-/

import Minimum1131

noncomputable section
open Nodes1131
namespace Erdos1131

/-- An injective tuple of interpolation nodes in $[-1,1]$. -/
def Admissible {n : ℕ} (x : Fin n ↪ ℝ) : Prop :=
  ∀ k, x k ∈ Set.Icc (-1 : ℝ) 1

/-- The integral of the sum of the squared Lagrange basis polynomials. -/
noncomputable def functional {n : ℕ} (x : Fin n ↪ ℝ) : ℝ :=
  ∫ t in (-1 : ℝ)..1,
    ∑ k : Fin n,
      ((Lagrange.basis Finset.univ (x : Fin n → ℝ) k).eval t) ^ 2

/-- The values of `functional` attained by admissible $n$-tuples. -/
def values (n : ℕ) : Set ℝ :=
  {y | ∃ x : Fin n ↪ ℝ, Admissible x ∧ functional x = y}

/-- The infimum of `functional` over admissible $n$-tuples. -/
noncomputable def M (n : ℕ) : ℝ :=
  sInf (values n)

/-- The unique ordered solution to a system of rational equations. -/
def nodes (n : ℕ) : Fin (n+2) → ℝ := (unique_balanced n).choose

theorem nodes_spec (n : ℕ) : Balanced (nodes n) := (unique_balanced n).choose_spec.1

/-- No optimization, integrals or differentiation in the answer.
For n ≥ 2 evaluate a finite rational expression at the unique ordered root. -/
def erdos_1131.parts.i.answer : ℕ → ℝ
  | 0 => 0
  | 1 => 2
  | n + 2 => rationalValue (nodes n)

theorem value_eq {n : ℕ} (x : Fin n ↪ ℝ) :
    functional x = integralSum (x : Fin n → ℝ) := lagrange_integral_eq_integralSum _

theorem from_least {n : ℕ} {t : ℝ} (x : Fin n ↪ ℝ) (hx : Admissible x)
    (he : functional x = t) (hm : ∀ y : Fin n ↪ ℝ, Admissible y → t ≤ functional y) :
    M n = t := by
  apply IsLeast.csInf_eq
  refine ⟨⟨x, hx, he⟩, ?_⟩
  rintro _ ⟨y, hy, rfl⟩
  exact hm y hy

theorem zero_value : M 0 = 0 := by
  let w : Fin 0 ↪ ℝ := ⟨fun _ => 0, fun _ _ _ => Subsingleton.elim _ _⟩
  have e (x : Fin 0 ↪ ℝ) : functional x = 0 := by
    simp [value_eq, integralSum_eq_objective, objective]
  exact from_least w (by intro i; exact Fin.elim0 i) (e w) (fun y _ => (e y).symm.le)

theorem one_value : M 1 = 2 := by
  let w : Fin 1 ↪ ℝ := ⟨fun _ => 0, fun _ _ _ => Subsingleton.elim _ _⟩
  have e (x : Fin 1 ↪ ℝ) : functional x = 2 := by
    rw [value_eq]
    simp [integralSum, cardPoly, omitP]
    norm_num
  exact from_least w (by intro i; change (0 : ℝ) ∈ Set.Icc (-1) 1; norm_num)
    (e w) (fun y _ => (e y).symm.le)

theorem exact_answer (n : ℕ) :
    erdos_1131.parts.i.answer (n+2) = integralSum (nodes n) := by
  rw [erdos_1131.parts.i.answer, rationalValue_eq, integralSum_eq_objective]

theorem minimizing_permutations (n : ℕ) (y : Fin (n+2) ↪ ℝ) (hy : Admissible y) :
    erdos_1131.parts.i.answer (n+2) ≤ functional y ∧
      (functional y = erdos_1131.parts.i.answer (n+2) ↔
        ∃ σ : Equiv.Perm (Fin (n+2)), (y : Fin (n+2) → ℝ) = nodes n ∘ σ) := by
  rw [exact_answer, value_eq]
  exact (nodes_spec n).optimal y y.injective hy


/-- The exact part of Erdős problem 1131, including the empty and singleton conventions. -/
theorem erdos_1131.parts.i (n : ℕ) : M n = erdos_1131.parts.i.answer n := by
  match n with
  | 0 => exact zero_value
  | 1 => exact one_value
  | n+2 =>
    let w : Fin (n+2) ↪ ℝ := ⟨nodes n, (nodes_spec n).1.injective⟩
    apply from_least w (nodes_spec n).inside
    · rw [value_eq, exact_answer]
      rfl
    · exact fun y hy => (minimizing_permutations n y hy).1

/-- Exactly one increasing minimizer of the Lagrange integral for each n + 2. -/
theorem erdos_1131.unique (n : ℕ) :
    ∃! x : Fin (n+2) ↪ ℝ, Admissible x ∧ StrictMono x ∧ functional x = M (n+2) := by
  let w : Fin (n+2) ↪ ℝ := ⟨nodes n, (nodes_spec n).1.injective⟩
  have he : M (n+2) = integralSum (nodes n) := (erdos_1131.parts.i _).trans (exact_answer n)
  refine ⟨w, ⟨(nodes_spec n).inside, (nodes_spec n).1, (value_eq w).trans he.symm⟩, ?_⟩
  rintro y ⟨hy, hm, h⟩
  have eq := ((nodes_spec n).ordered y hm hy).2 ((value_eq y).symm.trans (h.trans he))
  exact Function.Embedding.ext fun i => congrFun eq i

theorem erdos_1131.symmetry (n : ℕ) (i : Fin (n+2)) :
    nodes n i = -nodes n i.rev := (nodes_spec n).symmetry i

#print axioms erdos_1131.parts.i
#print axioms erdos_1131.unique
#print axioms erdos_1131.symmetry
#print axioms minimizing_permutations
#print axioms Nodes1131.unique_balanced
#print axioms Nodes1131.critical_pos

end Erdos1131
