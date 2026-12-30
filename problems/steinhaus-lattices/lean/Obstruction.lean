import Indicator
import Decay

/-!
The analytical assumptions are the sampling inequality and the estimate obtained
by testing the positive sphere sum. Both are stated here in terms of actual sets,
ordinary Fourier integrals and translation differences. They are proved on paper.
The theorem below deduces their incompatibility for a nontrivial indicator.
-/

noncomputable section
open MeasureTheory FourierTransform SchwartzMap Real Filter Topology Set
open scoped RealInnerProductSpace Real FourierTransform ENNReal

namespace SteinhausLattice
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
   [MeasurableSpace E] [BorelSpace E]

/-- Measure strictly outside the radius. -/
def mass (S : Set E) (R : ℝ) := volume.real (S ∩ {x | R < ‖x‖})

/-- Sampling on the dual lattice, in logarithmic radius x. -/
def Sampling (S : Set E) : Prop := ∃ A : ℝ, 0 < A ∧ ∀ᶠ x : ℝ in atTop,
  energy (ind S) (exp x) ≤ A * (mass S (exp (0.45*x)) + exp (-10*x))

/-- Consequence of the physical-space pairing with the smoothed indicator.
The bound may use any upper bound D for translations on the stated ball. -/
def Pairing (S : Set E) : Prop := ∃ B : ℝ, 0 < B ∧ ∀ᶠ y : ℝ in atTop,
  ∀ D : ℝ, 0 ≤ D → (∀ u : E, ‖u‖ ≤ exp (-y) → delta (ind S) u ≤ D) →
    mass S (exp y) ≤ B * (exp (-y) + D) ^ (2.5 : ℝ)

variable {S : Set E}

lemma Genuine.decay (H : Genuine S) :
    Tendsto (fun x : ℝ => energy (ind S) (exp x)) atTop (𝓝 0) := by
  let U : ℝ → Set E := fun x => {ξ | exp x < ‖ξ‖}
  have hu : Antitone U := fun _ _ h _ hξ => lt_of_le_of_lt (Real.exp_le_exp.mpr h) hξ
  have hi : (⋂ x, U x) = ∅ := by
    refine eq_empty_of_forall_notMem ?_
    intro ξ hξ
    obtain ⟨x, hx⟩ := (Real.tendsto_exp_atTop.eventually (eventually_ge_atTop ‖ξ‖)).exists
    exact hx.not_gt (mem_iInter.mp hξ x)
  have hl := tendsto_setIntegral_of_antitone
    (fun x => measurableSet_lt (measurable_const (a := exp x)) measurable_norm)
    hu ⟨0, (integrable_fourier_square H.int H.mem).integrableOn⟩
  rw [hi, setIntegral_empty] at hl
  exact hl

lemma Genuine.bottom (H : Genuine S) : ∃ c : ℝ, 0 < c ∧
    ∀ x : ℝ, 0 ≤ x → c ≤ exp x * energy (ind S) (exp x) := by
  obtain ⟨c,hc,h⟩ := H.reverse
  exact ⟨c,hc,fun x hx => h _ (Real.one_le_exp hx)⟩

lemma shutoff : ∀ᶠ x : ℝ in atTop, exp (-(0.45*x)) * exp (0.42*x) ≤ 1 / 64 := by
  filter_upwards [eventually_ge_atTop (Real.log 64 / 0.03)] with x hx
  rw [← Real.exp_add, one_div, ← Real.exp_log (by norm_num : (0:ℝ) < 64),
      ← Real.exp_neg, Real.exp_le_exp]
  linarith only [(div_le_iff₀ (by norm_num : (0:ℝ) < 0.03)).mp hx]

theorem obstruction (H : Genuine S) (hs : Sampling S) (hp : Pairing S) : False := by
  obtain ⟨A,hA,ha⟩ := hs
  obtain ⟨B,hB,hb⟩ := hp
  obtain ⟨c, hc, hl⟩ := H.bottom
  let C := A * (B * (c⁻¹ + 12) ^ (2.5 : ℝ) + (c⁻¹) ^ (2.5 : ℝ))
  have hC : 0 < C := by unfold C; positivity
  apply incompatible _ H.decay H.bottom (p := 2.5) (q := 0.42)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hC
  have hz : Tendsto (fun x : ℝ => 0.45 * x) atTop atTop :=
    tendsto_id.const_mul_atTop (by norm_num : (0:ℝ) < 0.45)
  filter_upwards [ha, hz.eventually hb, shutoff, eventually_ge_atTop 0] with x hax hbx hsx hx
  let T := energy (ind S) (exp (0.42*x))
  have ht : 0 ≤ T := energy_nonneg _ _
  have hcut : exp (-(0.42*x)) ≤ c⁻¹ * T := by
    rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos _), mul_assoc, le_inv_mul_iff₀ hc,
      mul_one, mul_comm T]
    exact hl _ (by positivity)

  have hmass : mass S (exp (0.45*x)) ≤ B * ((c⁻¹ + 12) * T) ^ (2.5 : ℝ) := by
    have hsmall (u : E) (hu : ‖u‖ ≤ exp (-(0.45*x))) : delta (ind S) u ≤ 12 * T :=
      H.translation ((mul_le_mul_of_nonneg_right hu (exp_pos _).le).trans hsx)
    refine (hbx _ (by positivity) hsmall).trans (mul_le_mul_of_nonneg_left ?_ hB.le)
    apply Real.rpow_le_rpow (by positivity) _ (by norm_num)
    rw [add_mul]
    exact add_le_add_left ((Real.exp_le_exp.mpr (by linarith)).trans hcut) _
  have herr : exp (-10*x) ≤ (c⁻¹ * T) ^ (2.5 : ℝ) := by
    apply le_trans _ (Real.rpow_le_rpow (exp_pos _).le hcut (by norm_num : (0 : ℝ) ≤ 2.5))
    rw [exp_power, Real.exp_le_exp]
    linarith
  rw [Real.mul_rpow (by positivity) ht] at hmass herr
  refine hax.trans ((mul_le_mul_of_nonneg_left (add_le_add hmass herr) hA.le).trans ?_)
  change _ ≤ C * T ^ (2.5 : ℝ)
  unfold C
  exact le_of_eq (by ring)

#print axioms obstruction
end SteinhausLattice
