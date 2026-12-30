import Triple
import Integral1131
import Mathlib.Analysis.Calculus.Deriv.Shift

/-! Second derivative of the integral on a line of fixed-endpoint node systems. -/
noncomputable section
open Finset Filter Topology
namespace Nodes1131
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ} {l r : ι}

omit [Fintype ι] [DecidableEq ι] in
lemma slope_deriv (hx : Function.Injective x) (u : ι → ℝ) (i j : ι) :
    HasDerivAt (fun t => slope (line x u t) u i j) (-(slope x u i j ^ 2)) 0 := by
  by_cases h : i = j
  · subst j
    simp [slope]
    exact hasDerivAt_const _ _
  have hn := sub_ne_zero.mpr (hx.ne h)
  have hn' : line x u 0 i - line x u 0 j ≠ 0 := by rwa [line_at_zero]
  apply ((hasDerivAt_const (0 : ℝ) (u i - u j)).div
    ((line_deriv x u i).sub (line_deriv x u j)) hn').congr_deriv
  simp only [Pi.sub_apply, line_at_zero]
  unfold slope
  field_simp
  ring

lemma medge_deriv (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1)
    (u : ι → ℝ) (i j : ι) :
    HasDerivAt (fun t => medge (line x u t) (momentB (line x u t)) i j)
      (2 * slope x (lap (medge x (momentB x)) u) i j -
        medge x (momentB x) i j * slope x u i j) 0 := by
  by_cases h : i = j
  · subst j
    simp [medge, slope]
    exact hasDerivAt_const _ _
  have hn := sub_ne_zero.mpr (hx.ne (Ne.symm h))
  have hk := sub_ne_zero.mpr (hx.ne h)
  have hn' : line x u 0 j - line x u 0 i ≠ 0 := by rwa [line_at_zero]
  apply (((momentB_deriv hx hl hr u i).sub (momentB_deriv hx hl hr u j)).div
    ((line_deriv x u j).sub (line_deriv x u i)) hn').congr_deriv
  simp only [Pi.sub_apply, line_at_zero]
  unfold medge slope
  field_simp
  ring

theorem variation_deriv (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1)
    (u : ι → ℝ) :
    HasDerivAt (fun t => variation (line x u t) (momentB (line x u t)) u)
      (energyB x (momentB x) u u) 0 := by
  have h (i : ι) (_ : i ∈ univ) :
      HasDerivAt (fun t => nodeQ (line x u t) i *
        varRow (line x u t) (momentB (line x u t)) u i)
      (nodeQ x i * ∑ j ∈ univ.erase i, ∑ k ∈ univ.erase i,
        medge x (momentB x) j k * (slope x u i j - slope x u i k) *
          (slope x u i j - slope x u i k)) 0 := by
    have ha (j : ι) (_ : j ∈ univ) :=
      (medge_deriv hx hl hr u i j).fun_mul (slope_deriv hx u i j)
    apply ((nodeQ_deriv hx u i).fun_mul (HasDerivAt.fun_sum ha)).congr_deriv
    simp only [line_at_zero]
    exact variation_row hx (momentB x) u i
  exact HasDerivAt.fun_sum h


omit [DecidableEq ι] in
lemma eventually_line (hx : Function.Injective x) (u : ι → ℝ) :
    ∀ᶠ t in 𝓝 (0 : ℝ), Function.Injective (line x u t) := by
  change ∀ᶠ t in 𝓝 (0 : ℝ), ∀ i j, line x u t i = line x u t j → i = j
  refine eventually_all.mpr fun i => eventually_all.mpr fun j => ?_
  by_cases h : i = j
  · exact Eventually.of_forall fun _ _ => h
  have hc : ContinuousAt (fun t => line x u t i - line x u t j) 0 :=
    ((line_deriv x u i).sub (line_deriv x u j)).continuousAt
  filter_upwards [hc.eventually_ne (y := 0) (by rw [line_at_zero]; exact sub_ne_zero.mpr (hx.ne h))]
    with t ht using fun he => (ht (sub_eq_zero.mpr he)).elim

theorem hessian_eq (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1)
    (u : ι → ℝ) (hul : u l = 0) (hur : u r = 0) :
    deriv (deriv (fun t => objective (line x u t))) 0 =
      2 * energyB x (momentB x) u u := by
  have he : deriv (fun t => objective (line x u t)) =ᶠ[𝓝 (0 : ℝ)]
      fun t => 2 * variation (line x u t) (momentB (line x u t)) u := by
    filter_upwards [eventually_line hx u] with t ht
    have ht' : line x u t l = -1 := by simp [line, hl, hul]
    have ht'' : line x u t r = 1 := by simp [line, hr, hur]
    have hs (s) : line (line x u t) u s = line x u (t + s) := by
      funext i
      unfold line
      ring
    have h := (objective_deriv ht ht' ht'' u hul hur).deriv
    simp_rw [hs] at h
    rw [deriv_comp_const_add (fun s => objective (line x u s)) t 0, add_zero] at h
    exact h
  exact he.deriv_eq.trans ((variation_deriv hx hl hr u).const_mul 2).deriv

end Nodes1131
