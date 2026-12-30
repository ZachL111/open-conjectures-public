import MovingProd1131

/-! Integrals of products of omitted factors and their exact derivatives. -/
noncomputable section
open Finset
namespace Nodes1131
namespace Moment
variable {ι : Type*} [DecidableEq ι]

theorem pair_dp (s v : Finset ι) (x u : ι → ℝ) :
    (∫ t in (-1:ℝ)..1, dp s x u t * p v x t) =
      ∑ j ∈ s, u j * pair (s.erase j) v x := by
  unfold dp pair
  simp_rw [sum_mul, mul_assoc]
  rw [intervalIntegral.integral_finsetSum]
  · simp only [intervalIntegral.integral_const_mul]
  intro i _
  exact (continuous_const.mul ((cp _ _).mul (cp _ _))).intervalIntegrable _ _

theorem flux_eq (s v : Finset ι) (x u : ι → ℝ) :
    flux s v x u =
      (∑ j ∈ s, u j * pair (s.erase j) v x) +
      (∑ j ∈ v, u j * pair (v.erase j) s x) := by
  unfold flux
  simp_rw [mul_comm (p s x _) (dp v x u _)]
  rw [intervalIntegral.integral_add, pair_dp, pair_dp]
  · exact ((cdp _ _ _).mul (cp _ _)).intervalIntegrable _ _
  · exact ((cdp _ _ _).mul (cp _ _)).intervalIntegrable _ _

variable [Fintype ι] {x : ι → ℝ} {i j : ι}

abbrev om (i : ι) := univ.erase i

theorem pair_B (x : ι → ℝ) (i : ι) :
    pair univ (om i) x = momentB x i := rfl

theorem pair_C (x : ι → ℝ) (i : ι) :
    pair (om i) (om i) x = momentC x i := by
  unfold momentC
  simp_rw [sq]
  rfl

omit [Fintype ι] in
theorem p_erase (s : Finset ι) (hj : j ∈ s) (x : ι → ℝ) (t : ℝ) :
    (t-x j) * p (s.erase j) x t = p s x t :=
  mul_prod_erase s (fun k => t - x k) hj

theorem pair_cross (hx : Function.Injective x) (hj : j ∈ om i) :
    pair (om j) (om i) x = -medge x (momentB x) i j := by
  have hne := sub_ne_zero.mpr (hx.ne (mem_erase.mp hj).1)
  rw [medge, ← neg_div, neg_sub, eq_div_iff hne, ← pair_B, ← pair_B]
  unfold pair
  rw [← intervalIntegral.integral_mul_const, ← intervalIntegral.integral_sub]
  · have he (t : ℝ) :
        p (om j) x t * p (om i) x t * (x j - x i) =
        p univ x t * p (om j) x t - p univ x t * p (om i) x t := by
      have ei := p_erase univ (mem_univ i) x t
      have ej := p_erase univ (mem_univ j) x t
      unfold om
      linear_combination p (univ.erase j) x t * ei - p (univ.erase i) x t * ej
    simp_rw [he]
  · exact ((cp _ _).mul (cp _ _)).intervalIntegrable _ _
  · exact ((cp _ _).mul (cp _ _)).intervalIntegrable _ _

theorem pair_double (hx : Function.Injective x) (hj : j ∈ om i) :
    pair ((om i).erase j) univ x = -medge x (momentB x) i j := by
  rw [← pair_cross hx hj]
  have he (t : ℝ) :
      p ((om i).erase j) x t * p univ x t = p (om j) x t * p (om i) x t := by
    rw [← p_erase univ (mem_univ j), ← p_erase _ hj]
    unfold om
    ring
  simp_rw [pair, he]

theorem pair_triple (hx : Function.Injective x) (hj : j ∈ om i) :
    pair ((om i).erase j) (om i) x =
      (momentC x i + medge x (momentB x) i j) / (x i - x j) := by
  have hne := sub_ne_zero.mpr (hx.ne (mem_erase.mp hj).1.symm)
  have hi : i ∈ om j := mem_erase.mpr ⟨(mem_erase.mp hj).1.symm, mem_univ _⟩
  rw [eq_div_iff hne, ← pair_C, ← sub_neg_eq_add, ← pair_cross hx hj]
  unfold pair
  rw [← intervalIntegral.integral_mul_const, ← intervalIntegral.integral_sub]
  · have he (t : ℝ) :
        p ((om i).erase j) x t * p (om i) x t * (x i - x j) =
        p (om i) x t * p (om i) x t - p (om j) x t * p (om i) x t := by
      have h1 := p_erase _ hi x t
      have h2 := p_erase _ hj x t
      rw [show (om j).erase i = (om i).erase j from erase_right_comm] at h1
      linear_combination p (om i) x t * (h2 - h1)
    simp_rw [he]
  · exact ((cp _ _).mul (cp _ _)).intervalIntegrable _ _
  · exact ((cp _ _).mul (cp _ _)).intervalIntegrable _ _


theorem flux_B (hx : Function.Injective x) (u : ι → ℝ) (i : ι) :
    flux univ (om i) x u = u i * momentC x i -
      2 * ∑ j, u j * medge x (momentB x) i j := by
  have hc (j : ι) (hj : j ∈ om i) :
      u j * pair (om j) (om i) x = -(u j * medge x (momentB x) i j) := by
    rw [pair_cross hx hj, mul_neg]
  have hd (j : ι) (hj : j ∈ om i) :
      u j * pair ((om i).erase j) univ x = -(u j * medge x (momentB x) i j) := by
    rw [pair_double hx hj, mul_neg]
  rw [flux_eq, ← add_sum_erase univ (fun j => u j * pair (om j) (om i) x) (mem_univ i),
    pair_C, sum_congr rfl hc, sum_congr rfl hd, sum_neg_distrib]
  unfold om
  rw [sum_erase_eq_sub (mem_univ i), show medge x (momentB x) i i = 0 by simp [medge]]
  ring

theorem flux_C (hx : Function.Injective x) (u : ι → ℝ) (i : ι) :
    flux (om i) (om i) x u = 2 * ∑ j, u j *
      ((momentC x i + medge x (momentB x) i j) / (x i - x j)) := by
  rw [flux_eq, ← two_mul]
  congr 1
  rw [← add_sum_erase univ (fun j => u j *
      ((momentC x i + medge x (momentB x) i j) / (x i - x j))) (mem_univ i)]
  simp only [sub_self, div_zero, mul_zero, zero_add]
  exact sum_congr rfl fun j hj => by rw [pair_triple hx hj]

theorem p_zero (x : ι → ℝ) (i : ι) : p univ x (x i) = 0 := by
  rw [← p_erase univ (mem_univ i)]
  simp

theorem p_at_node (x : ι → ℝ) (i j : ι) :
    p (om i) x (x j) * p (om i) x (x j) = (if i=j then 1 else 0) / nodeQ x i := by
  by_cases he : i = j
  · subst j
    change omitP x i (x i) * omitP x i (x i) = _
    simp [nodeQ, sq]
  have h : j ∈ om i := mem_erase.mpr ⟨Ne.symm he, mem_univ _⟩
  rw [← p_erase _ h]
  simp [he]

end Moment

open Moment
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ} {l r : ι}

theorem momentC_mu (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1) (i : ι) :
    momentC x i = 2 * mu x (momentB x) i := by
  have h := flux_constant univ (om i) x
  have h0 := p_zero x l
  have h1 := p_zero x r
  rw [hl] at h0
  rw [hr] at h1
  rw [flux_B hx, h0, h1] at h
  simp at h
  exact sub_eq_zero.mp h

theorem momentC_endpoint (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1) (i : ι) :
    2 * ∑ j, (2 * mu x (momentB x) i + medge x (momentB x) i j) / (x i - x j) =
      ((if i=r then 1 else 0)-(if i=l then 1 else 0)) / nodeQ x i := by
  have h := flux_constant (om i) (om i) x
  rw [flux_C hx] at h
  have eh : p (om i) x 1 * p (om i) x 1 - p (om i) x (-1) * p (om i) x (-1) =
      ((if i=r then 1 else 0)-(if i=l then 1 else 0)) / nodeQ x i := by
    rw [sub_div, ← p_at_node, ← p_at_node, hl, hr]
  rw [eh] at h
  simpa only [one_mul, momentC_mu hx hl hr] using h

theorem momentB_deriv (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1)
    (u : ι → ℝ) (i : ι) :
    HasDerivAt (fun h => momentB (line x u h) i) (-2 * lap (medge x (momentB x)) u i) 0 := by
  apply (pair_deriv univ (om i) x u).congr_deriv
  rw [flux_B hx, momentC_mu hx hl hr, mu, lap]
  simp_rw [mul_sub, sum_sub_distrib, ← sum_mul]
  simp_rw [mul_comm (u _)]
  ring


theorem momentC_smooth (i : ι) : ContDiff ℝ 2 (fun x => momentC x i) := by
  simp_rw [← pair_C]
  exact pair_smooth _ _

theorem momentC_cont (i : ι) : Continuous (fun x => momentC x i) :=
  (momentC_smooth i).continuous

theorem objective_smooth (hx : Function.Injective x) : ContDiffAt ℝ 2 objective x := by
  unfold objective
  exact ContDiffAt.sum fun i _ => (nodeQ_smooth hx i).mul (momentC_smooth i).contDiffAt

theorem momentC_deriv (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1)
    (u : ι → ℝ) (hul : u l = 0) (hur : u r = 0) (i : ι) :
    HasDerivAt (fun h => momentC (line x u h) i)
      (2 * (momentC x i * (∑ j, slope x u i j) + varRow x (momentB x) u i)) 0 := by
  have h0 : u i * (∑ j, (momentC x i + medge x (momentB x) i j) / (x i-x j)) = 0 := by
    by_cases hil : i=l
    · simp [hil,hul]
    by_cases hir : i=r
    · simp [hir,hur]
    have h := momentC_endpoint hx hl hr i
    rw [← momentC_mu hx hl hr, if_neg hir, if_neg hil, sub_self, zero_div] at h
    exact mul_eq_zero_of_right _ ((mul_eq_zero.mp h).resolve_left (by norm_num))
  have he (j : ι) (_ : j ∈ univ) :
      (momentC x i * slope x u i j + medge x (momentB x) i j * slope x u i j) +
        u j * ((momentC x i + medge x (momentB x) i j) / (x i - x j)) =
      u i * ((momentC x i + medge x (momentB x) i j) / (x i - x j)) := by
    unfold slope
    ring
  have h := sum_congr rfl he
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, h0] at h
  simp_rw [← pair_C]
  apply (pair_deriv (om i) (om i) x u).congr_deriv
  rw [flux_C hx, pair_C, varRow]
  linear_combination -2 * h

theorem objective_deriv (hx : Function.Injective x) (hl : x l = -1) (hr : x r = 1)
    (u : ι → ℝ) (hul : u l = 0) (hur : u r = 0) :
    HasDerivAt (fun h => objective (line x u h)) (2 * variation x (momentB x) u) 0 := by
  have h (i : ι) (_ : i ∈ univ) :
      HasDerivAt (fun h => nodeQ (line x u h) i * momentC (line x u h) i)
        (2 * (nodeQ x i * varRow x (momentB x) u i)) 0 := by
    apply ((nodeQ_deriv hx u i).fun_mul (momentC_deriv hx hl hr u hul hur i)).congr_deriv
    rw [line_at_zero]
    ring
  unfold variation
  rw [mul_sum]
  exact HasDerivAt.fun_sum h

end Nodes1131
