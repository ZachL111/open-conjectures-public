import Moment
import Mathlib.MeasureTheory.Integral.Bochner.Set

/-!
Pass from the scalar argument to the actual second moment of any measurable radius
on a finite measure space. For the application take Lebesgue measure restricted to
the putative Steinhaus set and the Euclidean norm as the radius.
-/
open Real MeasureTheory Filter Topology Set
namespace Steinhaus

variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
  {r : Ω → ℝ}

noncomputable def tail (f : Ω → ℝ) (x : ℝ) : ℝ := μ.real {z | exp x < f z}

lemma tail_limit (hr : Measurable r) : Tendsto (tail μ r) atTop (𝓝 0) := by
  let s : ℝ → Set Ω := fun x => {z | exp x < r z}
  have ha : Antitone s := by
    intro x y hxy z hz
    exact lt_of_le_of_lt (Real.exp_le_exp.mpr hxy) hz
  have he : (⋂ x, s x) = ∅ := by
    refine eq_empty_of_forall_notMem ?_
    intro z hz
    obtain ⟨x, hx⟩ := (Real.tendsto_exp_atTop.eventually (eventually_ge_atTop (r z))).exists
    exact not_lt_of_ge hx (mem_iInter.mp hz x)
  have hμ := tendsto_measure_iInter_atTop (μ := μ)
    (s := s) (fun _ => (measurableSet_lt measurable_const hr).nullMeasurableSet)
    ha ⟨0, measure_ne_top μ _⟩
  rw [he, measure_empty] at hμ
  unfold tail
  simpa only [ENNReal.toReal_zero, Function.comp_def, s, measureReal_def]
    using (ENNReal.tendsto_toReal (by simp : (0 : ENNReal) ≠ ⊤)).comp hμ

private lemma square_on {s : Set Ω} (hr : Measurable r) (hn : ∀ z, 0 ≤ r z)
    (hs : MeasurableSet s) (C : ℝ) (hb : ∀ z ∈ s, r z ≤ C) :
    IntegrableOn (fun z => r z ^ 2) s μ := by
  refine IntegrableOn.of_bound (measure_lt_top μ s)
    (hr.pow_const (2 : ℕ)).aestronglyMeasurable (C ^ 2) ?_
  filter_upwards [ae_restrict_mem hs] with z hz
  rw [Real.norm_of_nonneg (sq_nonneg _)]
  exact pow_le_pow_left₀ (hn z) (hb z hz) _

theorem finite_second_moment (hr : Measurable r) (hn : ∀ z, 0 ≤ r z)
    (hi : Initial (tail μ r)) (href : Refined (tail μ r)) :
    Integrable (fun z => r z ^ 2) μ := by
  have hsum := (scalar_bootstrap (tail μ r) (fun _ => measureReal_nonneg)
    (tail_limit μ hr) hi href).2
  let S : ℕ → Set Ω := fun n => {z | 2 ^ n < r z} ∩ {z | r z ≤ 4 * 2 ^ n}
  have hSm (n : ℕ) : MeasurableSet (S n) :=
    (measurableSet_lt measurable_const hr).inter (measurableSet_le hr measurable_const)
  have hb (n : ℕ) : IntegrableOn (fun z => r z ^ 2) (S n) μ :=
    square_on μ hr hn (hSm n) (4 * 2 ^ n) (fun _ hz => hz.2)
  have hcomp (n : ℕ) :
      ∫ z in S n, ‖r z ^ 2‖ ∂μ ≤ 16 * (4 ^ n * tail μ r (n * log 2)) := by
    have hs : μ.real (S n) ≤ tail μ r (n * log 2) := by
      unfold tail
      rw [exp_nat_mul, exp_log (by norm_num)]
      exact measureReal_mono (fun _ hz => hz.1)
    calc
      _ ≤ ∫ _z in S n, ((4 : ℝ) * 2 ^ n) ^ 2 ∂μ := by
        apply setIntegral_mono_on (hb n).norm (integrable_const _).integrableOn (hSm n)
        intro z hz
        rw [Real.norm_of_nonneg (sq_nonneg _)]
        exact pow_le_pow_left₀ (hn z) hz.2 _
      _ = μ.real (S n) * ((4 : ℝ) * 2 ^ n) ^ 2 := setIntegral_const _
      _ ≤ tail μ r (n * log 2) * ((4 : ℝ) * 2 ^ n) ^ 2 :=
        mul_le_mul_of_nonneg_right hs (sq_nonneg _)
      _ = _ := by
        rw [mul_pow, ← pow_mul, Nat.mul_comm n 2, pow_mul, show (2 : ℝ) ^ 2 = 4 by norm_num]
        ring
  have hiu : IntegrableOn (fun z => r z ^ 2) (⋃ n, S n) μ :=
    integrableOn_iUnion_of_summable_integral_norm hb
      (Summable.of_nonneg_of_le (fun n => setIntegral_nonneg (hSm n)
        (fun z _ => norm_nonneg _)) hcomp (hsum.mul_left 16))
  have hl := square_on μ hr hn (s := {z | r z ≤ 2})
    (measurableSet_le hr measurable_const) 2 (fun _ hz => hz)
  apply integrableOn_univ.mp
  apply (integrableOn_union.mpr ⟨hl, hiu⟩).mono_set
  intro z _
  by_cases hz : r z ≤ 2
  · exact Or.inl hz
  right
  obtain ⟨n, hn₁, hn₂⟩ := exists_nat_pow_near (show 1 ≤ r z / 2 by linarith)
    (by norm_num : (1:ℝ) < 2)
  rw [pow_succ] at hn₂
  exact mem_iUnion.mpr ⟨n, (show 2 ^ n < r z by linarith),
    (show r z ≤ 4 * 2 ^ n by linarith)⟩

#print axioms finite_second_moment

end Steinhaus
