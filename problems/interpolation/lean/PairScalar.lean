import PairInput
noncomputable section
namespace Nodes1131.Dual

def c (t : ℝ) : ℝ := 1/(1-t)^2 + 1/t + 1/(1-t)
def b (t : ℝ) : ℝ := 1/t^2 + 1/t + 1/(1-t)
def B (α γ : ℝ) : ℝ := 1/(2-α+γ)

@[simp] theorem c_zero : c 0 = 2 := by norm_num [c]
@[simp] theorem c_one : c 1 = 1 := by norm_num [c]
@[simp] theorem b_zero : b 0 = 1 := by norm_num [b]
@[simp] theorem b_one : b 1 = 2 := by norm_num [b]

theorem c_nonneg {t : ℝ} (ht : 0 ≤ t) : 0 ≤ c t := by
  by_cases h0 : t = 0
  · rw [h0, c_zero]; norm_num
  by_cases h1 : 1 = t
  · rw [← h1, c_one]; norm_num
  have ht1 := sub_ne_zero.mpr h1
  have hc : c t = 1 / (t * (1-t)^2) := by
    unfold c
    field_simp
    ring
  rw [hc]
  positivity

theorem B_pos {α γ : ℝ} (hα : α < 1) (hγ : 0 < γ) : 0 < B α γ :=
  one_div_pos.mpr (by linarith)

theorem B_lt {α γ : ℝ} (hα : α < 1) (hγ : 0 < γ) : B α γ < 1 := by
  unfold B
  rw [div_lt_iff₀ (show 0 < 2-α+γ by linarith)]
  linarith

theorem B_eq {α γ : ℝ} (hα : α < 1) (hγ : 0 < γ) :
    (2-α+γ)*B α γ = 1 :=
  mul_one_div_cancel (show 2-α+γ ≠ 0 by linarith)

/-- For each ordinary point the rational comparison is a single square.
No choice of a square-root branch or of the sign of 1−t is required. -/
theorem ordinary {α γ t δ ρ : ℝ} (hα0 : 0 < α) (hα : α < 1) (hγ : 0 < γ)
    (ht0 : t ≠ 0) (ht1 : t ≠ 1) (hδ : 0 < δ) (hρ : 0 < ρ)
    (he : δ * ((1-α*t)*(1+γ*t)) = 1) :
    2 * B α γ * b t ≤ c t * ρ + B α γ * (1/t^2) * (ρ + δ / ρ) := by
  let U := (1-α*t)*(1+γ*t)
  have hU : δ * U = 1 := he
  have hr : (t + B α γ * (1-t)^2) * ρ^2 -
      2 * B α γ * (1-t) * ρ + B α γ * δ * (1-t)^2 =
      B α γ * δ * (U * ρ - (1-t))^2 +
        B α γ * (1+α*γ)*t^2*ρ^2 := by
    have hb := B_eq hα hγ
    unfold U at hU ⊢
    linear_combination
      (-t*ρ^2) * hb + (B α γ * (2*ρ*(1-t)-((1-α*t)*(1+γ*t))*ρ^2)) * hU
  have hb := B_pos hα hγ
  have hu : 0 ≤ (t + B α γ * (1-t)^2) * ρ^2 -
      2 * B α γ * (1-t) * ρ + B α γ * δ * (1-t)^2 := by rw [hr]; positivity
  have ht' := sub_ne_zero.mpr (Ne.symm ht1)
  apply sub_nonneg.mp
  apply nonneg_of_mul_nonneg_left _ (show 0 < t^2 * (1-t)^2 * ρ from
    mul_pos (mul_pos (sq_pos_of_ne_zero ht0) (sq_pos_of_ne_zero ht')) hρ)
  refine le_trans hu (le_of_eq ?_)
  unfold b c
  field_simp
  ring

/-- Algebra at the special point i, after division by Hᵢ. -/
theorem special {α γ η δ ρ L p : ℝ} (hα0 : 0 < α) (hα : α < 1) (hγ : 0 < γ)
    (hη : η = γ/(1+γ)) (hρ : 0 < ρ) (he : δ * ((1-α)*(1+γ)) = 1)
    (hc : 0 < L + p^2 + p + 1)
    (hm : 0 < (2-η)*L + (1-η)*p^2 - (2+η)*p - 1 - 2*η) :
    2 * B α γ * (2+p) ≤
    (L + p^2 + p + 1)*ρ + B α γ * (ρ + δ / ρ) := by
  have hb := B_pos hα hγ
  have hv : 0 < 1-α := by linarith
  have hw : 0 < 1+γ := by linarith
  have hu : 0 < 2-α+γ := by linarith
  have hd : B α γ * (2-η) ≤ δ := by
    have he' : δ = 1/((1-α)*(1+γ)) := (eq_div_iff (mul_pos hv hw).ne').mpr he
    rw [he', hη]
    unfold B
    field_simp
    linarith [mul_pos hα0 hγ]
  have hbe : 1-η ≤ B α γ * (2-η) := by
    rw [hη]
    unfold B
    field_simp
    linarith
  let A := L + p^2 + p + 1 + B α γ
  have hA : 0 < A := add_pos hc hb
  have hg : B α γ * (2+p)^2 ≤ A*δ := by
    apply le_trans _ (mul_le_mul_of_nonneg_left hd hA.le)
    rw [mul_left_comm A]
    apply mul_le_mul_of_nonneg_left _ hb.le
    unfold A
    linarith only [hm, hbe]
  have hh : 0 ≤ (A*ρ - B α γ*(2+p))^2 := sq_nonneg _
  have hh' := mul_le_mul_of_nonneg_left hg hb.le
  apply le_of_mul_le_mul_left _ (mul_pos hA hρ)
  rw [show A * ρ * ((L+p^2+p+1)*ρ + B α γ * (ρ + δ/ρ)) =
      (A*ρ)^2 + B α γ * A * δ from by unfold A; field_simp; ring]
  linarith only [hh, hh']

theorem special_coeff {α γ η δ ρ H Θ d L p : ℝ}
    (hα0 : 0 < α) (hα : α < 1) (hγ : 0 < γ)
    (hη : η = γ/(1+γ)) (hρ : 0 < ρ) (he : δ * ((1-α)*(1+γ)) = 1)
    (hH : 0 < H) (hc : 0 < d + H)
    (hΘ : Θ = -H*p) (hd : d + H = H*(L+p^2+p+1))
    (hm : 0 < (2-η)*L + (1-η)*p^2 - (2+η)*p - 1 - 2*η) :
    2 * B α γ * (2*H-Θ) ≤ (d+H)*ρ + B α γ*H*(ρ + δ/ρ) := by
  rw [hd] at hc
  have hcp := pos_of_mul_pos_right hc hH.le
  have h := mul_le_mul_of_nonneg_left (special hα0 hα hγ hη hρ he hcp hm) hH.le
  rw [hΘ, hd]
  linarith only [h]

end Nodes1131.Dual
end
