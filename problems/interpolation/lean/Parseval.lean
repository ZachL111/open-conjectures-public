import Nodes
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem Frame.pos (f : Frame x z l r) (j : Z) :
    0 < ∑ i, vel x (z j) i ^ 2 := by
  apply Finset.sum_pos' (fun i _ => sq_nonneg _)
  exact ⟨l, Finset.mem_univ _, sq_pos_of_ne_zero
    (div_ne_zero one_ne_zero (sub_ne_zero.mpr (f.sep j l)))⟩

theorem Frame.orth (f : Frame x z l r) (j k : Z) (hjk : j ≠ k) :
    ∑ i, vel x (z j) i * vel x (z k) i = 0 := by
  have e : ∀ i, vel x (z j) i * vel x (z k) i =
      (vel x (z k) i - vel x (z j) i) / (z j - z k) := by
    intro i
    have hj := sub_ne_zero.mpr (f.sep j i)
    have hk := sub_ne_zero.mpr (f.sep k i)
    have h := sub_ne_zero.mpr (f.zeros.ne hjk)
    unfold vel
    field_simp
    ring
  simp_rw [e, div_eq_mul_inv]
  rw [← Finset.sum_mul, Finset.sum_sub_distrib, f.crit, f.crit]
  simp


private def reconstruct (x : ι → ℝ) (z : Z → ℝ) :
    ℝ × (Z → ℝ) →ₗ[ℝ] (ι → ℝ) where
  toFun a i := a.1 + ∑ k, mass x (z k) * a.2 k * vel x (z k) i
  map_add' a b := by
    funext i
    simp [mul_add, add_mul, Finset.sum_add_distrib]
    ring
  map_smul' c a := by
    funext i
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul,
      RingHom.id_apply, mul_add, Finset.mul_sum]
    congr 1
    apply Finset.sum_congr rfl
    intros
    ring

private def encode (x : ι → ℝ) (z : Z → ℝ) (v : ι → ℝ) : ℝ × (Z → ℝ) :=
  ((∑ i, v i) / (Fintype.card ι : ℝ), fun k => ell x v (z k))



private theorem reconstructL (f : Frame x z l r) :
    Function.LeftInverse (encode x z) (reconstruct x z) := by
  classical
  intro a
  have hn : (Fintype.card ι : ℝ) ≠ 0 := by rw [f.card]; positivity
  change encode x z (fun i => a.1 + ∑ k, mass x (z k) * a.2 k * vel x (z k) i) = a
  ext
  · simp only [encode, Finset.sum_add_distrib]
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum, f.crit]
    simp
    field_simp
  · rename_i j
    simp only [encode, ell, mul_add, Finset.mul_sum, Finset.sum_add_distrib]
    rw [← Finset.sum_mul, f.crit, zero_mul, zero_add, Finset.sum_comm]
    simp_rw [mul_left_comm (vel x (z j) _) (mass x _ * _) _, ← Finset.mul_sum]
    rw [Finset.sum_eq_single j]
    · simp_rw [← sq]
      unfold mass
      have hp := f.pos j
      field_simp
    · intro k _ h
      rw [f.orth j k (Ne.symm h), mul_zero]
    · simp


theorem Frame.parseval (f : Frame x z l r) (a : ι → ℝ) (i : ι) :
    a i = (∑ j, a j)/(Fintype.card ι : ℝ) +
           ∑ k, mass x (z k) * ell x a (z k) * vel x (z k) i := by
  have h := reconstructL f
  have d : Module.finrank ℝ (ℝ × (Z → ℝ)) = Module.finrank ℝ (ι → ℝ) := by
    rw [Module.finrank_prod, Module.finrank_pi, Module.finrank_pi, f.card,
      Module.finrank_self, add_comm]
  have s : Function.Surjective (reconstruct x z) :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank d).mp h.injective
  obtain ⟨v, rfl⟩ := s a
  change _ = (reconstruct x z) (encode x z (reconstruct x z v)) i
  rw [h v]
