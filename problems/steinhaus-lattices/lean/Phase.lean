import Plancherel
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds

noncomputable section
open MeasureTheory FourierTransform SchwartzMap Real Filter Topology Set
open scoped RealInnerProductSpace Real FourierTransform ENNReal

namespace SteinhausLattice
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
   [MeasurableSpace E] [BorelSpace E]

/-- On the short arc, doubling the phase increases squared distance to one
by at least a factor of three. -/
lemma phase_low {t : ℝ} (ht : |t| ≤ 1 / 64) :
    3 * ‖(𝐞 t : ℂ) - 1‖ ^ 2 ≤ ‖(𝐞 (t + t) : ℂ) - 1‖ ^ 2 := by
  have hs : ‖(𝐞 t : ℂ) - 1‖ ≤ 1 / 4 := by
    rw [Real.fourierChar_apply, mul_comm _ Complex.I]
    refine le_trans Real.norm_exp_I_mul_ofReal_sub_one_le ?_
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (by positivity : 0 < 2 * Real.pi)]
    nlinarith only [Real.pi_lt_four, ht, abs_nonneg t]
  let z := (𝐞 t : ℂ)
  have hl : 7 / 4 ≤ ‖z + 1‖ := by
    have hh := norm_sub_le (z + 1) (z - 1)
    rw [show z + 1 - (z - 1) = (2 : ℂ) by ring] at hh
    norm_num at hh
    change ‖z - 1‖ ≤ 1 / 4 at hs
    linarith
  rw [AddChar.map_add_eq_mul, Circle.coe_mul]
  change 3 * ‖z - 1‖ ^ 2 ≤ ‖z * z - 1‖ ^ 2
  rw [show z * z - 1 = (z + 1) * (z - 1) by ring, norm_mul, mul_pow]
  exact mul_le_mul_of_nonneg_right (by nlinarith) (sq_nonneg _)

def diff (f : E → ℂ) (u x : E) := f (x + u) - f x

lemma diff_fourier {f : E → ℂ} (hf : Integrable f) (u ξ : E) :
    𝓕 (diff f u) ξ = ((𝐞 ⟪u, ξ⟫ : ℂ) - 1) * 𝓕 f ξ := by
  have ha : 𝓕 (fun x => f (x + u)) ξ = (𝐞 ⟪u, ξ⟫ : ℂ) * 𝓕 f ξ :=
    congrFun (VectorFourier.fourierIntegral_comp_add_right 𝐞 volume (innerₗ E) f u) ξ
  rw [sub_mul, one_mul, ← ha]
  simp only [Real.fourier_eq, diff, smul_sub]
  rw [integral_sub ((Real.fourierIntegral_convergent_iff ξ).mpr (hf.comp_add_right u))
    ((Real.fourierIntegral_convergent_iff ξ).mpr hf)]

def high (f : E → ℂ) (R : ℝ) : E → ℝ :=
  {ξ | R < ‖ξ‖}.indicator (fun ξ => ‖𝓕 f ξ‖ ^ 2)

lemma diff_estimate {f : E → ℂ} (hf : Integrable f) (u ξ : E) {R : ℝ}
    (hu : ‖u‖ * R ≤ 1 / 64) :
    3 * ‖𝓕 (diff f u) ξ‖ ^ 2 ≤
      ‖𝓕 (diff f (u+u)) ξ‖ ^ 2 + 12 * high f R ξ := by
  by_cases h : R < ‖ξ‖
  · rw [high, indicator_of_mem (show ξ ∈ {x | R < ‖x‖} from h)]
    apply le_trans _ (le_add_of_nonneg_left (sq_nonneg _))
    rw [diff_fourier hf, norm_mul, mul_pow, ← mul_assoc]
    have h₂ := norm_sub_le (𝐞 ⟪u, ξ⟫ : ℂ) 1
    rw [Circle.norm_coe, norm_one] at h₂
    have h₃ := pow_le_pow_left₀ (norm_nonneg _) h₂ 2
    exact mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg _)
  · rw [high, indicator_of_notMem (show ξ ∉ {x | R < ‖x‖} from h), mul_zero, add_zero,
        diff_fourier hf, diff_fourier hf, inner_add_left, norm_mul, norm_mul, mul_pow,
        mul_pow, ← mul_assoc]
    apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    apply phase_low
    exact (abs_real_inner_le_norm _ _).trans
      ((mul_le_mul_of_nonneg_left (not_lt.mp h) (norm_nonneg _)).trans hu)

def energy (f : E → ℂ) (N : ℝ) : ℝ := ∫ ξ in {ξ | N < ‖ξ‖}, ‖𝓕 f ξ‖ ^ 2

def delta (f : E → ℂ) (u : E) : ℝ := ∫ x, ‖diff f u x‖ ^ 2

lemma diff_int {f : E → ℂ} (hf : Integrable f) (u : E) :
    Integrable (diff f u) := (hf.comp_add_right u).sub hf

lemma diff_mem {f : E → ℂ} (h₂ : MemLp f 2) (u : E) :
    MemLp (diff f u) 2 :=
  (h₂.comp_measurePreserving (measurePreserving_add_right volume u)).sub h₂

lemma energy_step {f : E → ℂ} (hf : Integrable f) (h₂ : MemLp f 2) {u : E} {R : ℝ}
    (hu : ‖u‖ * R ≤ 1 / 64) :
    3 * delta f u ≤ delta f (u + u) + 12 * energy f R := by
  have hfi (v : E) := integrable_fourier_square (diff_int hf v) (diff_mem h₂ v)
  have hs : MeasurableSet {ξ : E | R < ‖ξ‖} := measurableSet_lt measurable_const measurable_norm
  have hh : Integrable (high f R) := (integrable_fourier_square hf h₂).indicator hs
  have hi := integral_mono ((hfi u).const_mul 3) ((hfi (u+u)).add (hh.const_mul 12))
    (fun ξ => diff_estimate hf u ξ hu)
  simp only [Pi.add_apply] at hi
  rw [integral_add (hfi (u+u)) (hh.const_mul 12), integral_const_mul, integral_const_mul,
    integral_fourier_square (diff_int hf u) (diff_mem h₂ u),
    integral_fourier_square (diff_int hf (u+u)) (diff_mem h₂ (u+u)), high, integral_indicator hs] at hi
  exact hi

#print axioms energy_step
end SteinhausLattice
