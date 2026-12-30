import NodeMoments

/-! Compute the weighted resolvent and its diagonal Gram value by
two applications of Parseval to barycentric coordinates. -/
noncomputable section
open Finset
namespace Nodes1131
namespace Residue
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem ell_cw (f : Frame x z l r) (j : Z) :
    ell x (cw x) (z j) = rho x (z j) := by
  unfold ell
  simp_rw [mul_comm (vel x (z j) _) _]
  exact cw_one f j

def vwc (x : ι → ℝ) (t : ℝ) (i : ι) : ℝ := cw x i * vel x t i

theorem ell_vwc (f : Frame x z l r) (j k : Z) :
    ell x (vwc x (z j)) (z k) = (rho x (z k) - rho x (z j)) / (z j-z k) := by
  unfold ell
  simp_rw [vwc, mul_comm (vel x (z k) _) (_ * _)]
  exact cw_mix f j k

theorem cw_dot (f : Frame x z l r) (j : Z) (a : ι → ℝ) :
    (∑ i, cw x i * a i) = ∑ k, mass x (z k) * rho x (z k) * ell x a (z k) := by
  rw [frame_dot f, cw_zero f j, zero_mul, zero_div, zero_add]
  simp_rw [ell_cw f]

theorem rho_sum (f : Frame x z l r) (j : Z) :
    (∑ k, mass x (z k) * rho x (z k) / (z j-z k)) =
    -(theta x z j * rho x (z j)) := by
  let a := fun i => vel x (z j) i^2
  let b := fun k => -(norm2 x (z j)) * (mass x (z k) * rho x (z k) / (z j-z k))
  have h := cw_dot f j a
  have hj : ell x a (z j) = ∑ i, vel x (z j) i^3 :=
    sum_congr rfl fun i _ => by dsimp [a]; ring
  have e : (∑ i, cw x i * a i) = 0 := cw_two f j
  rw [e, diag_split _ b j (by simp [b]), hj] at h
  · simp only [b, ← mul_sum] at h
    have e' := congrArg (fun u => mass x (z j) * u) h
    rw [mul_zero, mul_add, ← mul_assoc (mass x (z j)) (-norm2 x (z j)),
        mul_neg (mass x (z j)), mass_norm f] at e'
    rw [frame_p3 f j]
    linarith only [e']
  · intro k hne
    have hk : ell x a (z k) = norm2 x (z j)/(z k-z j) := by
      unfold ell
      simp_rw [a, mul_comm (vel x (z k) _) _]
      exact v21 f hne
    dsimp only [b]
    rw [hk, ← neg_sub (z k) (z j), div_neg]
    ring

theorem frame_gg (f : Frame x z l r) (j : Z) :
    gfun x (z j) = theta x z j * invR x (z j) +
    ∑ k, mass x (z k) * invR x (z k) / (z j - z k) := by
  have h : gfun x (z j) = ∑ i, cw x i * vwc x (z j) i := by
    unfold gfun vwc
    simp_rw [← mul_assoc, ← sq (cw x _), cw_sq]
  have e (k : Z) : mass x (z k) * rho x (z k) * ell x (vwc x (z j)) (z k) =
      mass x (z k) * invR x (z k) / (z j - z k) -
      rho x (z j) * (mass x (z k) * rho x (z k) / (z j-z k)) := by
    rw [ell_vwc f, ← rho_sq]
    ring
  rw [h, cw_dot f j]
  simp_rw [e]
  rw [sum_sub_distrib, ← mul_sum, rho_sum f, ← rho_sq x (z j)]
  ring

theorem ell_vwc2 (f : Frame x z l r) {j k : Z} (h : j ≠ k) :
    ell x (fun i => cw x i * vel x (z j) i^2) (z k) =
    (rho x (z k) - rho x (z j)) / (z j-z k)^2 := by
  unfold ell
  simp_rw [mul_comm (vel x (z k) _) (_ * _)]
  exact cw_mix2 f h

theorem cw_cube (f : Frame x z l r) (j : Z) :
    2 * ell x (fun i => cw x i * vel x (z j) i^2) (z j) =
    rho x (z j) * norm2 x (z j) := by
  rw [norm2, ← cw_three f]
  congr 1
  exact sum_congr rfl fun i _ => by ring

theorem frame_qq (f : Frame x z l r) (j : Z) :
    gramQ x (z j) (z j) = (1-beta x z j) * invR x (z j) +
    ∑ k, kernelK x z j k * invR x (z k) := by
  let a := fun i => cw x i * vel x (z j) i^2
  let b := vwc x (z j)
  let D := fun k => 2 * (mass x (z k) * rho x (z k) * ell x a (z k)) -
                     mass x (z k) * ell x b (z k) * ell x b (z k)
  let E := fun k => kernelK x z j k * invR x (z k) -
                     kernelK x z j k * invR x (z j)
  have e1 : gramQ x (z j) (z j) = ∑ i, cw x i * a i := by
    unfold gramQ
    refine sum_congr rfl ?_
    intro i _
    dsimp [a]
    rw [← cw_sq]
    ring
  have e2 : gramQ x (z j) (z j) = ∑ i, b i * b i := by
    unfold gramQ
    refine sum_congr rfl ?_
    intro i _
    dsimp [b, vwc]
    rw [← cw_sq]
    ring
  have eb : ∑ i, b i = rho x (z j) := cw_one f j
  rw [cw_dot f j] at e1
  rw [frame_dot f, eb] at e2
  have e3 : (∑ k, D k) = gramQ x (z j) (z j) +
      invR x (z j) / (Fintype.card ι : ℝ) := by
    simp only [D, sum_sub_distrib, ← mul_sum, ← rho_sq x (z j)]
    rw [← e1, pow_two]
    linarith only [e2]
  have hdiag : D j = invR x (z j) := by
    dsimp only [D, a, b]
    rw [ell_vwc f, sub_self, zero_div, mul_zero, sub_zero,
        mul_left_comm, cw_cube f, ← rho_sq]
    have h := congrArg (fun u => rho x (z j)^2*u) (mass_norm f j)
    linarith only [h]
  have hoff (k : Z) (hk : j ≠ k) : D k = E k := by
    dsimp only [D, E, a, b, kernelK]
    rw [ell_vwc f, ell_vwc2 f hk, ← rho_sq, ← rho_sq]
    have hne := sub_ne_zero.mpr (f.zeros.ne hk)
    field_simp
    ring
  rw [diag_split D E j (by simp [E]) hoff, hdiag] at e3
  simp only [E, sum_sub_distrib, ← sum_mul] at e3
  unfold beta
  simp only [div_eq_mul_inv] at e3 ⊢
  linarith only [e3]

end Residue

open Residue
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem Frame.expansions (f : Frame x z l r) : Expansions x z :=
  ⟨frame_th f, frame_be f, frame_gg f, frame_qq f, frame_p3 f, frame_p4 f⟩

end Nodes1131
