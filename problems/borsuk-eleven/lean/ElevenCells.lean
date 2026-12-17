import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
The integer generators of the three cells and the reverse-spectrum
calculation. The proof that the generators suffice is in the paper.
-/
namespace ElevenCells

abbrev V := ℤ × ℤ × ℤ × ℤ
def scalar (x y : V) := x.1 * y.1 + x.2.1 * y.2.1 +
  x.2.2.1 * y.2.2.1 + x.2.2.2 * y.2.2.2

def verify (n k : ℤ) (points : List V) : Bool :=
  points.all fun x => points.all fun y =>
    decide (0 < scalar x y ∧ n^2 * scalar x x * scalar y y ≤ (k * scalar x y)^2)

def signs : List ℤ := [-1, 1]

def pole : List V := signs.flatMap fun i =>
  signs.flatMap fun j => signs.map fun l => (i, j, l, 3)

def cube : List V :=
  [(5,2,0,0), (5,0,2,0), (2,5,0,0), (0,5,2,0), (2,0,5,0), (0,2,5,0)] ++
  signs.flatMap (fun i => [(16,16,0,9*i), (16,0,16,9*i), (0,16,16,9*i), (2,2,2,3*i)])

def edge : List V :=
  signs.flatMap (fun i => [(5,2*i,0,0), (5,0,2*i,0), (16,16*i,0,9), (16,0,16*i,9)] ++
    signs.flatMap (fun j => [(2,2*i,2*j,3), (1,i,j,3)]))

set_option maxRecDepth 4000 in
set_option maxHeartbeats 2000000 in
theorem check_lists : verify 1 2 pole ∧ verify 4 29 cube ∧ verify 81 593 edge := by
  decide +kernel

/-- For spectra (a,a,a,-3a) and (b,b,c,-2b-c) written in decreasing
order, let d bound both squared orbit diameters and equal the squared
distance after reversing the second list. -/
theorem top (a b c d : ℝ) (hb : c ≤ b) (hc : -b ≤ c)
    (ha : 32 * a^2 ≤ d)
    (hy : 2 * ((3*b+c)^2 + (b-c)^2) ≤ d)
    (hd : d = (a+2*b+c)^2 + (a-c)^2 + (a-b)^2 + (-3*a-b)^2) :
    a = b ∧ c = b ∧ d = 32*a^2 := by
  have eq : d = 16*a^2 + ((3*b+c)^2 + (b-c)^2) - 4*(a-b)^2 := by
    rw [hd]; ring
  have h : (a-b)^2 ≤ 0 := by linarith
  have hab : a = b := by nlinarith
  subst b
  have h' : d = 32*a^2 := by linarith
  have h'' : (a+c)^2 = 4*a^2 := by linarith
  have he : c = a := by nlinarith [mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ 2*(a+c) by linarith)]
  exact ⟨rfl, he, h'⟩

#print axioms check_lists
#print axioms top
end ElevenCells
