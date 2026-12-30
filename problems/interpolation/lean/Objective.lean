import Nodes
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

noncomputable section
namespace Nodes1131
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def momentB (x : ι → ℝ) (i : ι) : ℝ :=
  ∫ t in (-1 : ℝ)..1, poly x t * omitP x i t

def momentC (x : ι → ℝ) (i : ι) : ℝ :=
  ∫ t in (-1 : ℝ)..1, (omitP x i t)^2

def objective (x : ι → ℝ) : ℝ :=
  ∑ i, nodeQ x i * momentC x i

def integralSum (x : ι → ℝ) : ℝ :=
  ∫ t in (-1 : ℝ)..1, ∑ i, (cardPoly x i t)^2

def line (x u : ι → ℝ) (t : ℝ) : ι → ℝ := fun i => x i + t * u i

def extend {n : ℕ} (u : Fin n → ℝ) : Fin (n+2) → ℝ :=
  Fin.cons (-1 : ℝ) (Fin.snoc u (1 : ℝ))

def tangent {n : ℕ} (u : Fin n → ℝ) : Fin (n+2) → ℝ :=
  Fin.cons (0 : ℝ) (Fin.snoc u (0 : ℝ))

def chamber (n : ℕ) : Set (Fin n → ℝ) := {u | StrictMono (extend u)}

end Nodes1131
