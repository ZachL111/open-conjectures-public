import Phase

noncomputable section
open MeasureTheory FourierTransform SchwartzMap Real Filter Topology Set
open scoped RealInnerProductSpace Real FourierTransform ENNReal

namespace SteinhausLattice
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
   [MeasurableSpace E] [BorelSpace E]

/-- The characteristic function with complex values. -/
def ind (S : Set E) : E → ℂ := S.indicator fun _ => 1

structure Genuine (S : Set E) : Prop where
  measurable : MeasurableSet S
  positive : 0 < volume S
  proper : volume S < volume (univ : Set E)

variable {S : Set E}

lemma Genuine.finite (H : Genuine S) : volume S < ∞ := H.proper.trans_le le_top

lemma Genuine.int (H : Genuine S) : Integrable (ind S) :=
  (integrable_indicator_iff H.measurable).2
    (integrableOn_const H.finite.ne)

lemma Genuine.mem (H : Genuine S) : MemLp (ind S) 2 :=
  memLp_indicator_const 2 H.measurable 1 (Or.inr H.finite.ne)

lemma delta_L1 (S : Set E) (u : E) : delta (ind S) u = ∫ x, ‖diff (ind S) u x‖ := by
  apply integral_congr_ae
  filter_upwards with x
  by_cases ha : x + u ∈ S <;> by_cases hb : x ∈ S <;>
    simp [diff, ind, ha, hb]

lemma delta_pos (S : Set E) (u : E) : 0 ≤ delta (ind S) u :=
  integral_nonneg fun _ => sq_nonneg _

lemma Genuine.subadd (H : Genuine S) (u v : E) :
    delta (ind S) (u + v) ≤ delta (ind S) u + delta (ind S) v := by
  rw [delta_L1, delta_L1, delta_L1, ← integral_add_right_eq_self (fun x => ‖diff (ind S) v x‖) u]
  have h₁ := (diff_int H.int u).norm
  have h₂ := (diff_int H.int v).norm.comp_add_right u
  rw [← integral_add h₁ h₂]
  apply integral_mono (diff_int H.int _).norm (h₁.add h₂)
  intro x
  simp only [diff, Pi.add_apply, ← add_assoc]
  simpa only [sub_add_sub_cancel, add_comm (‖ind S (x + u + v) - ind S (x + u)‖)]
    using norm_add_le (ind S (x + u + v) - ind S (x + u)) (ind S (x + u) - ind S x)

/-- Pointwise translation loss of an indicator is bounded by the far Fourier tail. -/
theorem Genuine.translation (H : Genuine S) {u : E} {N : ℝ}
    (hu : ‖u‖ * N ≤ 1 / 64) :
    delta (ind S) u ≤ 12 * energy (ind S) N := by
  linarith only [energy_step H.int H.mem hu, H.subadd u u]

lemma Genuine.nsmul (H : Genuine S) (u : E) (n : ℕ) :
    delta (ind S) (n • u) ≤ n * delta (ind S) u := by
  induction n with
  | zero => simp [delta, diff]
  | succ n ih =>
    rw [succ_nsmul, Nat.cast_succ, add_mul, one_mul]
    exact (H.subadd _ _).trans (add_le_add_left ih _)

lemma Genuine.displaced (H : Genuine S) : ∃ u, 0 < delta (ind S) u := by
  by_contra hn
  have hn' : ∀ᵐ u : E, ∀ᵐ x : E, ind S (x + u) = ind S x := by
    filter_upwards with u
    have h0 := le_antisymm (le_of_not_gt fun h => hn ⟨u, h⟩) (delta_pos S u)
    rw [delta_L1] at h0
    have ae := (integral_eq_zero_iff_of_nonneg (fun _ => norm_nonneg _)
      (diff_int H.int u).norm).mp h0
    filter_upwards [ae] with x hx
    exact sub_eq_zero.mp (norm_eq_zero.mp hx)
  have hm : Measurable (ind S) := measurable_const.indicator H.measurable
  have hflip : ∀ᵐ x : E, ∀ᵐ u : E, ind S (x + u) = ind S x :=
    (Measure.ae_ae_comm (p := fun u x => ind S (x+u) = ind S x)
      (measurableSet_eq_fun (hm.comp (measurable_snd.add measurable_fst))
        (hm.comp measurable_snd))).mp hn'
  apply H.proper.not_ge
  apply measure_mono_ae
  filter_upwards [hflip] with x hx
  intro _
  by_contra hx'
  have h0 : ∫ u, ind S (x+u) = 0 := by
    rw [integral_congr_ae hx]
    change x ∉ S at hx'
    simp [ind,hx']
  rw [integral_add_left_eq_self, ind, integral_indicator_const _ H.measurable] at h0
  exact (smul_ne_zero (ENNReal.toReal_pos H.positive.ne' H.finite.ne).ne'
    (one_ne_zero (α := ℂ))) h0

#print axioms Genuine.translation

lemma energy_nonneg (f : E → ℂ) (N : ℝ) : 0 ≤ energy f N :=
  integral_nonneg fun _ => sq_nonneg _

/-- A lower bound at every radius, with a positive constant depending only on the set. -/
theorem Genuine.reverse (H : Genuine S) :
    ∃ c : ℝ, 0 < c ∧ ∀ N : ℝ, 1 ≤ N → c ≤ N * energy (ind S) N := by
  obtain ⟨w, hw⟩ := H.displaced
  refine ⟨delta (ind S) w / (12 * (64 * ‖w‖ + 2)), by positivity, ?_⟩
  intro N hN
  have hp : 0 < N := by linarith
  let n : ℕ := ⌈64 * ‖w‖ * N⌉₊ + 1
  have hn : 0 < (n : ℝ) := by unfold n; positivity
  have hl : 64 * ‖w‖ * N ≤ (n : ℝ) := by
    unfold n
    rw [Nat.cast_add, Nat.cast_one]
    linarith [Nat.le_ceil (64 * ‖w‖ * N)]
  have hh : (n : ℝ) ≤ (64 * ‖w‖ + 2) * N := by
    unfold n
    rw [Nat.cast_add, Nat.cast_one]
    linarith [Nat.ceil_lt_add_one (show 0 ≤ 64 * ‖w‖ * N by positivity)]
  let v := (n : ℝ)⁻¹ • w
  have hnw : n • v = w := by
    rw [← Nat.cast_smul_eq_nsmul ℝ]
    exact smul_inv_smul₀ hn.ne' w
  have hv : ‖v‖ * N ≤ 1 / 64 := by
    rw [show v = (n : ℝ)⁻¹ • w from rfl, norm_smul, Real.norm_of_nonneg (by positivity : 0 ≤ (n : ℝ)⁻¹),
      mul_assoc, inv_mul_le_iff₀ hn]
    linarith

  have hs := H.nsmul v n
  rw [hnw] at hs
  apply (div_le_iff₀ (by positivity : 0 < 12 * (64 * ‖w‖ + 2))).mpr
  calc
    _ ≤ n * delta (ind S) v := hs
    _ ≤ ((64 * ‖w‖ + 2) * N) * (12 * energy (ind S) N) :=
      mul_le_mul hh (H.translation hv) (delta_pos _ _) (by positivity)
    _ = _ := by ring

#print axioms Genuine.reverse
end SteinhausLattice
