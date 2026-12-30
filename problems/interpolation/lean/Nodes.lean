import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/-! Basic notation for the interpolation criterion. Sums include the diagonal,
with the standard Lean convention that division by zero returns zero. -/
noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z] [DecidableEq Z]

def vel (x : ι → ℝ) (t : ℝ) (i : ι) : ℝ := 1 / (t - x i)
def mass (x : ι → ℝ) (t : ℝ) : ℝ := 1 / ∑ i, vel x t i ^ 2
def poly (x : ι → ℝ) (t : ℝ) : ℝ := ∏ i, (t - x i)
def omitP (x : ι → ℝ) (i : ι) (t : ℝ) : ℝ := ∏ j ∈ Finset.univ.erase i, (t - x j)
def cardPoly (x : ι → ℝ) (i : ι) (t : ℝ) : ℝ := omitP x i t / omitP x i (x i)
def nodeQ (x : ι → ℝ) (i : ι) : ℝ := 1 / omitP x i (x i) ^ 2
def invR (x : ι → ℝ) (t : ℝ) : ℝ := 1 / poly x t ^ 2
def gramQ (x : ι → ℝ) (t u : ℝ) : ℝ := ∑ i, nodeQ x i * vel x t i * vel x u i
def endD (l r t : ℝ) : ℝ := 1/(t-l) - 1/(t-r)

def kernelK (x : ι → ℝ) (z : Z → ℝ) (j k : Z) : ℝ :=
  mass x (z k) / (z j - z k)^2
def theta (x : ι → ℝ) (z : Z → ℝ) (j : Z) : ℝ :=
  mass x (z j) * ∑ k, 1 / (z j - z k)
def beta (x : ι → ℝ) (z : Z → ℝ) (j : Z) : ℝ :=
  1 / (Fintype.card ι : ℝ) + ∑ k, kernelK x z j k
def gfun (x : ι → ℝ) (t : ℝ) : ℝ := ∑ i, nodeQ x i * vel x t i
def ell (x b : ι → ℝ) (t : ℝ) : ℝ := ∑ i, vel x t i * b i
def medge (x b : ι → ℝ) (i j : ι) : ℝ := (b i - b j) / (x j - x i)
def mu (x b : ι → ℝ) (i : ι) : ℝ := ∑ j, medge x b i j

structure Frame (x : ι → ℝ) (z : Z → ℝ) (l r : ι) : Prop where
  card : Fintype.card ι = Fintype.card Z + 1
  nodes : Function.Injective x
  zeros : Function.Injective z
  sep : ∀ j i, z j ≠ x i
  ext : ∀ i, x l ≤ x i ∧ x i ≤ x r
  inside : ∀ j, x l < z j ∧ z j < x r
  crit : ∀ j, ∑ i, vel x (z j) i = 0

structure Expansions (x : ι → ℝ) (z : Z → ℝ) : Prop where
  th : ∀ j, theta x z j =
    (z j - (∑ i, x i) / (Fintype.card ι : ℝ)) / (Fintype.card ι : ℝ) -
    ∑ k, mass x (z k) / (z j - z k)
  be : ∀ j, beta x z j = (1 - mass x (z j) *
    ((∑ k, 1 / (z j - z k))^2 + ∑ k, 1 / (z j - z k)^2)) / 2
  gg : ∀ j, gfun x (z j) = theta x z j * invR x (z j) +
    ∑ k, mass x (z k) * invR x (z k) / (z j - z k)
  qq : ∀ j, gramQ x (z j) (z j) = (1-beta x z j) * invR x (z j) +
    ∑ k, kernelK x z j k * invR x (z k)
  p3 : ∀ j, theta x z j = -(mass x (z j))^2 * ∑ i, vel x (z j) i ^ 3
  p4 : ∀ j, beta x z j = mass x (z j)^2 * (∑ i, vel x (z j) i ^ 4) -
    mass x (z j)^3 * (∑ i, vel x (z j) i ^ 3)^2

def Second (x : ι → ℝ) (z : Z → ℝ) (l r : ι) (lam : Z → ℝ) (nu : ℝ) : Prop :=
  ∀ j, lam j * invR x (z j) / (Fintype.card ι : ℝ) +
    (∑ k, kernelK x z j k * (lam j + lam k) * (invR x (z j) - invR x (z k))) =
    nu * endD (x l) (x r) (z j)

def First (x : ι → ℝ) (z : Z → ℝ) (l r : ι) (b : ι → ℝ) (kap : ℝ) : Prop :=
  ∀ j, ell x b (z j) * gramQ x (z j) (z j) =
    (∑ i, nodeQ x i * mu x b i * vel x (z j) i ^ 2) +
    kap * endD (x l) (x r) (z j)

end Nodes1131
