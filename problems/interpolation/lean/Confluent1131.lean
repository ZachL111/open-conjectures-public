import Expansions1131

/-! A divided-difference identity replacing comparison of finite parts
of the partial fraction expansion at the critical nodes. -/
noncomputable section
open Finset
namespace Nodes1131
namespace Residue
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

def sigma (x : ι → ℝ) (i : ι) : ℝ := ∑ u, 1 / (x i - x u)

private theorem diff_id {a b d e t : ℝ} (ha : a-d=t*a*d) (hb : b-e=t*b*e) :
    b^2*a - e^2*d = t*(b*a*e*d + b^2*a*e + b*e^2*d) := by
  calc
    _ = (b-e)*(b*a+e*d) + b*e*(a-d) := by ring
    _ = _ := by rw [ha,hb]; ring

-- The coefficient at a critical point is an ordinary sum over all
-- nodes of a product of resolvents and a first divided difference.
def kernelTerm (x : ι → ℝ) (a b : ι → ℝ) (i : ι) : ℝ :=
  nodeQ x i * b i^2 * (a i^2 + 2 * (b i - sigma x i) * a i)

private def piece (x : ι → ℝ) (a b : ι → ℝ) (i u : ι) : ℝ :=
  (cw x i * b i * a i) * (cw x u * b u * a u) +
  (cw x i * b i^2 * a i) * (cw x u * b u) +
  (cw x i * b i) * (cw x u * b u^2 * a u)

private def part (x : ι → ℝ) (a b : ι → ℝ) (i u : ι) : ℝ :=
  cw x i * b i^2 * a i * (cw x u / (x i-x u))

private def diag (x : ι → ℝ) (a b : ι → ℝ) (i : ι) : ℝ :=
  nodeQ x i * b i^2 * (a i^2 + 2*b i*a i)

private theorem part_decomp (hx : Function.Injective x) (a b : ι → ℝ)
    (ha : ∀ i u, a i - a u = (x i - x u) * a i * a u)
    (hb : ∀ i u, b i - b u = (x i - x u) * b i * b u) (i u : ι) :
    piece x a b i u = (if i=u then diag x a b i else 0) +
                       part x a b i u + part x a b u i := by
  by_cases h : i=u
  · subst u
    simp only [piece, diag, part, if_pos, sub_self, div_zero, ← cw_sq]
    ring
  rw [if_neg h, zero_add]
  have he := diff_id (ha i u) (hb i u)
  have hne := sub_ne_zero.mpr (hx.ne h)
  calc
    _ = cw x i * cw x u * ((b i^2*a i - b u^2*a u)/(x i-x u)) := by
      rw [he, mul_div_cancel_left₀ _ hne]
      unfold piece
      ring
    _ = _ := by
      unfold part
      rw [show x u - x i = -(x i - x u) by ring, div_neg]
      ring

private theorem part_row (hx : Function.Injective x) (a b : ι → ℝ) (i : ι) :
    kernelTerm x a b i = diag x a b i + (∑ u, part x a b i u) +
      (∑ u, part x a b i u) := by
  unfold kernelTerm diag part
  rw [← mul_sum, cw_endpoint hx, ← cw_sq]
  unfold sigma
  ring

theorem confluent (hx : Function.Injective x) (a b : ι → ℝ)
    (ha : ∀ i u, a i - a u = (x i - x u) * a i * a u)
    (hb : ∀ i u, b i - b u = (x i - x u) * b i * b u) :
    (∑ i, kernelTerm x a b i) = (∑ i, cw x i * b i * a i)^2 +
    2 * (∑ i, cw x i * b i) * ∑ i, cw x i * b i^2 * a i := by
  calc
    _ = ∑ i, ∑ u, piece x a b i u := by
      simp_rw [part_row hx a b, part_decomp hx a b ha hb, sum_add_distrib]
      simp only [sum_ite_eq, mem_univ, if_true]
      rw [sum_comm (f := fun i u => part x a b u i)]
    _ = _ := by
      simp only [piece, sum_add_distrib, ← sum_mul_sum]
      ring


theorem kernel_at [DecidableEq Z] (f : Frame x z l r) (j k : Z) :
    mass x (z k) * (∑ i, kernelTerm x (vel x (z j)) (vel x (z k)) i) =
      (if j=k then invR x (z j) else 0) +
      kernelK x z j k * (invR x (z j)-invR x (z k)) := by
  rw [confluent f.nodes _ _ (f.veldiff j) (f.veldiff k), cw_mix f, cw_one f]
  by_cases e : j=k
  · subst k
    simp only [sub_self, zero_div, zero_pow (by decide : 2 ≠ 0), zero_add, if_pos,
      mul_zero, add_zero]
    have h : (∑ i, cw x i * vel x (z j) i^2 * vel x (z j) i) =
        ∑ i, cw x i * vel x (z j) i^3 :=
      sum_congr rfl fun i _ => by ring
    rw [h, mul_assoc (2:ℝ), mul_left_comm (2:ℝ), cw_three f, ← rho_sq]
    have he := congrArg (fun u => rho x (z j)^2*u) (mass_norm f j)
    unfold norm2 at he
    linarith only [he]
  · have d := sub_ne_zero.mpr (f.zeros.ne (Ne.symm e))
    have d' := sub_ne_zero.mpr (f.zeros.ne e)
    rw [if_neg e, zero_add, cw_mix2 f (Ne.symm e), ← rho_sq, ← rho_sq, kernelK]
    rw [sub_sq_comm (z j) (z k)]
    field_simp
    ring

theorem kernel_sum (f : Frame x z l r) (b : ι → ℝ) (j : Z) :
    (∑ k, mass x (z k) * ell x b (z k) *
      ∑ i, kernelTerm x (vel x (z j)) (vel x (z k)) i) =
    ell x b (z j) * invR x (z j) +
    ∑ k, kernelK x z j k * ell x b (z k) * (invR x (z j)-invR x (z k)) := by
  classical
  have h (k : Z) :
      mass x (z k) * ell x b (z k) *
      (∑ i, kernelTerm x (vel x (z j)) (vel x (z k)) i) =
      (if j = k then ell x b (z k) * invR x (z j) else 0) +
      kernelK x z j k * ell x b (z k) * (invR x (z j)-invR x (z k)) := by
    rw [mul_comm (mass x (z k)) _, mul_assoc, kernel_at f j k]
    split <;> ring
  simp_rw [h]
  rw [sum_add_distrib, Fintype.sum_ite_eq]

end Residue
end Nodes1131
