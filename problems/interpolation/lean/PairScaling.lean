import LocalBound
import PairScalar

noncomputable section
namespace Nodes1131.Dual
open Finset
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}
variable {i j : Z}

/-- The signed affine rescaling sends i to −1 and j to zero. -/
def t (z : Z → ℝ) (i j k : Z) : ℝ := (z j - z k) / (z j - z i)
def H (x : ι → ℝ) (z : Z → ℝ) (i j k : Z) : ℝ := mass x (z k)/(z j - z i)^2
def T (x : ι → ℝ) (z : Z → ℝ) (i j k : Z) : ℝ := theta x z k/(z j - z i)
def R (x : ι → ℝ) (z : Z → ℝ) (j k : Z) : ℝ := invR x (z k) / invR x (z j)
def D (x : ι → ℝ) (z : Z → ℝ) (l r : ι) (j k : Z) : ℝ :=
  endD (x l) (x r) (z k) / endD (x l) (x r) (z j)
def leftVal (x : ι → ℝ) (z : Z → ℝ) (l r : ι) (i j : Z) : ℝ :=
  (z j - z i) / (z j - if z i < z j then x l else x r)
def rightVal (x : ι → ℝ) (z : Z → ℝ) (l r : ι) (i j : Z) : ℝ :=
  (z j - z i) / ((if z i < z j then x r else x l) - z j)

private theorem shift {a b u : ℝ} (h : b - a ≠ 0) :
    1 - (b-u)/(b-a) = (u-a)/(b-a) := by
  field_simp
  ring

private theorem scale_sq {d : ℝ} (hd : d ≠ 0) (h u : ℝ) :
    h/d^2 * (1/(u/d)^2) = h/u^2 := by
  rw [← mul_div_assoc, mul_one, div_pow, div_div_div_cancel_right₀ (pow_ne_zero 2 hd)]

private theorem scale_one {d : ℝ} (hd : d ≠ 0) (h u : ℝ) :
    h/d^2 * (1/(u/d)) = h/u/d := by
  rw [← mul_div_assoc, mul_one, sq, ← div_div, div_div_div_cancel_right₀ hd]
  ring

omit [Fintype Z] in
theorem t_inj (hz : Function.Injective z) (hij : i ≠ j) :
    Function.Injective (t z i j) := by
  intro k w h
  have hd := sub_ne_zero.mpr (hz.ne (Ne.symm hij))
  unfold t at h
  have h' := congrArg (fun a => a * (z j - z i)) h
  simp only [div_mul_cancel₀ _ hd] at h'
  exact hz (sub_right_inj.mp h')

omit [Fintype Z] in
theorem t_eq (hz : Function.Injective z) (hij : i ≠ j) (k : Z) :
    (z k - z i) / (z j - z i) = 1 - t z i j k :=
  (shift (sub_ne_zero.mpr (hz.ne (Ne.symm hij)))).symm

omit [Fintype Z] in
theorem K_eq (hz : Function.Injective z) (hij : i ≠ j) (k : Z) :
    H x z i j k * (1 / t z i j k ^ 2) = kernelK x z j k :=
  scale_sq (sub_ne_zero.mpr (hz.ne (Ne.symm hij))) _ _

theorem T_eq (hz : Function.Injective z) (hij : i ≠ j) :
    T x z i j j = H x z i j j * ∑ k, 1 / t z i j k := by
  have hd := sub_ne_zero.mpr (hz.ne (Ne.symm hij))
  unfold T theta
  rw [mul_sum, mul_sum, div_eq_mul_inv, sum_mul]
  apply sum_congr rfl
  intro k _
  unfold H t
  rw [scale_one hd]
  ring


variable [DecidableEq ι]

theorem rationalSum (f : Frame x z l r) (e : Expansions x z) (hij : i ≠ j) :
    (∑ k, H x z i j k * b (t z i j k)) = beta x z j - T x z i j j + T x z i j i := by
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  have he : ∀ k, H x z i j k * b (t z i j k) =
      kernelK x z j k +
      mass x (z k)/(z j - z k)/(z j - z i) -
      mass x (z k)/(z i - z k)/(z j - z i) := by
    intro k
    unfold b
    rw [mul_add, mul_add, K_eq f.zeros hij, ← t_eq f.zeros hij]
    unfold H t
    rw [scale_one hd, scale_one hd, ← neg_sub (z i) (z k), div_neg, neg_div]
    ring
  simp_rw [he]
  rw [sum_sub_distrib, sum_add_distrib]
  unfold T beta
  rw [e.th j, e.th i]
  simp only [div_eq_mul_inv, ← sum_mul]
  have hn : (Fintype.card ι : ℝ) ≠ 0 := by
    have : Nonempty ι := ⟨l⟩
    exact_mod_cast Fintype.card_ne_zero
  field_simp
  ring

private theorem cross (f : Frame x z l r) (hij : i ≠ j) :
    gramQ x (z i) (z j) = (gfun x (z i) - gfun x (z j)) / (z j - z i) := by
  unfold gramQ gfun
  rw [← sum_sub_distrib, div_eq_mul_inv, sum_mul]
  apply sum_congr rfl
  intro k _
  have hi := sub_ne_zero.mpr (f.sep i k)
  have hj := sub_ne_zero.mpr (f.sep j k)
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  unfold vel
  field_simp
  ring

omit [DecidableEq ι] in
private theorem coeff (f : Frame x z l r) (hij : i ≠ j) (k : Z) :
    H x z i j k * c (t z i j k) =
      kernelK x z i k +
      mass x (z k)/(z j - z k)/(z j - z i) -
      mass x (z k)/(z i - z k)/(z j - z i) := by
  have hd := sub_ne_zero.mpr (f.zeros.ne (Ne.symm hij))
  unfold c
  rw [mul_add, mul_add, ← t_eq f.zeros hij]
  unfold H t kernelK
  rw [scale_sq hd, scale_one hd, scale_one hd, sub_sq_comm (z k) (z i),
    ← neg_sub (z i) (z k), div_neg, neg_div]
  ring

/-- Comparison coefficients after a signed affine change of scale. -/
theorem comparisonEq (f : Frame x z l r) (e : Expansions x z) (hij : i ≠ j) :
    (gramQ x (z i) (z i) - gramQ x (z i) (z j)) / invR x (z j) =
    (1 - beta x z i - T x z i j i) * R x z j i + T x z i j j +
      ∑ k, H x z i j k * c (t z i j k) * R x z j k := by
  have he : ∀ k, H x z i j k * c (t z i j k) * R x z j k =
      (kernelK x z i k * invR x (z k) +
       mass x (z k) * invR x (z k)/(z j - z k)/(z j - z i) -
       mass x (z k) * invR x (z k)/(z i - z k)/(z j - z i)) / invR x (z j) := by
    intro k
    rw [coeff f hij k]
    unfold R
    ring
  simp_rw [he]
  rw [cross f hij, e.qq i, e.gg i, e.gg j]
  unfold R T
  simp only [div_eq_mul_inv, ← sum_mul, sum_sub_distrib, sum_add_distrib]
  have hrj := (f.r_pos j).ne'
  field_simp
  ring

/-- Positivity of the i coefficient before invoking any moment inequality. -/
theorem i_positive (f : Frame x z l r) (e : Expansions x z) :
    0 < 1 - beta x z i - T x z i j i + H x z i j i := by
  let S := ∑ k, 1 / (z i - z k)
  let W := ∑ k, 1 / (z i - z k)^2
  have hw : 0 ≤ W := sum_nonneg (fun k _ => div_nonneg zero_le_one (sq_nonneg _))
  have hn := mul_nonneg (f.h_pos i).le
    (add_nonneg (add_nonneg (sq_nonneg (S-1/(z j-z i))) (sq_nonneg (1/(z j-z i)))) hw)
  rw [e.be i]
  unfold H T theta
  unfold S W at hn
  rw [show mass x (z i) / (z j - z i)^2 =
      mass x (z i)*(1/(z j-z i))^2 by rw [div_pow, one_pow]; ring,
      show (mass x (z i) * ∑ k, 1/(z i-z k))/(z j-z i) =
      mass x (z i) * (∑ k, 1/(z i-z k)) * (1/(z j-z i)) by ring]
  linarith only [hn]

end Nodes1131.Dual
end
