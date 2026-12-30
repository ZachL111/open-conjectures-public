import Parseval

noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

def lap (w : ι → ι → ℝ) (a : ι → ℝ) (i : ι) : ℝ :=
  ∑ j, w i j * (a i - a j)

theorem Frame.veldiff (f : Frame x z l r) (j : Z) (i k : ι) :
    vel x (z j) i - vel x (z j) k =
    (x i - x k) * vel x (z j) i * vel x (z j) k := by
  have hi := sub_ne_zero.mpr (f.sep j i)
  have hk := sub_ne_zero.mpr (f.sep j k)
  unfold vel
  field_simp
  ring

omit [Fintype ι] in
theorem medge_symm (x b : ι → ℝ) (i k : ι) :
    medge x b i k = medge x b k i := by
  unfold medge
  rw [← neg_div_neg_eq, neg_sub, neg_sub]

theorem Frame.lapM (f : Frame x z l r) (b : ι → ℝ) (i : ι) (j : Z) :
    lap (medge x b) (vel x (z j)) i = ell x b (z j) * vel x (z j) i := by
  have h : ∀ k, medge x b i k * (vel x (z j) i - vel x (z j) k) =
      vel x (z j) k * (b k - b i) * vel x (z j) i := by
    intro k
    by_cases he : k = i
    · simp [he]
    rw [f.veldiff, medge_symm]
    unfold medge
    have hne := sub_ne_zero.mpr (f.nodes.ne (Ne.symm he))
    field_simp
  unfold lap
  simp_rw [h]
  rw [← Finset.sum_mul]
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  rw [← Finset.sum_mul, f.crit]
  simp [ell]

theorem Frame.spectral [DecidableEq ι] (f : Frame x z l r) (b : ι → ℝ) (i k : ι) :
    (if i = k then mu x b i else -medge x b i k) =
    ∑ j, mass x (z j) * ell x b (z j) * vel x (z j) i * vel x (z j) k := by
  let w : ι → ℝ := fun a => (if i = a then mu x b i else 0) - medge x b i a
  have hs : ∑ a, w a = 0 := by
    simp [w, Finset.sum_sub_distrib, mu]
  have he (j : Z) : ell x w (z j) = ell x b (z j) * vel x (z j) i := by
    rw [← f.lapM b i j]
    simp only [ell, lap, w, mul_sub, Finset.sum_sub_distrib]
    simp [mul_ite, mu, ← Finset.sum_mul, mul_comm]
  have h := f.parseval w k
  rw [hs, zero_div, zero_add] at h
  simp_rw [he, ← mul_assoc] at h
  rw [← h]
  by_cases hi : i = k <;> simp [hi,w,medge]
