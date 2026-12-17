import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# A divisor-sum certificate using three fresh primes

The arithmetic criterion uses Mathlib's definitions of Weird and Deficient.
No estimates for the supply of primes are assumed or formalized here.
-/

namespace ThreePrimeGap
open Finset

/-- Sum of all positive divisors. -/
def S (n : ℕ) := ∑ d ∈ n.divisors, d

/-- Sum of all positive divisors strictly below the given boundary. -/
def below (m v : ℕ) := ∑ d ∈ m.divisors with d < v, d

/-- Mass of the divisors of m which fit at scale k. -/
def fit (m k e : ℕ) := ∑ d ∈ m.divisors with k*d ≤ e, d

variable {m n p q r u v w e k : ℕ}

lemma S_mul (hc : m.Coprime p) (hp : p.Prime) : S (m*p) = S m * (1+p) := by
  unfold S
  rw [hc.sum_divisors_mul, hp.divisors, sum_insert (by simpa using hp.ne_one.symm),
    sum_singleton]

lemma fit_le (m k e : ℕ) : fit m k e ≤ S m :=
  sum_le_sum_of_subset (filter_subset _ _)

lemma fit_below (h : e < k*v) : fit m k e ≤ below m v := by
  apply sum_le_sum_of_subset
  intro d hd
  obtain ⟨hd, hle⟩ := mem_filter.mp hd
  exact mem_filter.mpr ⟨hd, Nat.lt_of_mul_lt_mul_left (lt_of_le_of_lt hle h)⟩

lemma fit_zero (h : e < k) (m : ℕ) : fit m k e = 0 := by
  apply sum_eq_zero
  intro d hd
  have hle := (mem_filter.mp hd).2
  by_contra hn
  have hx := Nat.mul_le_mul_left k (show 1 ≤ d by omega)
  rw [mul_one] at hx
  omega

lemma split_fit (hp : p.Prime) (m k e : ℕ) :
    fit (m*p) k e ≤ fit m k e + p * fit m (k*p) e := by
  let A := m.divisors.filter fun d => k*d ≤ e
  let B := m.divisors.filter fun d => k*p*d ≤ e
  let C := B.image (p * ·)
  have sub : ((m*p).divisors.filter fun d => k*d ≤ e) ⊆ A ∪ C := by
    intro d hd
    obtain ⟨hd, hle⟩ := mem_filter.mp hd
    obtain ⟨hd, hn⟩ := Nat.mem_divisors.mp hd
    have hm : m ≠ 0 := left_ne_zero_of_mul hn
    by_cases h : p ∣ d
    · obtain ⟨x, rfl⟩ := h
      rw [Nat.mul_comm m p] at hd
      refine mem_union_right _ (mem_image.mpr ⟨x, ?_, rfl⟩)
      exact mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨Nat.dvd_of_mul_dvd_mul_left hp.pos hd,
        hm⟩, by rwa [mul_assoc]⟩
    · have hdp := (hp.coprime_iff_not_dvd.mpr h).symm
      exact mem_union_left _ (mem_filter.mpr ⟨Nat.mem_divisors.mpr
        ⟨hdp.dvd_of_dvd_mul_right hd, hm⟩, hle⟩)
  have sc : (∑ d ∈ C, d) = p * fit m (k*p) e := by
    unfold C fit
    rw [sum_image (fun _ _ _ _ h => Nat.mul_left_cancel hp.pos h), mul_sum]
  calc
    _ ≤ ∑ d ∈ A ∪ C, d := sum_le_sum_of_subset sub
    _ ≤ (∑ d ∈ A, d) + ∑ d ∈ C, d := by
      rw [← sum_union_inter]
      exact Nat.le_add_right _ _
    _ = _ := by rw [sc]; rfl

/-- A global bound on every payment that could fit the excess. -/
theorem small_mass (hp : p.Prime) (hq : q.Prime) (hr : r.Prime)
    (hpq : e < p*q*v) (hpr : e < p*r*w) (hqr : e < q*r*u)
    (ht : e < p*q*r) (m : ℕ) :
    fit (m*p*q*r) 1 e ≤ S m * (1+p+q+r) + (below m v * (p*q) + below m w * (p*r) + below m u * (q*r)) := by
  have h₁ := split_fit hr (m*p*q) 1 e
  simp only [one_mul] at h₁
  have h₂ := split_fit hq (m*p) 1 e
  simp only [one_mul] at h₂
  have h₃ := split_fit hq (m*p) r e
  have h₄ := split_fit hp m 1 e
  simp only [one_mul] at h₄
  have h₅ := split_fit hp m q e
  have h₆ := split_fit hp m r e
  have h₇ := split_fit hp m (r*q) e
  have H₁ : fit m (q*p) e ≤ below m v := fit_below (by rwa [mul_comm q p])
  have H₂ : fit m (r*p) e ≤ below m w := fit_below (by rwa [mul_comm r p])
  have H₃ : fit m (r*q) e ≤ below m u := fit_below (by rwa [mul_comm r q])
  have H₄ : fit m (r*q*p) e = 0 := fit_zero (by convert ht using 1; ring) _
  have ha := le_trans h₄ (Nat.add_le_add (fit_le m 1 e) (Nat.mul_le_mul_left p (fit_le m p e)))
  have hb := le_trans h₅ (Nat.add_le_add (fit_le m q e) (Nat.mul_le_mul_left p H₁))
  have hc := le_trans h₆ (Nat.add_le_add (fit_le m r e) (Nat.mul_le_mul_left p H₂))
  rw [H₄, mul_zero, add_zero] at h₇
  have hd := le_trans h₂ (Nat.add_le_add ha (Nat.mul_le_mul_left q hb))
  have hf := le_trans h₃ (Nat.add_le_add hc (Nat.mul_le_mul_left q (le_trans h₇ H₃)))
  exact (le_trans h₁ (Nat.add_le_add hd (Nat.mul_le_mul_left r hf))).trans_eq (by ring)

/-- The complement of a representation would pay the excess. -/
lemma weird_of_mass (hs : S n = 2*n + e) (h : fit n 1 e < e) : n.Weird := by
  unfold S at hs
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hs
  refine ⟨by unfold Nat.Abundant; omega, ?_⟩
  rintro ⟨_, a, ha, he⟩
  let b := n.properDivisors \ a
  have hb : (∑ d ∈ b, d) = e := by
    have hcomp := sum_sdiff (f := fun d : ℕ => d) ha
    unfold b
    omega
  have sub : b ⊆ n.divisors.filter (fun d => 1*d ≤ e) := by
    intro d hd
    refine mem_filter.mpr ⟨Nat.properDivisors_subset_divisors (sdiff_subset hd), ?_⟩
    rw [one_mul, ← hb]
    exact single_le_sum (f := fun i : ℕ => i) (fun _ _ => Nat.zero_le _) hd
  have : (∑ d ∈ b, d) ≤ fit n 1 e := sum_le_sum_of_subset sub
  omega

/-- A nondeficient proper divisor would force its complementary factor to
divide every divisor larger than the excess. -/
lemma forced_factor {a b : ℕ} (hn : 0 < n) (ha : 2*a ≤ S a) (hf : n = k*a)
    (hs : S n = 2*n + e) (hb : b ∣ n) (he : e < b) : k ∣ b := by
  by_contra h
  have hk : 0 < k := Nat.pos_of_dvd_of_pos (hf ▸ dvd_mul_right k a) hn
  let L := a.divisors.image (k * ·)
  have notmem : b ∉ L := by
    intro hx
    obtain ⟨d, _, rfl⟩ := mem_image.mp hx
    exact h (dvd_mul_right _ _)
  have sub : insert b L ⊆ n.divisors := by
    intro d hd
    apply Nat.mem_divisors.mpr
    refine ⟨?_, hn.ne'⟩
    rcases mem_insert.mp hd with rfl | hd
    · exact hb
    obtain ⟨u, hu, rfl⟩ := mem_image.mp hd
    rw [hf]
    exact Nat.mul_dvd_mul_left k (Nat.dvd_of_mem_divisors hu)
  have bound : (∑ d ∈ insert b L, d) ≤ S n := sum_le_sum_of_subset sub
  have sm : (∑ d ∈ L, d) = k*S a := by
    unfold L S
    rw [sum_image (fun _ _ _ _ h => Nat.mul_left_cancel hk h), mul_sum]
  rw [sum_insert notmem, sm, hs, hf] at bound
  have le : 2 * (k*a) ≤ k * S a := by
    rw [mul_left_comm]
    exact Nat.mul_le_mul_left _ ha
  omega

/-- The four large divisors suffice to establish primitivity. -/
lemma primitive (hm : 0 < m) (hp : p.Prime) (hq : q.Prime) (hr : r.Prime)
    (hc₁ : m.Coprime p) (hc₂ : (m*p).Coprime q) (hc₃ : (m*p*q).Coprime r)
    (hs : S (m*p*q*r) = 2*(m*p*q*r) + e)
    (ht : e < p*q*r) (ha : e < m*q*r) (hb : e < m*p*r) (hc : e < m*p*q) :
    ∀ a ∈ (m*p*q*r).properDivisors, a.Deficient := by
  have hn : 0 < m*p*q*r :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hm hp.pos) hq.pos) hr.pos
  intro a hproper
  obtain ⟨had, hlt⟩ := Nat.mem_properDivisors.mp hproper
  obtain ⟨k, eq⟩ := had
  rw [mul_comm a k] at eq
  have hkn : k ≠ 1 := by
    intro hk
    rw [eq, hk, one_mul] at hlt
    exact lt_irrefl _ hlt
  obtain ⟨l, hl, hlk⟩ := Nat.exists_prime_and_dvd hkn
  by_contra hnond
  have nondef : 2*a ≤ S a := by
    unfold Nat.Deficient at hnond
    unfold S
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self]
    omega
  have allbig : ∀ b : ℕ, b ∣ m*p*q*r → e < b → l ∣ b :=
    fun _ hd he => dvd_trans hlk (forced_factor hn nondef eq hs hd he)
  have t := allbig (p*q*r) ⟨m, by ring⟩ ht
  have aa := allbig (m*q*r) ⟨p, by ring⟩ ha
  have bb := allbig (m*p*r) ⟨q, by ring⟩ hb
  have cc := allbig (m*p*q) ⟨r, rfl⟩ hc
  rcases hl.dvd_mul.mp t with h | h
  · rcases hl.dvd_mul.mp h with h | h
    · have := (Nat.dvd_prime hp).mp h
      have eq' := this.resolve_left hl.ne_one
      subst l
      have hpr := (Nat.coprime_mul_iff_left.mp (Nat.coprime_mul_iff_left.mp hc₃).1).2
      have hpq := (Nat.coprime_mul_iff_left.mp hc₂).2
      exact hp.coprime_iff_not_dvd.mp ((hc₁.symm.mul_right hpq).mul_right hpr) aa
    · have eq' := ((Nat.dvd_prime hq).mp h).resolve_left hl.ne_one
      subst l
      have hqr := (Nat.coprime_mul_iff_left.mp hc₃).2
      exact hq.coprime_iff_not_dvd.mp (hc₂.symm.mul_right hqr) bb
  · have eq' := ((Nat.dvd_prime hr).mp h).resolve_left hl.ne_one
    subst l
    exact hr.coprime_iff_not_dvd.mp hc₃.symm cc

/-- Exact integer test for the three-prime construction. -/
theorem certificate (hm : 0 < m) (hp : p.Prime) (hq : q.Prime) (hr : r.Prime)
    (hc₁ : m.Coprime p) (hc₂ : (m*p).Coprime q) (hc₃ : (m*p*q).Coprime r)
    (hu : u ≤ m) (hv : v ≤ m) (hw : w ≤ m)
    (hs : S m * (1+p) * (1+q) * (1+r) = 2*(m*p*q*r) + e)
    (lo : S m * (1+p+q+r) + (below m v * (p*q) + below m w * (p*r) + below m u * (q*r)) < e)
    (h₁ : e < p*q*v) (h₂ : e < p*r*w) (h₃ : e < q*r*u) (ht : e < p*q*r) :
    (m*p*q*r).Weird ∧ ∀ a ∈ (m*p*q*r).properDivisors, a.Deficient := by
  have hsum : S (m*p*q*r) = 2*(m*p*q*r) + e := by
    rw [S_mul hc₃ hr, S_mul hc₂ hq, S_mul hc₁ hp, hs]
  refine ⟨weird_of_mass hsum ((small_mass hp hq hr h₁ h₂ h₃ ht m).trans_lt lo),
    primitive hm hp hq hr hc₁ hc₂ hc₃ hsum ht ?_ ?_ ?_⟩
  · exact lt_of_lt_of_eq (h₃.trans_le (Nat.mul_le_mul_left (q*r) hu)) (by ring)
  · exact lt_of_lt_of_eq (h₂.trans_le (Nat.mul_le_mul_left (p*r) hw)) (by ring)
  · exact lt_of_lt_of_eq (h₁.trans_le (Nat.mul_le_mul_left (p*q) hv)) (by ring)

#print axioms certificate
end ThreePrimeGap
