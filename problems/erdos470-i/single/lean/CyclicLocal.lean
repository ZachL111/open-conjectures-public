module
public import CyclicNumerics

/-! The weighted p-adic contribution for a primitive pair of integers. -/
@[expose] public section
noncomputable section
set_option autoImplicit false
namespace OAI.NumberTheory.Beal.Cyclic.Height
open Real Shape

def ord (P : Nat.Primes) (z : ℤ) : ℝ := z.natAbs.factorization P.val
def large (z : ℤ) (P : Nat.Primes) : ℝ := if 29 ≤ ord P z then ord P z else 0
def tax (z : ℤ) (P : Nat.Primes) : ℝ :=
  if ord P z = 0 then 0 else max 0 (1-ord P z/3)
def gain (X Y : ℤ) (P : Nat.Primes) : ℝ :=
  (1463/2000)*large (X-Y) P - tax (X*Y) P - (if P.val = 3 then 1 else 0)/2

variable (P : Nat.Primes) {X Y : ℤ}

theorem ord_nonneg (X : ℤ) : 0 ≤ ord P X := Nat.cast_nonneg _
theorem ord_eq (hX : X ≠ 0) :
    JExact (X : PadicAlgCl P.val) (ord P X) (ord P X - 1) := by
  rw [ord, Nat.factorization_def X.natAbs P.property]
  exact .intCast hX

theorem ord_mul (hX : X ≠ 0) (hY : Y ≠ 0) :
    ord P (X*Y) = ord P X + ord P Y := by
  simp [ord, Int.natAbs_mul, Nat.factorization_mul
    (Int.natAbs_ne_zero.mpr hX) (Int.natAbs_ne_zero.mpr hY)]

theorem ord_min (hX : X ≠ 0) (hY : Y ≠ 0) (hc : X.natAbs.Coprime Y.natAbs) :
    min (ord P X) (ord P Y) = 0 := by
  unfold ord
  rw [← Nat.cast_min]
  change ((((X.natAbs.factorization ⊓ Y.natAbs.factorization) : ℕ →₀ ℕ) P.val : ℕ) : ℝ) = 0
  rw [← Nat.factorization_gcd (Int.natAbs_ne_zero.mpr hX)
    (Int.natAbs_ne_zero.mpr hY), hc.gcd_eq_one]
  simp

private theorem local_inactive (hX : X ≠ 0) (hY : Y ≠ 0)
    (hmin : min (ord P X) (ord P Y) = 0) (ht : ¬29 ≤ ord P (X-Y)) :
    Shape.hex.Local P (15/8) ((X : PadicAlgCl P.val) / Y) (gain X Y P) := by
  have hx := ord_eq P hX
  have hy := ord_eq P hY
  have am : |ord P X - ord P Y| = ord P (X*Y) := by
    rw [ord_mul P hX hY]
    rcases le_total (ord P X) (ord P Y) with h|h
    · rw [min_eq_left h] at hmin
      rw [abs_of_nonpos (by linarith)]
      linarith
    · rw [min_eq_right h] at hmin
      rw [abs_of_nonneg (by linarith)]
      linarith
  let e : ℝ := if ord P (X*Y) = 0 then 0 else 1
  have he : 0 ≤ e := by unfold e; split <;> norm_num
  have hjet : JExact ((X : PadicAlgCl P.val)/(Y : PadicAlgCl P.val)) (ord P X-ord P Y)
      (ord P X-ord P Y-e) := by
    unfold e
    split
    · rename_i hz
      rw [ord_mul P hX hY] at hz
      have h0 := ord_nonneg P X
      have h1 := ord_nonneg P Y
      have h2 : ord P X = 0 := by linarith
      have h3 : ord P Y = 0 := by linarith
      have h4 : JExact (X : PadicAlgCl P.val) (ord P X) (ord P X-0) := by
        have h := (JBound.intCast X).exact hx.val
        simpa only [h2, sub_zero] using h
      have h5 : JExact (Y : PadicAlgCl P.val) (ord P Y) (ord P Y-0) := by
        have h := (JBound.intCast Y).exact hy.val
        simpa only [h3, sub_zero] using h
      exact h4.div_loss h5
    · exact hx.div_loss hy
  refine .inactive hjet he ?_
  rw [am, gain, large, if_neg ht]
  by_cases hm : ord P (X*Y) = 0
  · by_cases hp : P.val = 3 <;> norm_num [tax, e, hm, vd, wild, n, hp]
  · have h0 : 0 ≤ max 0 (1-ord P (X*Y)/3) := le_max_left _ _
    have h1 : 1-ord P (X*Y)/3 ≤ max 0 (1-ord P (X*Y)/3) := le_max_right _ _
    by_cases hp : P.val = 3 <;>
      simp only [tax, e, if_neg hm, vd, wild, n, Nat.cast_ofNat] <;>
      simp [hp] <;> norm_num <;> linarith only [h0,h1]

private theorem local_active (hX : X ≠ 0) (hY : Y ≠ 0) (hD : X-Y ≠ 0)
    (hmin : min (ord P X) (ord P Y) = 0) (ht : 29 ≤ ord P (X-Y)) :
    Shape.hex.Local P (15/8) ((X : PadicAlgCl P.val) / Y) (gain X Y P) := by
  have hx := ord_eq P hX
  have hy := ord_eq P hY
  have hd := ord_eq P hD
  rw [Int.cast_sub] at hd
  have hz : ord P Y = 0 := by
    by_cases h : ord P X = ord P Y
    · rwa [h, min_self] at hmin
    · have e := hx.val.sub_of_ne hy.val h
      rw [hmin] at e
      linarith only [ht, hd.val.unique e]
  have hjet : JExact ((X : PadicAlgCl P.val)/(Y : PadicAlgCl P.val) - 1) (ord P (X-Y)) (ord P (X-Y)-1) := by
    have h := hd.div_loss hy
    rw [sub_div, div_self hy.val.ne, hz, sub_zero] at h
    exact h
  let c := Shape.hex.depth P.val true (ord P (X-Y))
  have hc : 55/2 ≤ c := by
    by_cases hp : P.val = 3 <;>
      norm_num [c, depth, vf, vd, wild, n, hp] <;> linarith
  refine .active true c (c-1) hjet.bound ?_ le_rfl le_rfl (by linarith) (by linarith) ?_
  · by_cases hp : P.val = 3 <;> norm_num [vd, wild, n, hp] <;> linarith
  have ht0 : 0 ≤ tax (X*Y) P := by
    unfold tax; split
    · exact le_rfl
    · exact le_max_left _ _
  have hs := high_score hc
  rw [gain, large, if_pos ht]
  by_cases hp : P.val = 3 <;>
    norm_num [c, depth, vf, vd, wild, n, hp] at hs ⊢ <;> linarith only [hs,ht0]

theorem local_gain (hX : X ≠ 0) (hY : Y ≠ 0) (hD : X-Y ≠ 0)
    (hc : X.natAbs.Coprime Y.natAbs) :
    Shape.hex.Local P (15/8) ((X : PadicAlgCl P.val) / Y) (gain X Y P) := by
  have hm := ord_min P hX hY hc
  by_cases ht : 29 ≤ ord P (X-Y)
  · exact local_active P hX hY hD hm ht
  · exact local_inactive P hX hY hm ht

#print axioms local_gain
end OAI.NumberTheory.Beal.Cyclic.Height
