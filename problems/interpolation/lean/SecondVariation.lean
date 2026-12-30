import Minimax
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Normed.Module.FiniteDimension
open Set Filter Topology Metric

/-!
The positive second variation test and the compact-sublevel principle.

The chain rule identifies the second derivative on each line with the
Hessian evaluated twice on its direction. Compactness of the unit sphere
makes strict positivity stable in an entire neighborhood. Strict
monotonicity on a line then proves the local minimum test.
-/
noncomputable section
namespace Nodes1131

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  {D : Set E} {f : E → ℝ} {x v : E} {t : ℝ}

/-- The derivative of the restriction to a line. -/
theorem hasDerivAt_restrict_line (ho : IsOpen D) (hf : ContDiffOn ℝ 1 f D)
    (ht : x + t • v ∈ D) :
    HasDerivAt (fun a : ℝ ↦ f (x + a • v)) (fderiv ℝ f (x + t • v) v) t :=
  (hf.differentiableOn_one.differentiableAt (ho.mem_nhds ht)).hasFDerivAt.comp_hasDerivAt
    t (hasDerivAt_line x v t)

/-- Differentiate the first variation along a line, keeping its direction fixed. -/
theorem hasDerivAt_first_variation (ho : IsOpen D) (hf : ContDiffOn ℝ 2 f D)
    (ht : x + t • v ∈ D) :
    HasDerivAt (fun a : ℝ ↦ fderiv ℝ f (x + a • v) v)
      (fderiv ℝ (fderiv ℝ f) (x + t • v) v v) t := by
  have h1 : ContDiffOn ℝ 1 (fderiv ℝ f) D := hf.fderiv_of_isOpen ho (by norm_num)
  have hd := h1.differentiableOn_one.differentiableAt (ho.mem_nhds ht)
  have h : HasDerivAt (fun a : ℝ ↦ fderiv ℝ f (x + a • v))
      (fderiv ℝ (fderiv ℝ f) (x + t • v) v) t :=
    hd.hasFDerivAt.comp_hasDerivAt t (hasDerivAt_line x v t)
  simpa using h.clm_apply (hasDerivAt_const t v)

/-- The chain rule for second variations in an open set. -/
theorem second_deriv_line (ho : IsOpen D) (hf : ContDiffOn ℝ 2 f D)
    (ht : x + t • v ∈ D) :
    deriv (deriv (fun a : ℝ ↦ f (x + a • v))) t =
      fderiv ℝ (fderiv ℝ f) (x + t • v) v v := by
  have h1 : ContDiffOn ℝ 1 f D := hf.of_le (by norm_num)
  refine HasDerivAt.deriv ((hasDerivAt_first_variation ho hf ht).congr_of_eventuallyEq ?_)
  have hn := (hasDerivAt_line x v t).continuousAt.preimage_mem_nhds (ho.mem_nhds ht)
  filter_upwards [hn] with a ha
  exact (hasDerivAt_restrict_line ho h1 (x := x) (v := v) (t := a) ha).deriv

/-- The ordinary second derivative at zero equals the diagonal Hessian. -/
theorem second_deriv_line_zero (ho : IsOpen D) (hf : ContDiffOn ℝ 2 f D)
    (hx : x ∈ D) (v : E) :
    deriv (deriv (fun a : ℝ ↦ f (x + a • v))) 0 = fderiv ℝ (fderiv ℝ f) x v v := by
  simpa using second_deriv_line ho hf (show x + (0 : ℝ) • v ∈ D by simpa using hx)


private theorem hessian_positive_from_sphere
    (h : ∀ v ∈ sphere (0 : E) 1, 0 < fderiv ℝ (fderiv ℝ f) x v v)
    (v : E) (hv : v ≠ 0) :
    0 < fderiv ℝ (fderiv ℝ f) x v v := by
  have hp : 0 < ‖v‖ := norm_pos_iff.mpr hv
  have hs : ‖v‖⁻¹ • v ∈ sphere (0 : E) 1 := by
    rw [mem_sphere, dist_zero_right, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hp)]
    exact inv_mul_cancel₀ hp.ne'
  have hh := h _ hs
  rw [map_smul, map_smul, smul_apply, smul_eq_mul, smul_eq_mul] at hh
  by_contra! hnon
  exact hh.not_ge (mul_nonpos_of_nonneg_of_nonpos (inv_pos.mpr hp).le
    (mul_nonpos_of_nonneg_of_nonpos (inv_pos.mpr hp).le hnon))

variable [FiniteDimensional ℝ E]

/-- Positive definiteness persists on a neighborhood in finite dimensions. -/
theorem eventually_hessian_pos (ho : IsOpen D) (hf : ContDiffOn ℝ 2 f D)
    (hx : x ∈ D) (h : ∀ v : E, v ≠ 0 → 0 < fderiv ℝ (fderiv ℝ f) x v v) :
    ∀ᶠ y in 𝓝 x, y ∈ D ∧ ∀ v : E, v ≠ 0 → 0 < fderiv ℝ (fderiv ℝ f) y v v := by
  let := FiniteDimensional.proper_real E
  let W := {p : E × E | p.1 ∈ D ∧ 0 < fderiv ℝ (fderiv ℝ f) p.1 p.2 p.2}
  have hw : IsOpen W := by
    rw [isOpen_iff_mem_nhds]
    intro p hp
    have h1 : ContDiffOn ℝ 1 (fderiv ℝ f) D := hf.fderiv_of_isOpen ho (by norm_num)
    have h2 := (h1.continuousOn_fderiv_of_isOpen ho le_rfl).continuousAt
      (ho.mem_nhds hp.1)
    have h3 : ContinuousAt (fun q : E × E ↦ fderiv ℝ (fderiv ℝ f) q.1 q.2 q.2) p :=
      ((h2.comp continuous_fst.continuousAt).clm_apply
        continuous_snd.continuousAt).clm_apply continuous_snd.continuousAt
    exact inter_mem (continuous_fst.continuousAt.preimage_mem_nhds (ho.mem_nhds hp.1))
      (continuousAt_const.eventually_lt h3 hp.2)
  have hp : ({x} : Set E) ×ˢ sphere (0 : E) 1 ⊆ W := by
    rintro ⟨y, v⟩ ⟨hy, hv⟩
    change y = x at hy
    subst y
    have hv' : v ≠ 0 := by
      intro hv0
      simpa [hv0] using (show v ∈ sphere (0 : E) 1 from hv)
    exact ⟨hx, h v hv'⟩
  obtain ⟨U, V, hU, _, hu, hv, hsub⟩ := generalized_tube_lemma
    isCompact_singleton (isCompact_sphere _ _) hw hp
  filter_upwards [ho.mem_nhds hx, hU.mem_nhds (hu (mem_singleton x))] with y hy hy'
  exact ⟨hy, hessian_positive_from_sphere (fun v hvs ↦
    (@hsub (y,v) ⟨hy', hv hvs⟩).2)⟩


/-- A stationary point with positive diagonal Hessian is a strict local minimum. -/
theorem strict_minimum_of_hessian_pos (ho : IsOpen D) (hf : ContDiffOn ℝ 2 f D)
    (hx : x ∈ D) (hstationary : fderiv ℝ f x = 0)
    (h : ∀ v : E, v ≠ 0 → 0 < fderiv ℝ (fderiv ℝ f) x v v) :
    ∀ᶠ y in 𝓝[≠] x, f x < f y := by
  obtain ⟨r, hr, hsub⟩ := Metric.mem_nhds_iff.mp (eventually_hessian_pos ho hf hx h)
  rw [eventually_nhdsWithin_iff]
  filter_upwards [ball_mem_nhds x hr] with y hy hne
  let v := y - x
  let g := fun t : ℝ ↦ fderiv ℝ f (x + t • v) v
  let I := Icc (0 : ℝ) 1
  have hv : v ≠ 0 := sub_ne_zero.mpr hne
  have hxy : ∀ t ∈ I, x + t • v ∈ D ∧ 0 < fderiv ℝ (fderiv ℝ f) (x + t • v) v v := by
    intro t ht
    have hz := hsub ((convex_ball _ _).add_smul_sub_mem (mem_ball_self hr) hy ht)
    exact ⟨hz.1, hz.2 v hv⟩
  have h1 : ContDiffOn ℝ 1 f D := hf.of_le (by norm_num)
  have hg : StrictMonoOn g I := by
    refine strictMonoOn_of_deriv_pos (convex_Icc _ _) ?_ ?_
    · intro t ht
      exact (hasDerivAt_first_variation ho hf (hxy t ht).1).continuousAt.continuousWithinAt
    · intro t ht
      have hzt := hxy t (interior_subset ht)
      exact (hasDerivAt_first_variation ho hf hzt.1).deriv ▸ hzt.2
  have h0 : (0 : ℝ) ∈ I := left_mem_Icc.mpr zero_le_one
  have hg0 : g 0 = 0 := by simp [g, hstationary]
  have hmono : StrictMonoOn (fun t : ℝ ↦ f (x + t • v)) I := by
    refine strictMonoOn_of_deriv_pos (convex_Icc _ _) ?_ ?_
    · intro t ht
      exact (hasDerivAt_restrict_line ho h1 (hxy t ht).1).continuousAt.continuousWithinAt
    · intro t ht
      have ht' := interior_subset ht
      rw [(hasDerivAt_restrict_line ho h1 (hxy t ht').1).deriv]
      exact hg0 ▸ hg h0 ht' (show 0 < t from ((interior_Icc (a := (0 : ℝ)) (b := 1)) ▸ ht : t ∈ Ioo (0 : ℝ) 1).1)
  simpa [v] using hmono h0 (right_mem_Icc.mpr zero_le_one) zero_lt_one


/-- The same test in ordinary one-dimensional second derivatives. -/
theorem strict_minimum_of_second_variation_pos (ho : IsOpen D) (hf : ContDiffOn ℝ 2 f D)
    (hx : x ∈ D) (hstationary : fderiv ℝ f x = 0)
    (h : ∀ v : E, v ≠ 0 → 0 < deriv (deriv (fun t : ℝ ↦ f (x + t • v))) 0) :
    ∀ᶠ y in 𝓝[≠] x, f x < f y :=
  strict_minimum_of_hessian_pos ho hf hx hstationary fun v hv ↦
    (second_deriv_line_zero ho hf hx v) ▸ h v hv

/-- The compact-sublevel uniqueness principle under a positive Hessian test. -/
theorem unique_minimum_of_hessian_pos (ho : IsOpen D) (hcv : Convex ℝ D) (hne : D.Nonempty)
    (hf : ContDiffOn ℝ 2 f D) (hk : ∀ r : ℝ, IsCompact {x | x ∈ D ∧ f x ≤ r})
    (h : ∀ x ∈ D, fderiv ℝ f x = 0 → ∀ v : E, v ≠ 0 →
      0 < fderiv ℝ (fderiv ℝ f) x v v) :
    ∃! x, x ∈ D ∧ ∀ y ∈ D, f x ≤ f y :=
  unique_minimum ho hcv hne (hf.of_le (by norm_num)) hk
    fun x hx h0 ↦ strict_minimum_of_hessian_pos ho hf hx h0 (h x hx h0)

/-- The compact-sublevel uniqueness principle under a linewise second derivative test. -/
theorem unique_minimum_of_second_variation_pos
    (ho : IsOpen D) (hcv : Convex ℝ D) (hne : D.Nonempty)
    (hf : ContDiffOn ℝ 2 f D) (hk : ∀ r : ℝ, IsCompact {x | x ∈ D ∧ f x ≤ r})
    (h : ∀ x ∈ D, fderiv ℝ f x = 0 → ∀ v : E, v ≠ 0 →
      0 < deriv (deriv (fun t : ℝ ↦ f (x + t • v))) 0) :
    ∃! x, x ∈ D ∧ ∀ y ∈ D, f x ≤ f y :=
  unique_minimum ho hcv hne (hf.of_le (by norm_num)) hk
    fun x hx h0 ↦ strict_minimum_of_second_variation_pos ho hf hx h0 (h x hx h0)

end Nodes1131
end
