import Nodes

/-! Finite partial fractions for a set of simple nodes, including
the first two confluent identities. Only finite sums are used. -/

noncomputable section
open Finset
namespace Nodes1131
namespace Residue
variable {ι Z : Type*} [DecidableEq ι]
variable {x : ι → ℝ}

def weight (x : ι → ℝ) (s : Finset ι) (i : ι) : ℝ :=
  1 / ∏ j ∈ s.erase i, (x i - x j)

theorem weight_ins {a i : ι} {s : Finset ι} (ha : a ∉ s) (hi : i ∈ s) :
    weight x (insert a s) i = weight x s i / (x i - x a) := by
  have h : a ≠ i := fun e => ha (e ▸ hi)
  have he : a ∉ s.erase i := fun hm => ha (mem_of_mem_erase hm)
  unfold weight
  rw [erase_insert_of_ne h, prod_insert he]
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

theorem weight_new {a : ι} {s : Finset ι} (ha : a ∉ s) :
    weight x (insert a s) a = 1 / ∏ i ∈ s, (x a - x i) := by
  rw [weight, erase_insert ha]

private theorem pf_step {a b t c : ℝ} (h : a ≠ b) (ha : t ≠ a) (hb : t ≠ b) :
    c / (b-a) / (t-b) = c / (t-b) / (t-a) - c / (a-b) / (t-a) := by
  have hh := sub_ne_zero.mpr h.symm
  have h' := sub_ne_zero.mpr h
  have hat := sub_ne_zero.mpr ha
  have hbt := sub_ne_zero.mpr hb
  field_simp
  ring

theorem partial_frac (hx : Function.Injective x) (s : Finset ι) (hs : s.Nonempty)
    (t : ℝ) (ht : ∀ i ∈ s, t ≠ x i) :
    (∑ i ∈ s, weight x s i / (t - x i)) = 1 / ∏ i ∈ s, (t - x i) := by
  induction s using Finset.induction_on generalizing t with
  | empty => simp at hs
  | @insert a s ha ih =>
    by_cases hs' : s.Nonempty
    · have hta := ht a (mem_insert_self a s)
      have ht' : ∀ i ∈ s, t ≠ x i := fun i hi => ht i (mem_insert_of_mem hi)
      have ha' : ∀ i ∈ s, x a ≠ x i :=
        fun i hi => hx.ne (fun e => ha (e ▸ hi))
      rw [sum_insert ha, prod_insert ha, weight_new ha]
      have he :
          (∑ i ∈ s, weight x (insert a s) i / (t-x i)) =
          (∑ i ∈ s, weight x s i / (t-x i)) * (t-x a)⁻¹ -
          (∑ i ∈ s, weight x s i / (x a-x i)) * (t-x a)⁻¹ := by
        rw [sum_mul, sum_mul, ← sum_sub_distrib]
        refine sum_congr rfl ?_
        intro i hi
        rw [weight_ins ha hi]
        simpa only [div_eq_mul_inv] using pf_step (c := weight x s i) (ha' i hi) hta (ht' i hi)
      rw [he, ih hs' t ht', ih hs' (x a) ha']
      simp only [div_eq_mul_inv, mul_inv_rev]
      ring
    · simp [not_nonempty_iff_eq_empty.mp hs', weight]

theorem sum_new_zero (hx : Function.Injective x) (s : Finset ι) (hs : s.Nonempty)
    (a : ι) (ha : a ∉ s) :
    (∑ i ∈ insert a s, weight x (insert a s) i) = 0 := by
  have ha' : ∀ i ∈ s, x a ≠ x i :=
    fun i hi => hx.ne (fun e => ha (e ▸ hi))
  rw [sum_insert ha, weight_new ha, ← partial_frac hx s hs _ ha', ← sum_add_distrib]
  refine sum_eq_zero ?_
  intro i hi
  rw [weight_ins ha hi, ← neg_sub (x i) (x a), div_neg]
  ring

private theorem power_step {a b t c : ℝ} (h : b ≠ a) (ha : t ≠ a) (hb : t ≠ b)
    (m : ℕ) :
    c / (b-a) * (1/(t-b))^(m+1) =
    (c * (1/(t-b))^(m+1) + c / (b-a) * (1/(t-b))^m) * (1/(t-a)) := by
  have hh := sub_ne_zero.mpr h
  have hat := sub_ne_zero.mpr ha
  have hbt := sub_ne_zero.mpr hb
  rw [pow_succ]
  generalize (1/(t-b))^m = u
  field_simp
  ring

private def mom (x : ι → ℝ) (s : Finset ι) (t : ℝ) (m : ℕ) : ℝ :=
  ∑ i ∈ s, weight x s i * vel x t i ^ m

private theorem mom_step (hx : Function.Injective x) {s : Finset ι} {a : ι} (ha : a ∉ s)
    (t : ℝ) (ht : ∀ i ∈ insert a s, t ≠ x i) (m : ℕ) :
    mom x (insert a s) t (m+1) =
      (mom x s t (m+1) + mom x (insert a s) t m) * vel x t a := by
  unfold mom
  rw [sum_insert ha, sum_insert ha, ← add_assoc, add_comm
    (∑ i ∈ s, weight x s i * vel x t i ^ (m+1)) (_ * _), add_assoc,
    ← sum_add_distrib, add_mul, sum_mul]
  congr 1
  · rw [pow_succ]
    ring
  · refine sum_congr rfl ?_
    intro i hi
    rw [weight_ins ha hi]
    exact power_step (hx.ne (fun h : i = a => ha (h ▸ hi))) (ht a (mem_insert_self a s))
      (ht i (mem_insert_of_mem hi)) m

private theorem moms (hx : Function.Injective x) (s : Finset ι) (t : ℝ)
    (ht : ∀ i ∈ s, t ≠ x i) :
    mom x s t 2 = (1 / ∏ i ∈ s, (t - x i)) * ∑ i ∈ s, vel x t i ∧
    2 * mom x s t 3 = (1 / ∏ i ∈ s, (t - x i)) *
      ((∑ i ∈ s, vel x t i)^2 + ∑ i ∈ s, vel x t i^2) := by
  induction s using Finset.induction_on with
  | empty => simp [mom]
  | @insert a s ha ih =>
    have one : mom x (insert a s) t 1 = 1 / ∏ i ∈ insert a s, (t-x i) := by
      simpa only [mom, vel, pow_one, div_eq_mul_inv, one_mul] using
        partial_frac hx _ (insert_nonempty a s) t ht
    obtain ⟨e2,e3⟩ := ih (fun i hi => ht i (mem_insert_of_mem hi))
    have two := mom_step hx ha t ht 1
    have three := mom_step hx ha t ht 2
    norm_num only at two three
    rw [two, three, two, one, e2, prod_insert ha, sum_insert ha, sum_insert ha]
    have : mom x s t 3 = ((1 / ∏ i ∈ s, (t-x i)) *
      ((∑ i ∈ s, vel x t i)^2 + ∑ i ∈ s, vel x t i^2))/2 := by linarith
    rw [this]
    simp only [vel, div_eq_mul_inv, mul_inv_rev]
    constructor <;> ring

variable [Fintype ι]

def cw (x : ι → ℝ) (i : ι) : ℝ := weight x univ i

theorem cw_sq (x : ι → ℝ) (i : ι) : cw x i ^ 2 = nodeQ x i := by
  simp [cw, weight, nodeQ, omitP]

theorem cw_nonzero (hx : Function.Injective x) (i : ι) : cw x i ≠ 0 := by
  unfold cw weight
  apply one_div_ne_zero
  apply prod_ne_zero_iff.mpr
  intro j hj
  exact sub_ne_zero.mpr (hx.ne (mem_erase.mp hj).1.symm)

theorem cw_endpoint (hx : Function.Injective x) (i : ι) :
    (∑ j, cw x j / (x i - x j)) = -cw x i * ∑ j, 1 / (x i - x j) := by
  let s := (univ : Finset ι).erase i
  have hi : i ∉ s := notMem_erase i _
  have hsi : insert i s = univ := insert_erase (mem_univ i)
  have h := (moms hx s (x i) (fun j hj => hx.ne (mem_erase.mp hj).1.symm)).1
  have hci : cw x i = 1 / ∏ j ∈ s, (x i - x j) := rfl
  have hsum : (∑ j, cw x j / (x i - x j)) = -mom x s (x i) 2 := by
    rw [← add_sum_erase _ _ (mem_univ i)]
    simp only [sub_self, div_zero, zero_add, mom, ← sum_neg_distrib]
    refine sum_congr rfl ?_
    intro j hj
    have hc : cw x j = weight x s j / (x j - x i) := by
      simpa only [cw, hsi] using weight_ins (x := x) hi hj
    rw [hc, ← neg_sub (x i) (x j), div_neg]
    simp only [vel, div_eq_mul_inv, one_mul]
    ring
  have hv : (∑ j, 1 / (x i - x j)) = ∑ j ∈ s, vel x (x i) j := by
    rw [← add_sum_erase _ _ (mem_univ i)]
    simp [s, vel]
  rw [hsum, hv, h, hci, neg_mul]

variable [Fintype Z] {z : Z → ℝ} {l r : ι}

def rho (x : ι → ℝ) (t : ℝ) : ℝ := 1 / poly x t

omit [DecidableEq ι] in
theorem rho_sq (x : ι → ℝ) (t : ℝ) : rho x t ^2 = invR x t := by
  simp [rho, invR]

theorem cw_zero (f : Frame x z l r) (j : Z) :
    ∑ i, cw x i = 0 := by
  have hlr : l ≠ r := by
    intro hj
    have h := (f.inside j)
    rw [hj] at h
    exact lt_irrefl _ (h.1.trans h.2)
  have hs : ((univ : Finset ι).erase l).Nonempty :=
    ⟨r, mem_erase.mpr ⟨hlr.symm, mem_univ _⟩⟩
  simpa only [cw, insert_erase (mem_univ l)] using
    sum_new_zero f.nodes _ hs l (notMem_erase l _)

theorem cw_one (f : Frame x z l r) (j : Z) :
    (∑ i, cw x i * vel x (z j) i) = rho x (z j) := by
  simpa only [cw, vel, rho, poly, div_eq_mul_inv, one_mul] using
    partial_frac f.nodes univ ⟨l,mem_univ _⟩ (z j) (fun i _ => f.sep j i)

theorem cw_two (f : Frame x z l r) (j : Z) :
    (∑ i, cw x i * vel x (z j) i ^ 2) = 0 := by
  simpa only [cw, mom, f.crit j, mul_zero] using
    (moms f.nodes univ (z j) (fun i _ => f.sep j i)).1

theorem cw_three (f : Frame x z l r) (j : Z) :
    2 * (∑ i, cw x i * vel x (z j) i ^ 3) =
    rho x (z j) * ∑ i, vel x (z j) i ^ 2 := by
  simpa only [cw, mom, f.crit j, rho, poly, zero_pow (by decide : 2 ≠ 0), zero_add] using
    (moms f.nodes univ (z j) (fun i _ => f.sep j i)).2


omit [DecidableEq ι] in
theorem vdiff (f : Frame x z l r) {j k : Z} (hne : j ≠ k) (i : ι) :
    vel x (z j) i * vel x (z k) i =
      (vel x (z k) i - vel x (z j) i) / (z j - z k) := by
  have h := sub_ne_zero.mpr (f.zeros.ne hne)
  have hj := sub_ne_zero.mpr (f.sep j i)
  have hk := sub_ne_zero.mpr (f.sep k i)
  unfold vel
  field_simp
  ring

omit [DecidableEq ι] in
theorem weighted_diff (f : Frame x z l r) {j k : Z} (hne : j ≠ k) (a : ι → ℝ) :
    (∑ i, a i * vel x (z j) i * vel x (z k) i) =
    ((∑ i, a i * vel x (z k) i) - ∑ i, a i * vel x (z j) i)/(z j-z k) := by
  rw [← sum_sub_distrib, div_eq_mul_inv, sum_mul]
  refine sum_congr rfl ?_
  intro i _
  rw [mul_assoc, vdiff f hne]
  ring

theorem cw_mix (f : Frame x z l r) (j k : Z) :
    (∑ i, cw x i * vel x (z j) i * vel x (z k) i) =
    (rho x (z k) - rho x (z j)) / (z j - z k) := by
  by_cases h : j = k
  · subst k
    simp only [mul_assoc, ← sq, cw_two f j, sub_self, zero_div]
  rw [weighted_diff f h, cw_one f, cw_one f]

theorem cw_mix2 (f : Frame x z l r) {j k : Z} (h : j ≠ k) :
    (∑ i, cw x i * vel x (z j) i ^ 2 * vel x (z k) i) =
    (rho x (z k) - rho x (z j)) / (z j-z k)^2 := by
  have e := weighted_diff f h (fun i => cw x i * vel x (z j) i)
  simp only [mul_assoc (cw x _) (vel x (z j) _) (vel x (z j) _), ← sq] at e
  rw [cw_mix f, cw_two f, sub_zero] at e
  rw [e]
  simp only [div_eq_mul_inv, ← inv_pow]
  ring

end Residue
end Nodes1131
