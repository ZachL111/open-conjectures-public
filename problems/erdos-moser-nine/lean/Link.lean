import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.Ring.Int

namespace MoserLink

def F (x : ℤ) := (x^2 - 1)*(4*x^2 - 1)

theorem reduce {q m b U W : ℤ}
    (hu : U ∣ F m) (hw : q - 1 ∣ W * U) (hc : q - 1 ∣ m - b) :
    q - 1 ∣ W * F b := by
  obtain ⟨v,hv⟩ := hu
  obtain ⟨w,he⟩ := hw
  obtain ⟨t,ht⟩ := hc
  refine ⟨w*v - W*t*(m+b)*(4*(m^2+b^2)-5), ?_⟩
  calc
    W * F b = W * F m - W*(m-b)*(m+b)*(4*(m^2+b^2)-5) := by unfold F; ring
    _ = _ := by rw [hv,ht,← mul_assoc W U v,he]; ring

theorem first_shift {q m a U W : ℤ}
    (hq : 2 ≤ q) (ha : 2 ≤ a) (hm : 0 < m)
    (hu : 0 < U) (hw : 0 < W) (hs : m = a*q^2 - q + 1)
    (hU : U ∣ F m) (hW : q - 1 ∣ W * U) (hcap : W * U ≤ 6*m) :
    q^9 * U ≤ 768 * m^5 := by
  have hc : q - 1 ∣ m - a := ⟨a*(q+1)-1,by rw [hs]; ring⟩
  have hd := reduce hU hW hc
  have a2 : 4 ≤ a^2 := by nlinarith
  have fp : 0 < F a := mul_pos (by linarith) (by linarith)
  have fb : F a ≤ 4 * a^4 := by unfold F; nlinarith
  have qb := Int.le_of_dvd (mul_pos hw fp) hd
  have q0 : 0 < q := by omega
  have q1 : q ≤ 8*W*a^4 := by
    linarith only [hq,qb,mul_le_mul_of_nonneg_left fb hw.le]
  have a1 : a*q^2 ≤ 2*m := by
    nlinarith only [hs, mul_le_mul_of_nonneg_right ha (sq_nonneg q),sq_nonneg (q-1)]
  have a4 := pow_le_pow_left₀ (show 0 ≤ a*q^2 by positivity) a1 4
  calc
    q^9 * U = q * (q^8*U) := by ring
    _ ≤ (8*W*a^4) * (q^8*U) := mul_le_mul_of_nonneg_right q1 (by positivity)
    _ = 8*(W*U)*(a*q^2)^4 := by ring
    _ ≤ 8*(6*m)*(2*m)^4 := by
      exact mul_le_mul (mul_le_mul_of_nonneg_left hcap (by decide)) a4
        (by positivity) (by positivity)
    _ = _ := by ring

#print axioms first_shift
end MoserLink
