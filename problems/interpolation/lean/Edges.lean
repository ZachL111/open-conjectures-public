import Stationary

noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

def energyB (x b u v : ι → ℝ) : ℝ :=
  ∑ i, nodeQ x i * ∑ j ∈ Finset.univ.erase i, ∑ k ∈ Finset.univ.erase i,
    medge x b j k * (slope x u i j - slope x u i k) *
      (slope x v i j - slope x v i k)

def edgeB (x b u v : ι → ℝ) (i : ι) : ℝ :=
  ∑ k, medge x b i k * (u i - u k) * (v i - v k)

omit [DecidableEq ι] in
theorem edgeB_lap (x b u v : ι → ℝ) (i : ι) :
    edgeB x b u v i = u i * lap (medge x b) v i + v i * lap (medge x b) u i -
      lap (medge x b) (fun k => u k * v k) i := by
  simp only [edgeB, lap, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring


omit [DecidableEq ι] in
theorem edgeB_sum (x b u v : ι → ℝ) :
    ∑ i, edgeB x b u v i = 2 * ∑ i, u i * lap (medge x b) v i := by
  let F i k := u i * (medge x b i k * (v i - v k))
  have e i : edgeB x b u v i = (∑ k, F i k) + ∑ k, F k i := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    simp only [F, medge_symm x b j i]
    ring
  simp_rw [e]
  rw [Finset.sum_add_distrib, Finset.sum_comm (f := fun i k => F k i), ← two_mul]
  simp [lap, F, Finset.mul_sum]

theorem erase_two (H : ι → ι → ℝ) (i : ι)
    (hs : ∀ j k, H j k = H k j) (h0 : H i i = 0) :
    ∑ j ∈ Finset.univ.erase i, ∑ k ∈ Finset.univ.erase i, H j k =
    (∑ j, ∑ k, H j k) - 2 * ∑ k, H i k := by
  have step (j) := Finset.sum_erase_eq_sub (s := Finset.univ) (f := H j) (Finset.mem_univ i)
  simp_rw [step]
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ i), Finset.sum_sub_distrib,h0,sub_zero]
  simp_rw [hs _ i]
  ring

omit [DecidableEq ι] in
theorem Frame.edgeBcross (f : Frame x z l r) (b : ι → ℝ)
    (i : ι) (j k : Z) (hjk : j ≠ k) :
    edgeB x b (vel x (z j)) (vel x (z k)) i =
      (ell x b (z k) * vel x (z j) i - ell x b (z j) * vel x (z k) i) /
        (z k - z j) := by
  have hz := sub_ne_zero.mpr (f.zeros.ne hjk.symm)
  have h (a) : vel x (z j) a * vel x (z k) a =
        (vel x (z j) a - vel x (z k) a) / (z k - z j) := by
    have hj := sub_ne_zero.mpr (f.sep j a)
    have hk := sub_ne_zero.mpr (f.sep k a)
    unfold vel
    field_simp
    ring
  have g : lap (medge x b) (fun a => vel x (z j) a * vel x (z k) a) i =
      (lap (medge x b) (vel x (z j)) i -
       lap (medge x b) (vel x (z k)) i) / (z k - z j) := by
    simp only [lap, h, ← Finset.sum_sub_distrib, div_eq_mul_inv, Finset.sum_mul]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [edgeB_lap, g, f.lapM, f.lapM]
  linear_combination (ell x b (z k) + ell x b (z j)) * h i


omit [DecidableEq ι] in
theorem Frame.slopeV (f : Frame x z l r) (j : Z) {i k : ι} (h : k ≠ i) :
    slope x (vel x (z j)) i k = vel x (z j) i * vel x (z j) k := by
  unfold slope
  rw [f.veldiff]
  have hd := sub_ne_zero.mpr (f.nodes.ne h.symm)
  field_simp

theorem Frame.cross (f : Frame x z l r) (b : ι → ℝ) (j k : Z) (hjk : j ≠ k) :
    energyB x b (vel x (z j)) (vel x (z k)) =
    -2 / (z k - z j)^2 *
      (ell x b (z k) * (gramQ x (z j) (z j) - gramQ x (z j) (z k)) +
       ell x b (z j) * (gramQ x (z k) (z k) - gramQ x (z j) (z k))) := by
  let H (a c : ι) := medge x b a c * (vel x (z j) a - vel x (z j) c) *
      (vel x (z k) a - vel x (z k) c)
  have sym a c : H a c = H c a := by
    dsimp [H]
    rw [medge_symm x b c a]
    ring
  have zero : (∑ i, ∑ a, H i a) = 0 := by
    change ∑ i, edgeB x b (vel x (z j)) (vel x (z k)) i = 0
    rw [edgeB_sum]
    simp_rw [f.lapM, mul_left_comm (vel x _ _) (ell x _ _) _]
    rw [← Finset.mul_sum, f.orth j k hjk, mul_zero, mul_zero]
  unfold energyB
  conv_rhs => simp only [gramQ, ← Finset.sum_sub_distrib, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl ?_
  intro i _
  have g :
      (∑ a ∈ Finset.univ.erase i, ∑ c ∈ Finset.univ.erase i,
        medge x b a c *
          (slope x (vel x (z j)) i a - slope x (vel x (z j)) i c) *
          (slope x (vel x (z k)) i a - slope x (vel x (z k)) i c)) =
      vel x (z j) i * vel x (z k) i *
        (∑ a ∈ Finset.univ.erase i, ∑ c ∈ Finset.univ.erase i, H a c) := by
    simp only [Finset.mul_sum]
    refine Finset.sum_congr rfl fun a ha => Finset.sum_congr rfl fun c hc => ?_
    have haq := (Finset.mem_erase.mp ha).1
    have hcq := (Finset.mem_erase.mp hc).1
    rw [f.slopeV j haq, f.slopeV j hcq, f.slopeV k haq, f.slopeV k hcq]
    dsimp [H]
    ring
  have h0 : H i i = 0 := by simp [H]
  have hi : (∑ c, H i c) = edgeB x b (vel x (z j)) (vel x (z k)) i := rfl
  rw [g, erase_two H i sym h0, zero, hi, f.edgeBcross b i j k hjk]
  have hv : vel x (z j) i * vel x (z k) i =
      (vel x (z j) i - vel x (z k) i) / (z k - z j) := by
    have hj := sub_ne_zero.mpr (f.sep j i)
    have hk := sub_ne_zero.mpr (f.sep k i)
    have hz := sub_ne_zero.mpr (f.zeros.ne hjk.symm)
    unfold vel
    field_simp
    ring
  rw [hv, div_eq_mul_inv (-2 : ℝ), ← inv_pow]
  ring
