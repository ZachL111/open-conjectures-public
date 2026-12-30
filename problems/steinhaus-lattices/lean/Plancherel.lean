import Mathlib.Analysis.Fourier.LpSpace
import Mathlib.Analysis.Fourier.RiemannLebesgueLemma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FunProp

/-!
The ordinary integral formula for the Fourier transform agrees almost everywhere with
the Hilbert space Fourier transform on integrable, square-integrable functions. We pass
through Schwartz tests and tempered distributions to avoid assuming this identification.
-/
noncomputable section
open MeasureTheory FourierTransform SchwartzMap Real Filter Topology Set
open scoped RealInnerProductSpace Real FourierTransform ENNReal

namespace SteinhausLattice
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
   [MeasurableSpace E] [BorelSpace E]

lemma transform_eq_ae {f : E → ℂ} (hf : Integrable f) (h₂ : MemLp f 2) :
    𝓕 f =ᵐ[volume] (𝓕 h₂.toLp : Lp (α := E) ℂ 2 volume) := by
  have hcon : Continuous (𝓕 f) :=
    VectorFourier.fourierIntegral_continuous (L := innerₗ E) Real.continuous_fourierChar
      continuous_inner hf
  apply ae_eq_of_integral_contDiff_smul_eq hcon.locallyIntegrable
    ((Lp.memLp _).locallyIntegrable (by norm_num))
  intro g hdiff hsupp
  have hs : HasCompactSupport (Complex.ofRealCLM ∘ g) := hsupp.comp_left rfl
  have hd := Complex.ofRealCLM.contDiff.comp hdiff
  let ψ := hs.toSchwartzMap hd
  have hflip : ∫ ξ, 𝓕 f ξ • ψ ξ = ∫ x, f x • 𝓕 ψ x := by
    simpa using! VectorFourier.integral_fourierIntegral_smul_eq_flip (L := innerₗ E)
      Real.continuous_fourierChar continuous_inner hf ψ.integrable
  calc
    _ = ∫ ξ, 𝓕 f ξ • ψ ξ := by
      apply integral_congr_ae
      filter_upwards with x
      change g x • 𝓕 f x = 𝓕 f x • (↑(g x) : ℂ)
      simp only [smul_eq_mul, mul_comm, Complex.real_smul]
    _ = ∫ x, f x • 𝓕 ψ x := hflip
    _ = 𝓕 (h₂.toLp : 𝓢'(E, ℂ)) ψ := by
      rw [TemperedDistribution.fourier_apply, Lp.toTemperedDistribution_apply]
      apply integral_congr_ae
      filter_upwards [h₂.coeFn_toLp] with x hx
      rw [hx, smul_eq_mul, smul_eq_mul, mul_comm]
    _ = _ := by rw [Lp.fourier_toTemperedDistribution_eq]; simp [ψ]

lemma lp_norm_sq (f : Lp (α := E) ℂ 2 volume) :
    (∫ x, ‖f x‖ ^ 2) = ‖f‖ ^ 2 := by
  apply Complex.ofReal_injective
  rw [← integral_complex_ofReal]
  have h := L2.inner_def (𝕜 := ℂ) f f
  simp only [inner_self_eq_norm_sq_to_K, RCLike.ofReal_eq_complex_ofReal] at h
  simpa only [Complex.ofReal_pow] using h.symm

lemma integrable_fourier_square {f : E → ℂ} (hf : Integrable f) (h₂ : MemLp f 2) :
    Integrable fun ξ => ‖𝓕 f ξ‖ ^ 2 := by
  have ht : MemLp (𝓕 f) 2 := (Lp.memLp _).ae_eq (transform_eq_ae hf h₂).symm
  exact (memLp_two_iff_integrable_sq_norm ht.1).mp ht

theorem integral_fourier_square {f : E → ℂ} (hf : Integrable f) (h₂ : MemLp f 2) :
    ∫ ξ, ‖𝓕 f ξ‖ ^ 2 = ∫ x, ‖f x‖ ^ 2 := by
  calc
    _ = ∫ ξ, ‖(𝓕 h₂.toLp : Lp (α := E) ℂ 2 volume) ξ‖ ^ 2 := by
      apply integral_congr_ae
      filter_upwards [transform_eq_ae hf h₂] with ξ ht
      rw [ht]
    _ = ∫ x, ‖h₂.toLp f x‖ ^ 2 := by rw [lp_norm_sq, lp_norm_sq, Lp.norm_fourier_eq]
    _ = _ := by
      apply integral_congr_ae
      filter_upwards [h₂.coeFn_toLp] with x hx
      rw [hx]

#print axioms integral_fourier_square
end SteinhausLattice
