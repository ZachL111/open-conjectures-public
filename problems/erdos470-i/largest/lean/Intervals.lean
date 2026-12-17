import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Transfer of intervals of proper divisor sums

Here all weights, gaps and interval endpoints are natural numbers.
"gap s g" means that rounding down to a subset sum loses less than g.
This formulation also covers the distance just beyond the final sum.
-/

namespace DivisorIntervals
open Finset

def mass (s : Finset ℕ) := ∑ i ∈ s, i
def att (s : Finset ℕ) (x : ℕ) := ∃ t ⊆ s, mass t = x
def gap (s : Finset ℕ) (g : ℕ) :=
  ∀ x < mass s + g, ∃ y ≤ x, x < y + g ∧ att s y
def centre (s : Finset ℕ) (b : ℕ) :=
  ∀ x : ℕ, b ≤ x → x + b ≤ mass s → att s x
def scale (q : ℕ) (s : Finset ℕ) := s.image (q * ·)

variable {s t : Finset ℕ} {x y b q g : ℕ}

lemma mass_scale (hq : 0 < q) (s : Finset ℕ) :
    mass (scale q s) = q * mass s := by
  unfold scale mass
  rw [sum_image (fun _ _ _ _ h => Nat.mul_left_cancel hq h), mul_sum]

lemma mass_union (d : Disjoint s t) : mass (s ∪ t) = mass s + mass t :=
  sum_union d

lemma att.mono (h : att s x) (hst : s ⊆ t) : att t x := by
  obtain ⟨u, hu, rfl⟩ := h
  exact ⟨u, hu.trans hst, rfl⟩

lemma att.union (hs : att s x) (ht : att t y) (d : Disjoint s t) :
    att (s ∪ t) (x+y) := by
  obtain ⟨u, hu, rfl⟩ := hs
  obtain ⟨v, hv, rfl⟩ := ht
  exact ⟨u ∪ v, union_subset_union hu hv, mass_union (d.mono hu hv)⟩

lemma att.reflect (h : att s x) : att s (mass s - x) := by
  obtain ⟨u, hu, rfl⟩ := h
  have eq : mass (s \ u) + mass u = mass s := sum_sdiff hu
  exact ⟨s \ u, sdiff_subset, by omega⟩

lemma gap.scale_mul (h : gap s g) (hq : 0 < q) : gap (scale q s) (q*g) := by
  intro x hx
  rw [mass_scale hq, ← Nat.mul_add, Nat.mul_comm q] at hx
  obtain ⟨y, hy, hl, u, hu, rfl⟩ := h _ ((Nat.div_lt_iff_lt_mul hq).mpr hx)
  refine ⟨q * mass u, le_trans (Nat.mul_le_mul_left q hy) (Nat.mul_div_le x q), ?_,
    scale q u, image_subset_image hu, mass_scale hq u⟩
  rw [← Nat.mul_add, Nat.mul_comm q]
  exact (Nat.div_lt_iff_lt_mul hq).mp hl

/-- Join a full middle interval to a disjoint list of weights with small gaps. -/
lemma centre.extend (c : centre s b) (d : Disjoint s t) (gt : gap t g)
    (gp0 : 0 < g) (fit : 2*b + g ≤ mass s + 1) : centre (s ∪ t) b := by
  intro x hx hmax
  rw [mass_union d] at hmax
  by_cases h : x-b ≤ mass t
  · have gp : 0 < g := gp0
    obtain ⟨y, hy, hl, hit⟩ := gt (x-b) (by omega)
    have a := (c (x-y) (by omega) (by omega)).union hit d
    rwa [Nat.sub_add_cancel (by omega : y ≤ x)] at a
  · have atEnd : att t (mass t) := ⟨t, Subset.rfl, rfl⟩
    have a := (c (x-mass t) (by omega) (by omega)).union atEnd d
    rwa [Nat.sub_add_cancel (by omega : mass t ≤ x)] at a

lemma gap.singleton (q : ℕ) : gap {q} q := by
  intro x hx
  have m : mass {q} = q := by simp [mass]
  by_cases h : x < q
  · exact ⟨0, by omega, by omega, ∅, empty_subset _, by simp [mass]⟩
  · exact ⟨q, by omega, by omega, {q}, Subset.rfl, m⟩

/-- Retaining all the low sums and filling the middle suffices for the old gap bound. -/
lemma gap.transfer (hs : gap s g) (c : centre t b) (sub : s ⊆ t)
    (hg : 0 < g) (lo : b ≤ mass s) (wide : 2*b ≤ mass t) : gap t g := by
  intro x hx
  by_cases h : mass t ≤ x
  · exact ⟨mass t, h, hx, t, Subset.rfl, rfl⟩
  by_cases low : x < b
  · obtain ⟨y, hy, hl, a⟩ := hs x (by omega)
    exact ⟨y, hy, hl, a.mono sub⟩
  by_cases mid : x + b ≤ mass t
  · exact ⟨x, le_rfl, by omega, c x (by omega) mid⟩
  by_cases close : x < mass t - b + g
  · exact ⟨mass t-b, by omega, close, c _ (by omega) (by omega)⟩
  obtain ⟨y, hy, hl, a⟩ := hs (mass t - x + g - 1) (by omega)
  exact ⟨mass t-y, by omega, by omega, (a.mono sub).reflect⟩

def row (p a A : ℕ) := scale (p^(a+1)) A.properDivisors

/-- The old divisors, including m itself, are disjoint from the new row. -/
lemma split_row {p a A m : ℕ} (hp : p.Prime) (hA : 0 < A) (ha : ¬p ∣ A)
    (hm : m = p^a*A) :
    (p*m).properDivisors = m.divisors ∪ row p a A ∧
    Disjoint m.divisors (row p a A) := by
  have pp := hp.pos
  have hq : 0 < p^(a+1) := by positivity
  have he : p*m = p^(a+1)*A := by rw [hm,pow_succ]; ring
  have hpos : 0 < m := by rw [hm]; positivity
  have nh : ¬p^(a+1) ∣ m := by
    rw [hm, pow_succ]
    exact fun h => ha (Nat.dvd_of_mul_dvd_mul_left (by positivity) h)
  constructor
  · ext d
    rw [mem_union, Nat.mem_properDivisors, Nat.mem_divisors]
    constructor
    · rintro ⟨hd, hlt⟩
      by_cases dv : d ∣ m
      · exact Or.inl ⟨dv, hpos.ne'⟩
      right
      obtain ⟨k,hk⟩ := hd
      have nk : ¬p ∣ k := by
        rintro ⟨r,rfl⟩
        exact dv ⟨r, Nat.mul_left_cancel pp (by rw [hk]; ring)⟩
      have hpow : p^(a+1) ∣ d := by
        apply ((hp.coprime_iff_not_dvd.mpr nk).pow_left (a+1)).dvd_of_dvd_mul_right
        rw [← hk, he]
        exact dvd_mul_right _ _
      obtain ⟨e,rfl⟩ := hpow
      rw [he] at hk hlt
      refine mem_image.mpr ⟨e, Nat.mem_properDivisors.mpr ⟨⟨k,?_⟩, Nat.lt_of_mul_lt_mul_left hlt⟩, rfl⟩
      exact Nat.mul_left_cancel hq (by rw [hk, mul_assoc])
    · rintro (⟨hd,_⟩|hd)
      · exact ⟨hd.trans (Nat.dvd_mul_left _ _),
          lt_of_le_of_lt (Nat.le_of_dvd hpos hd) (lt_mul_of_one_lt_left hpos hp.one_lt)⟩
      · obtain ⟨e,he',rfl⟩ := mem_image.mp hd
        obtain ⟨hdv,hlt⟩ := Nat.mem_properDivisors.mp he'
        rw [he]
        exact ⟨mul_dvd_mul_left _ hdv, Nat.mul_lt_mul_of_pos_left hlt hq⟩
  · rw [disjoint_left]
    intro d hd hr
    obtain ⟨e,_,rfl⟩ := mem_image.mp hr
    exact nh ((dvd_mul_right _ _).trans (Nat.mem_divisors.mp hd).1)

lemma grow_mass {p m : ℕ} (hp : 0 < p) :
    p * mass m.properDivisors ≤ mass (p*m).properDivisors := by
  rw [← mass_scale hp]
  apply sum_le_sum_of_subset
  intro d hd
  obtain ⟨u, hu, rfl⟩ := mem_image.mp hd
  obtain ⟨hdv,hlt⟩ := Nat.mem_properDivisors.mp hu
  exact Nat.mem_properDivisors.mpr
    ⟨mul_dvd_mul_left p hdv, Nat.mul_lt_mul_of_pos_left hlt hp⟩

/-- Interval propagation for any prime, whether it is new or repeated.
The parameter L counts integers in the old interval. -/
theorem prime_step {p a A m G L : ℕ} (hp : p.Prime) (hA : 0 < A) (ha : ¬p ∣ A)
    (hm : m = p^a * A) (hb : 0 < b) (hg : 0 < g) (hG : 0 < G)
    (len : L + 2*b = mass m.properDivisors + 1) (half : m ≤ 2*L)
    (ci : centre m.properDivisors b) (gm : gap m.properDivisors g)
    (gr : gap A.properDivisors G)
    (fit : p^(a+1)*G ≤ L) (ratio : A ≤ 2*p*mass A.properDivisors) :
    centre (p*m).properDivisors b ∧ gap (p*m).properDivisors g ∧
    p * L + 2*b ≤ mass (p*m).properDivisors + 1 := by
  have pp := hp.pos
  have pos : 0 < m := by rw [hm]; positivity
  have hq : 0 < p^(a+1) := by positivity
  have grow := grow_mass (m := m) pp
  have wd : p * L + 2*b ≤ mass (p*m).properDivisors + 1 := by
    have h := congrArg (p * ·) len
    have aux := Nat.mul_le_mul_right (p-1) (show 1 ≤ 2*b by omega)
    rw [Nat.mul_sub_left_distrib] at aux
    nlinarith
  have posL : 0 < L := by omega
  have wide : 2*b ≤ mass (p*m).properDivisors := by
    have : 0 < p*L := by positivity
    omega
  obtain ⟨split, dis⟩ := split_row hp hA ha hm
  rw [← Nat.insert_self_properDivisors pos.ne'] at split dis
  have sub : m.properDivisors ⊆ (p*m).properDivisors := by
    rw [split]
    exact Subset.trans (subset_insert _ _) subset_union_left
  have hcen : centre (p*m).properDivisors b := by
    have ds := dis.mono_left (subset_insert m m.properDivisors)
    have c₁ : centre (m.properDivisors ∪ row p a A) b :=
      ci.extend ds (gr.scale_mul hq) (by positivity) (by omega)
    have rm : mass (row p a A) = p^(a+1) * mass A.properDivisors :=
      mass_scale hq _
    have w : m ≤ 2*mass (row p a A) := by
      rw [hm, rm, pow_succ]
      have hs := Nat.mul_le_mul_left (p^a) ratio
      nlinarith
    have notmem : m ∉ row p a A :=
      fun h => disjoint_left.mp dis (mem_insert_self _ _) h
    have di : Disjoint (m.properDivisors ∪ row p a A) {m} := by
      simp [notmem]
    have ff : 2*b+m ≤ mass (m.properDivisors ∪ row p a A)+1 := by
      rw [mass_union ds]
      omega
    have c₂ := c₁.extend di (gap.singleton m) pos ff
    rw [split]
    simpa [union_comm] using c₂
  exact ⟨hcen, gm.transfer hcen sub hg (by omega) wide, wd⟩

/-- New weights no larger than the previous span cannot increase its gap bound. -/
lemma gap.appendSmall (h : gap s g) (hsub : s ⊆ t)
    (bound : ∀ x ∈ t, x ∉ s → x ≤ mass s) : gap t g := by
  suffices ∀ u : Finset ℕ, (∀ x ∈ u, x ∉ s ∧ x ≤ mass s) → gap (u ∪ s) g by
    simpa [sdiff_union_of_subset hsub] using this (t \ s) (by
      intro x hx
      obtain ⟨ht, hn⟩ := mem_sdiff.mp hx
      exact ⟨hn, bound x ht hn⟩)
  intro u
  induction u using Finset.induction_on with
  | empty => simpa using h
  | @insert a u hn ih =>
    intro ha
    obtain ⟨hs, le⟩ := ha a (mem_insert_self _ _)
    have old := ih (fun x hx => ha x (mem_insert_of_mem hx))
    rw [insert_union]
    have na : a ∉ u ∪ s := by simp [hn, hs]
    have cmp : mass s ≤ mass (u ∪ s) := sum_le_sum_of_subset subset_union_right
    intro x hx
    have me : mass (insert a (u ∪ s)) = a + mass (u ∪ s) := sum_insert na
    by_cases small : x < a
    · obtain ⟨y, hy, hl, hit⟩ := old x (by omega)
      exact ⟨y, hy, hl, hit.mono (subset_insert _ _)⟩
    · obtain ⟨y, hy, hl, v, hv, he⟩ := old (x-a) (by omega)
      refine ⟨a+y, by omega, by omega, insert a v, insert_subset_insert a hv, ?_⟩
      have av : a ∉ v := fun h' => na (hv h')
      exact (show mass (insert a v) = a + mass v from sum_insert av).trans (by rw [he])

/-- The other-prime part of the persistence argument. -/
theorem gap_multiply {u A G : ℕ} (hu : u.Prime) (h : gap A.properDivisors G)
    (span : A ≤ u * mass A.properDivisors) :
    gap (u*A).properDivisors (u*G) := by
  have hp := hu.pos
  apply (h.scale_mul hp).appendSmall
  · intro d hd
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hd
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp ha
    exact Nat.mem_properDivisors.mpr ⟨mul_dvd_mul_left _ dv, Nat.mul_lt_mul_of_pos_left lt hp⟩
  · intro d hd hn
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp hd
    have nd : ¬ u ∣ d := by
      rintro ⟨e,rfl⟩
      exact hn (mem_image.mpr ⟨e, Nat.mem_properDivisors.mpr
        ⟨Nat.dvd_of_mul_dvd_mul_left hp dv, Nat.lt_of_mul_lt_mul_left lt⟩, rfl⟩)
    have dd := (hu.coprime_iff_not_dvd.mpr nd).symm.dvd_of_dvd_mul_left dv
    have pos : 0 < A := Nat.pos_of_ne_zero (by intro h0; simp [h0] at lt)
    rw [mass_scale hp]
    exact le_trans (Nat.le_of_dvd pos dd) span

/-- At an abundant endpoint the excess must lie below the left end. -/
theorem excess_lt {n e : ℕ} (hb : b ≤ n)
    (ci : centre n.properDivisors b) (nw : ¬att n.properDivisors n)
    (he : mass n.properDivisors = n + e) : e < b := by
  by_contra! h
  exact nw (ci n hb (by omega))

/-- A failed prime-size test, combined with q D < 2 r m,
gives a small deficiency. The bound on q D is an input here. -/
theorem failed_cut {m D r L : ℕ} (hL : m ≤ 2*L) (fail : L < q*g)
    (hd : q*D < 2*r*m) : D < 4*r*g := by
  apply Nat.lt_of_mul_lt_mul_left (a := q)
  calc
    q*D < 2*r*m := hd
    _ ≤ 2*r*(2*(q*g)) := Nat.mul_le_mul_left _ (by omega)
    _ = q*(4*r*g) := by ring

#print axioms prime_step
#print axioms gap_multiply
#print axioms excess_lt
#print axioms failed_cut
end DivisorIntervals
