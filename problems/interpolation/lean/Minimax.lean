import Mathlib.Analysis.Calculus.ContDiff.Basic
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Convex.PathConnected
import Mathlib.Topology.Separation.Regular
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
open Set Filter Topology Metric

/-!
A compact-sublevel mountain-pass principle without flows.

At the first joining height of two minima the strict sublevel cannot
join them.  A regular point has a descending direction on a neighborhood,
so it cannot be a point where two lower components meet.  A strict minimum
at the joining height is isolated in the closed sublevel.  Thus the closed
sublevel splits into disjoint closed sets.  Compactness extends this
separation slightly upwards, a contradiction.
-/
noncomputable section
namespace Nodes1131

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  {D : Set E} {f : E → ℝ} {x y : E} {c : ℝ}

private def lower (D : Set E) (f : E → ℝ) (c : ℝ) : Set E :=
  {z | z ∈ D ∧ f z < c}

private def closedLevel (D : Set E) (f : E → ℝ) (c : ℝ) : Set E :=
  {z | z ∈ D ∧ f z ≤ c}

omit [NormedAddCommGroup E] [NormedSpace ℝ E] in
private theorem lower_sub : lower D f c ⊆ closedLevel D f c :=
  fun _ h ↦ ⟨h.1, h.2.le⟩

omit [NormedSpace ℝ E] in
private theorem lower_nhds (ho : IsOpen D) (hf : ContinuousOn f D)
    (hx : x ∈ lower D f c) : lower D f c ∈ 𝓝 x :=
  inter_mem (ho.mem_nhds hx.1)
    ((hf.continuousAt (ho.mem_nhds hx.1)).eventually_lt continuousAt_const hx.2)

private theorem narrow_interval {s : Set ℝ} (hs : s ∈ 𝓝 (0 : ℝ)) :
    ∃ t : ℝ, 0 < t ∧ Icc 0 t ⊆ s := by
  obtain ⟨r, hr, hr'⟩ := Metric.mem_nhds_iff.mp hs
  refine ⟨r / 2, half_pos hr, fun t ht ↦ hr' ?_⟩
  rw [mem_ball, Real.dist_eq, sub_zero, abs_of_nonneg ht.1]
  exact ht.2.trans_lt (half_lt_self hr)

theorem hasDerivAt_line (z v : E) (t : ℝ) :
    HasDerivAt (fun s : ℝ ↦ z + s • v) v t := by
  simpa only [one_smul, id_eq] using
    (((hasDerivAt_id t).smul_const v).const_add z)

private theorem descending_direction
    (ho : IsOpen D) (hf : ContDiffOn ℝ 1 f D) (hx : x ∈ D)
    (hn : fderiv ℝ f x ≠ 0) :
    ∃ (v : E) (t : ℝ) (U : Set E), 0 < t ∧ U ∈ 𝓝 x ∧
      ∀ y ∈ U, (∀ s ∈ Icc (0 : ℝ) t, y + s • v ∈ D) ∧
        StrictAntiOn (fun s : ℝ ↦ f (y + s • v)) (Icc 0 t) := by
  obtain ⟨v, hv⟩ : ∃ v : E, fderiv ℝ f x v < 0 := by
    by_contra! h
    apply hn
    ext w
    exact le_antisymm (by simpa using h (-w)) (h w)
  have hd : ContinuousAt (fun z : E ↦ fderiv ℝ f z v) x :=
    ((hf.continuousOn_fderiv_of_isOpen ho le_rfl).continuousAt
      (ho.mem_nhds hx)).clm_apply continuousAt_const
  let W := {z : E | z ∈ D ∧ fderiv ℝ f z v < 0}
  have hw : W ∈ 𝓝 x :=
    inter_mem (ho.mem_nhds hx) (hd.eventually_lt continuousAt_const hv)
  have hu : Continuous (fun q : E × ℝ ↦ q.1 + q.2 • v) :=
    continuous_fst.add (continuous_snd.smul continuous_const)
  have hu' := hu.continuousAt (x := (x, (0 : ℝ))) |>.preimage_mem_nhds
    (t := W) (by simpa using hw)
  obtain ⟨U, hU, V, hV, hUV⟩ := mem_nhds_prod_iff.mp hu'
  obtain ⟨t, ht, htV⟩ := narrow_interval hV
  refine ⟨v, t, U, ht, hU, ?_⟩
  intro y hy
  have h : ∀ s ∈ Icc (0 : ℝ) t, y + s • v ∈ W :=
    fun s hs ↦ @hUV (y,s) ⟨hy, htV hs⟩
  refine ⟨fun s hs ↦ (h s hs).1, strictAntiOn_of_deriv_neg
    (convex_Icc _ _) ?_ ?_⟩
  · exact hf.continuousOn.comp
      (continuous_const.add (continuous_id.smul continuous_const)).continuousOn
      (fun s hs ↦ (h s hs).1)
  · intro s hs
    have hw' := h s (interior_subset hs)
    have hdf := hf.differentiableOn_one.differentiableAt (ho.mem_nhds hw'.1)
    have hg : HasDerivAt (fun a : ℝ ↦ f (y + a • v))
        (fderiv ℝ f (y + s • v) v) s :=
      hdf.hasFDerivAt.comp_hasDerivAt s (hasDerivAt_line y v s)
    exact hg.deriv ▸ hw'.2


private def reach (S : Set E) (x : E) := {y | JoinedIn S x y}

private def bridge (D : Set E) (f : E → ℝ) (c : ℝ) (x : E) : Prop :=
  ∃ (p : E) (U : Set E), U ∈ 𝓝 x ∧
    (∀ y ∈ U, y ∈ lower D f c → JoinedIn (lower D f c) p y) ∧
    (∀ y ∈ U, y ∈ closedLevel D f c → y ∈ closure (reach (lower D f c) p))

private theorem bridge_lower (ho : IsOpen D) (hf : ContinuousOn f D)
    (hx : x ∈ lower D f c) : bridge D f c x := by
  obtain ⟨r, hr, hr'⟩ := Metric.mem_nhds_iff.mp (lower_nhds ho hf hx)
  have hj : ∀ y ∈ ball x r, JoinedIn (lower D f c) x y :=
    fun _ hy ↦ JoinedIn.of_segment_subset
      (((convex_ball _ _).segment_subset (mem_ball_self hr) hy).trans hr')
  exact ⟨x, ball x r, ball_mem_nhds _ hr, fun y hy _ ↦ hj y hy,
    fun y hy _ ↦ subset_closure (s := reach (lower D f c) x) (hj y hy)⟩

private theorem bridge_regular
    (ho : IsOpen D) (hf : ContDiffOn ℝ 1 f D) (hx : x ∈ closedLevel D f c)
    (hn : fderiv ℝ f x ≠ 0) : bridge D f c x := by
  obtain ⟨v, t, V, ht, hV, h⟩ := descending_direction ho hf hx.1 hn
  have hstep : ∀ y ∈ V, y ∈ closedLevel D f c →
      ∀ a ∈ Icc (0 : ℝ) t, (0 < a ∨ f y < c) → y + a • v ∈ lower D f c := by
    intro y hy hy' a ha hpos
    refine ⟨(h y hy).1 a ha, ?_⟩
    rcases ha.1.eq_or_lt with h0 | h0
    · rw [← h0] at hpos ⊢
      simpa using hpos.resolve_left (lt_irrefl _)
    · have hl : f (y + a • v) < f y := by
        simpa using (h y hy).2 (left_mem_Icc.mpr ht.le) ha h0
      exact hl.trans_le hy'.2
  let p := x + t • v
  have hp : p ∈ lower D f c :=
    hstep _ (mem_of_mem_nhds hV) hx t (right_mem_Icc.mpr ht.le) (.inl ht)
  obtain ⟨r, hr, hr'⟩ := Metric.mem_nhds_iff.mp (lower_nhds ho hf.continuousOn hp)
  let U := V ∩ (fun y : E ↦ y + t • v) ⁻¹' ball p r
  have hU : U ∈ 𝓝 x := inter_mem hV
    ((continuous_id.add continuous_const).continuousAt.preimage_mem_nhds
      (ball_mem_nhds _ hr))
  have hj : ∀ y ∈ U, y ∈ closedLevel D f c →
      ∀ a ∈ Icc (0 : ℝ) t, (0 < a ∨ f y < c) →
      JoinedIn (lower D f c) p (y + a • v) := by
    intro y hy hy' a ha hpos
    have h1 : JoinedIn (lower D f c) p (y + t • v) :=
      JoinedIn.of_segment_subset
        (((convex_ball _ _).segment_subset (mem_ball_self hr) hy.2).trans hr')
    have h2 : JoinedIn (Icc a t) t a := JoinedIn.of_segment_subset
      ((convex_Icc ..).segment_subset (right_mem_Icc.mpr ha.2) (left_mem_Icc.mpr ha.2))
    have hc : Continuous (fun s : ℝ ↦ y + s • v) :=
      continuous_const.add (continuous_id.smul continuous_const)
    refine h1.trans ((h2.map hc).mono ?_)
    rintro _ ⟨z, hz, rfl⟩
    exact hstep y hy.1 hy' z ⟨ha.1.trans hz.1, hz.2⟩
      (hpos.imp_left fun h0 ↦ h0.trans_le hz.1)
  refine ⟨p, U, hU, ?_, ?_⟩
  · intro y hy hy'
    simpa using hj y hy (lower_sub hy') 0 (left_mem_Icc.mpr ht.le) (.inr hy'.2)
  · intro y hy hy'
    refine mem_closure_iff_nhds.mpr ?_
    intro W hW
    have hc : Continuous (fun s : ℝ ↦ y + s • v) :=
      continuous_const.add (continuous_id.smul continuous_const)
    have hw : ∀ᶠ s : ℝ in 𝓝 0, y + s • v ∈ W :=
      hc.continuousAt.preimage_mem_nhds (t := W) (by simpa using hW)
    have hg : ∀ᶠ s : ℝ in 𝓝[>] 0, 0 < s := self_mem_nhdsWithin
    obtain ⟨s, hs, hs', hs''⟩ :=
      (hg.and ((hw.and (eventually_lt_nhds ht)).filter_mono nhdsWithin_le_nhds)).exists
    exact ⟨y + s • v, hs', hj y hy hy' s ⟨hs.le, hs''.le⟩ (.inl hs)⟩


omit [NormedSpace ℝ E] in
private theorem joined_max {S : Set E} (hf : ContinuousOn f S) (h : JoinedIn S x y) :
    ∃ z ∈ S, JoinedIn {u | u ∈ S ∧ f u ≤ f z} x y := by
  have hsub : range h.somePath ⊆ S := by
    rintro _ ⟨t, rfl⟩
    exact h.somePath_mem t
  obtain ⟨z, hz, hm⟩ := (isCompact_range h.somePath.continuous).exists_isMaxOn
    ⟨x, h.somePath.source_mem_range⟩ (hf.mono hsub)
  exact ⟨z, hsub hz, h.somePath, fun t ↦ ⟨h.somePath_mem t, hm ⟨t, rfl⟩⟩⟩

omit [NormedSpace ℝ E] in
private theorem isolate_at (hm : ∀ᶠ y in 𝓝[≠] x, f x < f y) (he : f x = c) :
    ∀ᶠ z in 𝓝 x, z ∈ closedLevel D f c → z = x := by
  filter_upwards [eventually_nhdsWithin_iff.mp hm] with z hz hk
  by_contra hne
  exact (hz hne).not_ge (hk.2.trans he.ge)

omit [NormedSpace ℝ E] in
private theorem bridge_join {z : E} (hb : bridge D f c z)
    (hz : z ∈ closure (reach (lower D f c) x)) :
    (z ∈ lower D f c → JoinedIn (lower D f c) x z) ∧
    ∀ᶠ u in 𝓝 z, u ∈ closedLevel D f c → u ∈ closure (reach (lower D f c) x) := by
  obtain ⟨p, U, hU, hj, hc⟩ := hb
  obtain ⟨w, hw, hw'⟩ := mem_closure_iff_nhds.mp hz U hU
  change JoinedIn (lower D f c) x w at hw'
  have hxp := hw'.trans (hj w hw hw'.target_mem).symm
  refine ⟨fun hl ↦ hxp.trans (hj z (mem_of_mem_nhds hU) hl), ?_⟩
  filter_upwards [hU] with u hu hk
  exact closure_mono
    (show reach (lower D f c) p ⊆ reach (lower D f c) x from fun _ ha ↦ hxp.trans ha)
    (hc u hu hk)


private theorem separate_level (ho : IsOpen D) (hf : ContDiffOn ℝ 1 f D)
    (hk : IsClosed (closedLevel D f c))
    (hmin : ∀ z ∈ D, fderiv ℝ f z = 0 → ∀ᶠ w in 𝓝[≠] z, f z < f w)
    (hx : x ∈ closedLevel D f c) (hy : y ∈ closedLevel D f c)
    (hx' : fderiv ℝ f x = 0) (hy' : fderiv ℝ f y = 0)
    (hne : x ≠ y) (hnj : ¬JoinedIn (lower D f c) x y) :
    ∃ U V : Set E, IsOpen U ∧ IsOpen V ∧ x ∈ U ∧ y ∈ V ∧
      Disjoint U V ∧ closedLevel D f c ⊆ U ∪ V := by
  let K := closedLevel D f c
  let R := reach (lower D f c) x
  let A := insert x (closure R)
  have hAc : IsClosed A := isClosed_singleton.union isClosed_closure
  have hxA : x ∈ A := mem_insert _ _
  have hAK : A ⊆ K := by
    refine insert_subset hx (closure_minimal ?_ hk)
    exact fun _ hz ↦ lower_sub (JoinedIn.target_mem hz)
  have hyA : y ∉ A := by
    intro h
    have hr := (mem_insert_iff.mp h).resolve_left hne.symm
    rcases hy.2.eq_or_lt with he | hl
    · have hiso : {z | z ∈ K → z = y} ∈ 𝓝 y :=
        isolate_at (hmin y hy.1 hy') he
      obtain ⟨z, hz, hrz⟩ := mem_closure_iff_nhds.mp hr _ hiso
      have hz' : z ∈ lower D f c := JoinedIn.target_mem hrz
      have hzy : z = y := hz (lower_sub hz')
      exact (hz'.2.ne (hzy ▸ he))
    · have hyL : y ∈ lower D f c := ⟨hy.1, hl⟩
      exact hnj ((bridge_join (bridge_lower ho hf.continuousOn hyL) hr).1 hyL)
  have hrel : ∀ z ∈ A, ∀ᶠ w in 𝓝 z, w ∈ K → w ∈ A := by
    intro z hz
    have hzK := hAK hz
    by_cases hm : f z = c ∧ fderiv ℝ f z = 0
    · filter_upwards [isolate_at (D := D) (hmin z hzK.1 hm.2) hm.1] with w hw hwK
      exact (hw hwK).symm ▸ hz
    have hb : bridge D f c z := by
      rcases hzK.2.eq_or_lt with he | hl
      · exact bridge_regular ho hf hzK fun h ↦ hm ⟨he, h⟩
      · exact bridge_lower ho hf.continuousOn ⟨hzK.1, hl⟩
    have hr : z ∈ closure R := by
      rcases mem_insert_iff.mp hz with rfl | hr
      · have hl := hzK.2.lt_of_ne (fun h ↦ hm ⟨h, hx'⟩)
        exact subset_closure (s := reach (lower D f c) _) (JoinedIn.refl ⟨hx.1, hl⟩)
      · exact hr
    filter_upwards [(bridge_join hb hr).2] with w hw hwK
    exact mem_insert_of_mem x (hw hwK)
  have hd : Disjoint A (closure (K \ A)) := by
    refine disjoint_left.mpr ?_
    intro z hz hz'
    obtain ⟨w, hw, hw'⟩ := mem_closure_iff_nhds.mp hz' _ (hrel z hz)
    exact hw'.2 (hw hw'.1)
  obtain ⟨U, V, hU, hV, ha, hb, hUV⟩ := normal_separation hAc isClosed_closure hd
  refine ⟨U, V, hU, hV, ha hxA, hb (subset_closure ⟨hy, hyA⟩), hUV, ?_⟩
  intro z hz
  by_cases h : z ∈ A
  · exact .inl (ha h)
  · exact .inr (hb (subset_closure ⟨hz, h⟩))


omit [NormedSpace ℝ E] in
private theorem extend_cover (hf : ContinuousOn f D)
    (hk : IsCompact (closedLevel D f (c + 1)))
    {W : Set E} (hw : IsOpen W) (hsub : closedLevel D f c ⊆ W) :
    ∃ d > c, lower D f d ⊆ W := by
  let L := closedLevel D f (c + 1) \ W
  have hc : c < c + 1 := lt_add_one _
  by_cases hL : L.Nonempty
  · obtain ⟨z, hz, hm⟩ := (hk.diff hw).exists_isMinOn hL
      (hf.mono fun _ hy ↦ hy.1.1)
    have hl : c < f z := lt_of_not_ge fun h ↦ hz.2 (hsub ⟨hz.1.1, h⟩)
    refine ⟨min (c + 1) (f z), lt_min hc hl, ?_⟩
    intro w hw'
    obtain ⟨hw1, hw2⟩ := lt_min_iff.mp hw'.2
    by_contra hn
    exact hw2.not_ge (hm (show w ∈ L from ⟨⟨hw'.1, hw1.le⟩, hn⟩))
  · refine ⟨c + 1, hc, ?_⟩
    intro w hw'
    by_contra hn
    exact hL ⟨w, lower_sub hw', hn⟩


/-- On an open convex domain with compact sublevels, if each stationary point
is a strict local minimum, there is at most one stationary point. -/
theorem stationary_subsingleton (ho : IsOpen D) (hcv : Convex ℝ D)
    (hf : ContDiffOn ℝ 1 f D)
    (hk : ∀ r : ℝ, IsCompact {x | x ∈ D ∧ f x ≤ r})
    (hmin : ∀ x ∈ D, fderiv ℝ f x = 0 → ∀ᶠ y in 𝓝[≠] x, f x < f y) :
    {x | x ∈ D ∧ fderiv ℝ f x = 0}.Subsingleton := by
  intro x hx y hy
  by_contra hne
  let M := {r : ℝ | JoinedIn (lower D f r) x y}
  have hM : M.Nonempty := by
    have hj : JoinedIn D x y := JoinedIn.of_segment_subset (hcv.segment_subset hx.1 hy.1)
    obtain ⟨z, _, hj'⟩ := joined_max hf.continuousOn hj
    exact ⟨f z + 1, hj'.mono (fun _ h ↦ ⟨h.1, h.2.trans_lt (lt_add_one _)⟩)⟩
  let c := sInf M
  have hlow : f x ∈ lowerBounds M :=
    fun _ hr ↦ (JoinedIn.source_mem hr).2.le
  have hxc : x ∈ closedLevel D f c := ⟨hx.1, le_csInf hM hlow⟩
  have hyc : y ∈ closedLevel D f c :=
    ⟨hy.1, le_csInf hM (fun _ hr ↦ (JoinedIn.target_mem hr).2.le)⟩
  have hnj : ¬JoinedIn (lower D f c) x y := by
    intro hj
    obtain ⟨z, hz, hj'⟩ := joined_max
      (hf.continuousOn.mono (show lower D f c ⊆ D from fun _ h ↦ h.1)) hj
    obtain ⟨r, hr, hr'⟩ := exists_between hz.2
    have hrM : r ∈ M := hj'.mono (fun _ h ↦ ⟨h.1.1, h.2.trans_lt hr⟩)
    exact hr'.not_ge (csInf_le (show BddBelow M from ⟨f x, hlow⟩) hrM)
  obtain ⟨U, V, hU, hV, hxu, hyv, hd, hsub⟩ := separate_level ho hf
    (hk c).isClosed hmin hxc hyc hx.2 hy.2 hne hnj
  obtain ⟨d, hdc, hw⟩ := extend_cover hf.continuousOn (hk _) (hU.union hV) hsub
  obtain ⟨r, hr, hrd⟩ := exists_lt_of_csInf_lt hM hdc
  change JoinedIn (lower D f r) x y at hr
  have hs : range hr.somePath ⊆ U ∪ V := by
    rintro _ ⟨t, rfl⟩
    exact hw ⟨(hr.somePath_mem t).1, (hr.somePath_mem t).2.trans hrd⟩
  rcases (isPreconnected_range hr.somePath.continuous).subset_or_subset hU hV hd hs with h | h
  · exact disjoint_left.mp hd (h hr.somePath.target_mem_range) hyv
  · exact disjoint_left.mp hd hxu (h hr.somePath.source_mem_range)

/-- The compact-sublevel uniqueness principle. Includes existence of the
global minimum, and allows arbitrary real normed spaces. -/
theorem unique_minimum (ho : IsOpen D) (hcv : Convex ℝ D) (hne : D.Nonempty)
    (hf : ContDiffOn ℝ 1 f D)
    (hk : ∀ r : ℝ, IsCompact {x | x ∈ D ∧ f x ≤ r})
    (hmin : ∀ x ∈ D, fderiv ℝ f x = 0 → ∀ᶠ y in 𝓝[≠] x, f x < f y) :
    ∃! x, x ∈ D ∧ ∀ y ∈ D, f x ≤ f y := by
  obtain ⟨a, ha⟩ := hne
  obtain ⟨x, hx, hm⟩ := (hk (f a)).exists_isMinOn ⟨a, ha, le_rfl⟩
    (hf.continuousOn.mono fun _ h ↦ h.1)
  have hm' : ∀ y ∈ D, f x ≤ f y := by
    intro y hy
    rcases le_total (f y) (f a) with h | h
    · exact hm (show y ∈ {z | z ∈ D ∧ f z ≤ f a} from ⟨hy, h⟩)
    · exact hx.2.trans h
  have critical : ∀ z ∈ D, (∀ w ∈ D, f z ≤ f w) → fderiv ℝ f z = 0 := by
    intro z hz h
    have hmz : IsMinOn f D z := fun _ hw ↦ h _ hw
    exact (hmz.isLocalMin (ho.mem_nhds hz)).fderiv_eq_zero
  refine ⟨x, ⟨hx.1, hm'⟩, ?_⟩
  intro z hz
  exact stationary_subsingleton ho hcv hf hk hmin
    ⟨hz.1, critical z hz.1 hz.2⟩ ⟨hx.1, critical x hx.1 hm'⟩

end Nodes1131
end
