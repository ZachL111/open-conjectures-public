import Confluent1131

/-! The second positive linear system for the genuine critical point
criterion. The endpoint identities come from integration by parts. -/
noncomputable section
open Finset
namespace Nodes1131
namespace Residue
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

private theorem divided_row (f : Frame x z l r) (k : Z) (i : ι) :
    (∑ u, vel x (z k) u / (x i - x u)) =
    vel x (z k) i * (sigma x i + vel x (z k) i) := by
  have h (u : ι) : vel x (z k) u / (x i-x u) =
      vel x (z k) i * (1/(x i-x u) - vel x (z k) u +
        (if i=u then vel x (z k) u else 0)) := by
    by_cases e : i=u
    · simp [e]
    rw [if_neg e, add_zero]
    have hd := sub_ne_zero.mpr (f.nodes.ne e)
    field_simp
    linarith only [f.veldiff k i u]
  simp_rw [h]
  rw [← mul_sum, sum_add_distrib, sum_sub_distrib, f.crit k, sub_zero,
      Fintype.sum_ite_eq]
  rfl

theorem mu_row (f : Frame x z l r) (b : ι → ℝ) (i : ι) :
    mu x b i = ∑ k, mass x (z k) * ell x b (z k) * vel x (z k) i^2 := by
  simpa only [if_pos, mul_assoc, sq] using f.spectral b i i

private def flux (x : ι → ℝ) (z : Z → ℝ) (b : ι → ℝ) (i : ι) :=
  ∑ k, mass x (z k) * ell x b (z k) * vel x (z k) i^2 * vel x (z k) i

private theorem medge_row (f : Frame x z l r) (b : ι → ℝ) (i : ι) :
    (∑ u, -medge x b i u / (x i - x u)) =
    mu x b i * sigma x i + flux x z b i := by
  have h (u : ι) :
      -medge x b i u / (x i-x u) =
      ∑ k, mass x (z k) * ell x b (z k) * vel x (z k) i *
            (vel x (z k) u / (x i-x u)) := by
    by_cases e : i=u
    · simp [e]
    have h := f.spectral b i u
    rw [if_neg e] at h
    rw [h, div_eq_mul_inv, sum_mul]
    exact sum_congr rfl fun k _ => by ring
  simp_rw [h]
  rw [sum_comm, mu_row f, sum_mul, flux, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro k _
  rw [← mul_sum, divided_row f]
  ring

theorem endpoint_flux (f : Frame x z l r) (b : ι → ℝ) (i : ι)
    (hend : 2 * ∑ u, (2 * mu x b i + medge x b i u)/(x i - x u) =
        ((if i=r then 1 else 0)-(if i=l then 1 else 0))/nodeQ x i) :
    (if i=l then (1:ℝ) else 0) - (if i=r then 1 else 0) =
    2 * nodeQ x i * (flux x z b i - mu x b i * sigma x i) := by
  have h' : (∑ u, (2 * mu x b i + medge x b i u)/(x i - x u)) =
        mu x b i * sigma x i - flux x z b i := by
    calc
      _ = 2 * mu x b i * (∑ u, 1/(x i-x u)) - ∑ u, -medge x b i u/(x i-x u) := by
          rw [mul_sum, ← sum_sub_distrib]
          exact sum_congr rfl fun u _ => by ring
      _ = _ := by rw [medge_row f, sigma]; ring
  rw [h'] at hend
  have hq : nodeQ x i ≠ 0 := by
    rw [← cw_sq]
    exact pow_ne_zero _ (cw_nonzero f.nodes i)
  have he := (eq_div_iff hq).mp hend
  linarith only [he]


theorem finite_parts (f : Frame x z l r) (b : ι → ℝ) (j : Z)
    (hend : ∀ i, 2 * ∑ u, (2 * mu x b i + medge x b i u)/(x i - x u) =
        ((if i=r then 1 else 0)-(if i=l then 1 else 0))/nodeQ x i) :
    ell x b (z j) * invR x (z j) +
      (∑ k, kernelK x z j k * ell x b (z k) * (invR x (z j)-invR x (z k))) =
    (∑ i, nodeQ x i * mu x b i * vel x (z j) i^2) +
      endD (x l) (x r) (z j) := by
  have he : endD (x l) (x r) (z j) =
      ∑ i, ((if i=l then (1:ℝ) else 0)-(if i=r then 1 else 0))*vel x (z j) i := by
    simp [sub_mul, ite_mul, sum_sub_distrib, endD, vel]
  rw [← kernel_sum f b j, he, ← sum_add_distrib]
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [endpoint_flux f b i (hend i), mu_row f b i, flux]
  simp only [mul_sum, sum_mul, ← sum_sub_distrib, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro k _
  unfold kernelTerm
  ring

end Residue

open Residue
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem Frame.second (f : Frame x z l r) {b : ι → ℝ} {kap : ℝ}
    (first : First x z l r b kap)
    (hend : ∀ i, 2 * ∑ u, (2 * mu x b i + medge x b i u)/(x i - x u) =
        ((if i=r then 1 else 0)-(if i=l then 1 else 0))/nodeQ x i) :
    Second x z l r (fun j => ell x b (z j)) (1-kap) := by
  intro j
  have h :=
    finite_parts f b j hend
  have g := first j
  rw [f.expansions.qq j, beta] at g
  have hs : (∑ k, kernelK x z j k * (ell x b (z j) + ell x b (z k)) *
          (invR x (z j) - invR x (z k))) =
      (∑ k, kernelK x z j k * ell x b (z k) *
          (invR x (z j) - invR x (z k))) +
      ell x b (z j) * ((∑ k, kernelK x z j k) * invR x (z j) -
            ∑ k, kernelK x z j k * invR x (z k)) := by
    rw [sum_mul, ← sum_sub_distrib, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun k _ => by ring
  rw [hs]
  simp only [div_eq_mul_inv] at g ⊢
  linarith only [h, g]

end Nodes1131
