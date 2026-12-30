import Spectral1131
import Barycentric

/-! Relations for the third and fourth moments and the two low-order
coefficients of the logarithmic derivative inverse, by Parseval. -/
noncomputable section
open Finset
namespace Nodes1131
namespace Residue
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

def norm2 (x : ι → ℝ) (t : ℝ) := ∑ i, vel x t i^2

theorem mass_norm (f : Frame x z l r) (j : Z) :
    mass x (z j) * norm2 x (z j) = 1 := by
  exact one_div_mul_cancel (f.pos j).ne'

theorem mass_ne (f : Frame x z l r) (j : Z) :
    mass x (z j) ≠ 0 := one_div_ne_zero (f.pos j).ne'

theorem card_ne (f : Frame x z l r) : (Fintype.card ι : ℝ) ≠ 0 := by
  rw [f.card]
  positivity

theorem diag_split (a b : Z → ℝ) (j : Z) (hb : b j = 0)
    (hoff : ∀ k, j ≠ k → a k = b k) :
    ∑ k, a k = a j + ∑ k, b k := by
  classical
  rw [← add_sum_erase univ a (mem_univ j), ← add_sum_erase univ b (mem_univ j), hb, zero_add]
  congr 1
  exact sum_congr rfl fun k hk => hoff k (mem_erase.mp hk).1.symm

theorem frame_dot (f : Frame x z l r) (a b : ι → ℝ) :
    (∑ i, a i * b i) = (∑ i, a i) * (∑ i, b i) / (Fintype.card ι : ℝ) +
       ∑ k, mass x (z k) * ell x a (z k) * ell x b (z k) := by
  calc
    _ = ∑ i, ((∑ u, a u)/(Fintype.card ι : ℝ) +
            ∑ k, mass x (z k) * ell x a (z k) * vel x (z k) i) * b i :=
      sum_congr rfl (fun i _ => congrArg (· * b i) (f.parseval a i))
    _ = _ := by
      simp only [add_mul, sum_add_distrib, sum_mul]
      rw [← mul_sum, sum_comm]
      congr 1
      · rw [← sum_mul]
        ring
      · refine sum_congr rfl ?_
        intro k _
        simp only [ell, mul_sum, mul_assoc]

theorem diag_mass (f : Frame x z l r) (i : ι) :
    ∑ k, mass x (z k) * vel x (z k) i^2 = 1 - 1/(Fintype.card ι : ℝ) := by
  classical
  have h := f.parseval (fun u => if u=i then 1 else 0) i
  simp [ell, mul_ite, mul_assoc] at h
  simp only [pow_two, one_div]
  linarith

theorem diag_average (f : Frame x z l r) (a : ι → ℝ) :
    (∑ k, mass x (z k) * ∑ i, a i * vel x (z k) i^2) =
    (∑ i, a i) * (1-1/(Fintype.card ι : ℝ)) := by
  simp only [mul_sum]
  rw [sum_comm, sum_mul]
  refine sum_congr rfl ?_
  intro i _
  rw [← diag_mass f i, mul_sum]
  exact sum_congr rfl (fun _ _ => by ring)

theorem v21 (f : Frame x z l r) {j k : Z} (h : j ≠ k) :
    (∑ i, vel x (z j) i^2 * vel x (z k) i) =
    norm2 x (z j) / (z k-z j) := by
  have e := weighted_diff f h (vel x (z j))
  rw [f.orth j k h, zero_sub] at e
  simp only [← sq] at e
  rw [e]
  unfold norm2
  rw [← neg_sub (z j) (z k), div_neg]
  ring

theorem v22 (f : Frame x z l r) {j k : Z} (h : j ≠ k) :
    (∑ i, vel x (z j) i^2 * vel x (z k) i^2) =
    (norm2 x (z j) + norm2 x (z k))/(z j-z k)^2 := by
  calc
    _ = ∑ i, ((vel x (z k) i)^2 - 2*(vel x (z j) i * vel x (z k) i) +
                  (vel x (z j) i)^2) * ((z j-z k)^2)⁻¹ := by
      refine sum_congr rfl ?_
      intro i _
      conv_lhs => rw [← mul_pow, vdiff f h i, div_pow, div_eq_mul_inv]
      ring
    _ = _ := by
      rw [← sum_mul, sum_add_distrib, sum_sub_distrib, ← mul_sum, f.orth j k h]
      simp [norm2, div_eq_mul_inv, add_comm]


theorem frame_p3 (f : Frame x z l r) (j : Z) :
    theta x z j = -(mass x (z j))^2 * ∑ i, vel x (z j) i^3 := by
  have he := diag_average f (vel x (z j))
  rw [f.crit, zero_mul] at he
  have h : (∑ k, mass x (z k) * ∑ i, vel x (z j) i * vel x (z k) i^2) =
      mass x (z j) * (∑ i, vel x (z j) i^3) + ∑ k, 1 / (z j - z k) := by
    rw [diag_split _ (fun k => 1/(z j-z k)) j (by simp)]
    · congr 2
      exact sum_congr rfl (fun _ _ => by ring)
    · intro k hne
      simp_rw [mul_comm (vel x (z j) _) (vel x (z k) _ ^ 2)]
      rw [v21 f hne.symm, ← mul_div_assoc, mass_norm f k]
  rw [h] at he
  unfold theta
  rw [show ∑ k, 1/(z j-z k) = -(mass x (z j) * ∑ i, vel x (z j) i^3) by linarith]
  ring

theorem frame_p4 (f : Frame x z l r) (j : Z) :
    beta x z j = mass x (z j)^2 * (∑ i, vel x (z j) i ^ 4) -
    mass x (z j)^3 * (∑ i, vel x (z j) i ^ 3)^2 := by
  let a := fun i => vel x (z j) i^2
  have hj : ell x a (z j) = ∑ i, vel x (z j) i^3 := by
    exact sum_congr rfl (fun _ _ => by dsimp [a]; ring)
  have h : (∑ k, mass x (z k) * ell x a (z k) * ell x a (z k)) =
      mass x (z j) * (∑ i, vel x (z j) i^3)^2 +
      ∑ k, norm2 x (z j)^2 * kernelK x z j k := by
    rw [diag_split _ (fun k => norm2 x (z j)^2 * kernelK x z j k) j
      (by simp [kernelK]), hj]
    · ring
    · intro k hne
      have hk : ell x a (z k) = norm2 x (z j)/(z k-z j) := by
        unfold ell
        simp_rw [a, mul_comm (vel x (z k) _) _]
        exact v21 f hne
      rw [hk, mul_assoc, ← sq, div_pow, sub_sq_comm (z k) (z j), kernelK]
      ring
  have he := frame_dot f a a
  have h4 : ∑ i, a i * a i = ∑ i, vel x (z j) i^4 :=
    sum_congr rfl fun i _ => by dsimp [a]; ring
  have h2 : ∑ i, a i = norm2 x (z j) := rfl
  rw [h4, h, ← mul_sum, h2] at he
  rw [he, beta]
  have m := (f.pos j).ne'
  change norm2 x (z j) ≠ 0 at m
  change (1 / (Fintype.card ι : ℝ) + _) =
    (1 / norm2 x (z j))^2 * (_ + ((1 / norm2 x (z j)) * _ + _)) -
    (1 / norm2 x (z j))^3 * _
  have n := card_ne f
  field_simp
  ring

theorem frame_be (f : Frame x z l r) (j : Z) :
    beta x z j = (1 - mass x (z j) *
      ((∑ k, 1 / (z j - z k))^2 + ∑ k, 1 / (z j - z k)^2)) / 2 := by
  let a := fun i => vel x (z j) i^2
  have he := diag_average f a
  let b := fun k => norm2 x (z j) * kernelK x z j k + 1 / (z j - z k)^2
  rw [diag_split _ b j (by simp [b, kernelK])] at he
  · have h4 : ∑ i, a i * vel x (z j) i ^2 = ∑ i, vel x (z j) i^4 :=
      sum_congr rfl fun i _ => by dsimp [a]; ring
    have h2 : ∑ i, a i = norm2 x (z j) := rfl
    simp only [h4, h2, b, sum_add_distrib, ← mul_sum] at he
    have h := congrArg (fun v => mass x (z j)*v) he
    rw [mul_add, mul_add, ← mul_assoc (mass x (z j)) (norm2 x (z j)), mass_norm f,
        ← mul_assoc (mass x (z j)) (norm2 x (z j)), mass_norm f] at h
    have hp := frame_p3 f j
    rw [theta] at hp
    have hm := mass_ne f j
    have hs : (∑ k, 1 / (z j - z k)) =
        -(mass x (z j) * ∑ i, vel x (z j) i ^ 3) := by
      apply mul_left_cancel₀ hm
      rw [hp]
      ring
    rw [hs]
    have h4' := frame_p4 f j
    unfold beta at *
    linarith only [h4', h]
  · intro k hne
    dsimp only [b, a]
    rw [v22 f hne, kernelK, ← mul_div_assoc, mul_add, mass_norm f]
    ring

theorem ell_x (f : Frame x z l r) (j : Z) :
    ell x x (z j) = -(Fintype.card ι : ℝ) := by
  have h (i : ι) : vel x (z j) i * x i = z j * vel x (z j) i - 1 := by
    have e := sub_ne_zero.mpr (f.sep j i)
    unfold vel
    field_simp
    ring
  unfold ell
  simp_rw [h]
  rw [sum_sub_distrib, ← mul_sum, f.crit]
  simp

theorem frame_th (f : Frame x z l r) (j : Z) :
    theta x z j =
    (z j - (∑ i, x i) / (Fintype.card ι : ℝ)) / (Fintype.card ι : ℝ) -
    ∑ k, mass x (z k) / (z j - z k) := by
  let a := fun i => vel x (z j) i^2
  have hp : (∑ i, a i * x i) = z j * norm2 x (z j) := by
    have hv (i : ι) : a i * x i = z j * (vel x (z j) i)^2 - vel x (z j) i := by
      have e := sub_ne_zero.mpr (f.sep j i)
      dsimp [a, vel]
      field_simp
      ring
    simp_rw [hv]
    rw [sum_sub_distrib, ← mul_sum, f.crit, sub_zero]
    rfl
  have he := frame_dot f a x
  have h2 : ∑ i, a i = norm2 x (z j) := rfl
  have hj : ell x a (z j) = ∑ i, vel x (z j) i^3 := by
    exact sum_congr rfl (fun _ _ => by dsimp [a]; ring)
  simp_rw [ell_x f] at he
  rw [hp, h2, ← sum_mul] at he
  let b := fun k => -(norm2 x (z j)) * (mass x (z k) / (z j - z k))
  rw [diag_split _ b j (by simp [b])] at he
  · simp only [hj, b, ← mul_sum] at he
    have h := congrArg (fun v => mass x (z j)*v) he
    rw [mul_left_comm, mass_norm f, mul_one, mul_add, ← mul_div_assoc,
        ← mul_assoc, mass_norm f, one_mul, ← mul_assoc, mul_add,
        ← mul_assoc (mass x (z j)) (-norm2 x (z j)), mul_neg (mass x (z j)), mass_norm f] at h
    rw [frame_p3 f j]
    have hn := card_ne f
    apply (mul_right_cancel₀ hn)
    rw [sub_mul, div_mul_cancel₀ _ hn]
    linarith only [h]
  · intro k hne
    have hk : ell x a (z k) = norm2 x (z j)/(z k-z j) := by
      unfold ell
      simp_rw [a, mul_comm (vel x (z k) _) _]
      exact v21 f hne
    dsimp only [b]
    rw [hk, ← neg_sub (z k) (z j), div_neg]
    ring
