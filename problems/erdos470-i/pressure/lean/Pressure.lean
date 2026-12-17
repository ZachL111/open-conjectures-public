import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp

/-!
# Two finite arguments for the excess of a weird number

The first argument works directly with the reciprocal divisor tail.
The second uses general nonnegative weights in place of logarithms.
-/

namespace PrimePressure

open Finset
noncomputable section

def tail (w : ℕ) (s : ℝ) : ℝ :=
  ∑ d ∈ w.divisors.filter (fun d : ℕ => s < (d : ℝ)), 1 / (d : ℝ)

/-- Transport a representation of k by proper divisors across d ↦ w/d. -/
theorem paid_tail {w k : ℕ} {s : ℝ} (hw : 0 < w) (hs : 0 < s)
    (hk : (k : ℝ) < w / s)
    (hp : ∃ A ⊆ w.properDivisors, ∑ i ∈ A, i = k) :
    (k : ℝ) / w ≤ tail w s := by
  obtain ⟨A, hA, rfl⟩ := hp
  have hdiv (i : ℕ) (hi : i ∈ A) : i ∣ w := (Nat.mem_properDivisors.mp (hA hi)).1
  have hprod (i : ℕ) (hi : i ∈ A) :
      ((w / i : ℕ) : ℝ) * (i : ℝ) = w := by
    exact_mod_cast Nat.div_mul_cancel (hdiv i hi)
  have hsmall : A.image (w / ·) ⊆ w.divisors.filter (fun d => s < (d : ℝ)) := by
    intro d hd
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hd
    refine mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨Nat.div_dvd_of_dvd (hdiv i hi), hw.ne'⟩, ?_⟩
    have hi' : (i : ℝ) ≤ ((∑ j ∈ A, j : ℕ) : ℝ) := by
      exact_mod_cast (single_le_sum (f := fun j : ℕ => j) (fun _ _ => Nat.zero_le _) hi)
    have hlt := (lt_div_iff₀ hs).mp (hi'.trans_lt hk)
    by_contra! h
    nlinarith [hprod i hi, mul_le_mul_of_nonneg_right h (Nat.cast_nonneg (α := ℝ) i)]
  have hinj : Set.InjOn (fun i : ℕ => w / i) ↑A := by
    intro i hi j hj heq
    simpa only [Nat.div_div_self (hdiv i hi) hw.ne', Nat.div_div_self (hdiv j hj) hw.ne']
      using congrArg (fun z : ℕ => w / z) heq
  calc
    ((∑ i ∈ A, i : ℕ) : ℝ) / w = ∑ i ∈ A.image (w / ·), 1 / (i : ℝ) := by
      rw [Nat.cast_sum, div_eq_mul_inv, sum_mul, sum_image hinj]
      refine sum_congr rfl ?_
      intro i hi
      have hw' : (0 : ℝ) < w := by exact_mod_cast hw
      have hq := Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd (hdiv i hi)) hw
      have hq' : (0 : ℝ) < ((w / i : ℕ) : ℝ) := by exact_mod_cast hq
      rw [← div_eq_mul_inv]
      exact (div_eq_div_iff hw'.ne' hq'.ne').mpr (by nlinarith only [hprod i hi])
    _ ≤ tail w s := sum_le_sum_of_subset_of_nonneg hsmall (by intros; positivity)

/-- If the integer just below w/s is attainable, the cut leaves at most 2/w. -/
theorem subtract_cut {D w k : ℕ} {s : ℝ} (hw : 0 < w) (hs : 0 < s)
    (hk : (k : ℝ) < w / s) (hnext : (w : ℝ) / s ≤ (k : ℝ) + 1)
    (hp : ∃ A ⊆ w.properDivisors, ∑ i ∈ A, i = k)
    (hD : tail D s ≤ 1 / s + 1 / (w : ℝ)) :
    tail D s - tail w s ≤ 2 / (w : ℝ) := by
  have hw' : (0 : ℝ) < w := by exact_mod_cast hw
  have lo : 1 / s - 1 / (w : ℝ) ≤ (k : ℝ) / w := by
    field_simp
    linarith [(div_le_iff₀ hs).mp hnext]
  rw [show (2 : ℝ) / w = 1 / (w : ℝ) + 1 / (w : ℝ) by ring]
  linarith [lo.trans (paid_tail hw hs hk hp)]

/-- An odd exponent forces q+1 into the geometric divisor sum. -/
theorem geom_odd (q : ℕ) {a : ℕ} (ha : Odd a) :
    q + 1 ∣ ∑ i ∈ range (a+1), q^i := by
  obtain ⟨k, rfl⟩ := ha
  induction k with
  | zero => simp [sum_range_succ, add_comm]
  | succ k ih =>
    rw [show 2 * (k+1) + 1 + 1 = 2*k + 1 + 1 + 1 + 1 by omega,
      sum_range_succ, sum_range_succ, add_assoc, pow_succ q (2*k+1+1)]
    apply dvd_add ih
    exact ⟨q^(2*k+1+1), by ring⟩

/-- A marked prime can only appear to an even exponent. The divisibility
hypothesis is the local factor of the multiplicative divisor sum. -/
theorem marked_even {q p a S : ℕ} (h : p ∣ q+1) (hn : ¬p ∣ S)
    (hs : (∑ i ∈ range (a+1), q^i) ∣ S) : Even a := by
  rcases Nat.even_or_odd a with he | ho
  · exact he
  · exact (hn (h.trans ((geom_odd q ho).trans hs))).elim

/-- Extra allowance for primes with small positive even exponents. -/
def allowance (a m : ℕ) (K : ℝ) : ℝ :=
  if 0 < a ∧ a < m ∧ Even a then ((m : ℝ)-2)*K else 0

/-- A single term of the prime-cost inequality. A finite universe may
include absent primes, as encoded by a = 0. -/
theorem local_cost {m a : ℕ} {marked : Prop} [Decidable marked]
    {K L b : ℝ} (hm : 2 ≤ m) (hL : 0 ≤ L) (hK : 0 ≤ K)
    (hmark : marked → Even a ∧ L ≤ K) :
    (if a = 0 then 0 else b) - max (b - (if marked then (m : ℝ) else 1)*L) 0 ≤
      (a : ℝ)*L + allowance a m K := by
  have hm' : 2 ≤ (m : ℝ) := by exact_mod_cast hm
  have hpos : 0 ≤ ((m : ℝ)-2)*K := mul_nonneg (sub_nonneg.mpr hm') hK
  have ha0 : 0 ≤ allowance a m K := by unfold allowance; split <;> linarith
  by_cases h : a = 0
  · rw [if_pos h]
    exact le_trans (sub_nonpos.mpr (le_max_right _ _))
      (add_nonneg (mul_nonneg (by positivity) hL) ha0)
  rw [if_neg h]
  apply le_trans (sub_le_sub_left (le_max_left _ _) _)
  rw [sub_sub_cancel]
  by_cases hz : marked
  · rw [if_pos hz]
    obtain ⟨he, hle⟩ := hmark hz
    by_cases hsmall : a < m
    · have htwo : 2 ≤ (a : ℝ) := by
        obtain ⟨r, hr⟩ := he
        exact_mod_cast (show 2 ≤ a by omega)
      rw [allowance, if_pos ⟨Nat.pos_of_ne_zero h, hsmall, he⟩]
      nlinarith [mul_le_mul_of_nonneg_left hle (sub_nonneg.mpr hm')]
    · have hbig : (m : ℝ) ≤ a := by exact_mod_cast le_of_not_gt hsmall
      exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_right hbig hL) ha0
  · rw [if_neg hz]
    have ha1 : (1 : ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
    exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_right ha1 hL) ha0

/-- Summation with arbitrary nonnegative logarithmic costs L, cutoff K and
arbitrary weights b. In the paper b(q) = Y b_q. -/
theorem prime_cost (s : Finset ℕ) (a : ℕ → ℕ) (L b : ℕ → ℝ)
    (marked : ℕ → Prop) [DecidablePred marked] {m : ℕ} {K : ℝ}
    (hm : 2 ≤ m) (hL : ∀ q ∈ s, 0 ≤ L q) (hK : 0 ≤ K)
    (hz : ∀ q ∈ s, marked q → Even (a q) ∧ L q ≤ K) :
    (∑ q ∈ s, if a q = 0 then 0 else b q) -
      (∑ q ∈ s, max (b q - (if marked q then (m : ℝ) else 1)*L q) 0) ≤
    (∑ q ∈ s, (a q : ℝ)*L q) + ∑ q ∈ s, allowance (a q) m K := by
  rw [← sum_sub_distrib, ← sum_add_distrib]
  exact sum_le_sum (fun q hq => local_cost hm (hL q hq) hK (hz q hq))

/-- A limiting second-moment comparison for the truncated logarithmic weights.
Here a is the large-factor proportion and z is the mean of 1_L W. -/
theorem density_threshold {a c z : ℝ} (hc : 2/11 < c) (hc' : c ≤ 1/4)
    (hmass : 1/2 ≤ a-z)
    (hcov : (a*(29/22*c)-z)^2 ≤ a*(1-a)*(9/11*c^2)) :
    11/20 < a := by
  by_contra! ha
  have ht : 0 < c*(1/2-a/11) := mul_pos (by linarith) (by linarith)
  have hu : (a*(29/22*c)-z)^2 ≤ (c*(1/2-a/11))^2 := by
    linarith only [hcov, sq_nonneg (c*(10*a/11 - 1/2))]
  have h : a*(29/22*c)-z ≤ c*(1/2-a/11) := by
    by_contra! h
    nlinarith only [hu, mul_pos (sub_pos.mpr h) (add_pos (ht.trans h) ht)]
  have hpos : 0 ≤ 1 - 31/22*c := by linarith
  linarith only [hmass, h, hc, mul_le_mul_of_nonneg_right ha hpos]

#print axioms density_threshold
#print axioms paid_tail
#print axioms subtract_cut
#print axioms geom_odd
#print axioms marked_even
#print axioms local_cost
#print axioms prime_cost

end
end PrimePressure
