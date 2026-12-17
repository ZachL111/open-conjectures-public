import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Check the dimension-nine scalar test on the whole interval.
Also verify two inequalities from the projections onto the contact plane.
Definitions of the cuts and all geometric reductions are in main.tex.
-/
namespace Strips

noncomputable def U (x : ℝ) :=
  (x-x^2/9)^2 + ((1+x)*(1/2-x))*((1+x)*(7/16-x))/81 -
    (80/81)*x^2*((1+x)*(1/2-x)+(1+x)*(7/16-x))
noncomputable def W (x : ℝ) :=
  U x ^ 2 - (2*x*(1/9-x))^2*((1+x)*(1/2-x))*((1+x)*(7/16-x))

set_option maxHeartbeats 2000000 in
theorem positive (x : ℝ) (lo : 1/9 ≤ x) (hi : x ≤ 1/3) :
    0 < U x ∧ 0 < W x := by
  let l := (3-9*x)/2
  let r := (9*x-1)/2
  have hl : 0 ≤ l := by unfold l; linarith
  have hr : 0 ≤ r := by unfold r; linarith
  have total : l+r = 1 := by unfold l r; ring
  have strong : 0 < l ∨ 0 < r := by
    by_cases h : 0 < l
    · exact Or.inl h
    · exact Or.inr (by linarith)
  have p : 52488 * U x =
      225*l^4+1490*l^3*r+4401*l^2*r^2+6228*l*r^3+3348*r^4 := by
    unfold l r U
    ring
  have q : 306110016 * W x =
      5625*l^8+74500*l^7*r+349750*l^6*r^2+698540*l^5*r^3+725201*l^4*r^4+
      1355064*l^3*r^5+3025656*l^2*r^6+3016224*l*r^7+1038096*r^8 := by
    unfold l r W U
    ring
  constructor
  · apply pos_of_mul_pos_right _ (show (0:ℝ) ≤ 52488 by norm_num)
    rw [p]
    rcases strong with ha|ha <;> positivity
  · apply pos_of_mul_pos_right _ (show (0:ℝ) ≤ 306110016 by norm_num)
    rw [q]
    rcases strong with ha|ha <;> positivity

set_option maxHeartbeats 2000000 in
theorem scalar (x p q c : ℝ) (lo : 1/9 ≤ x) (hi : x ≤ 1/3)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (ep : p^2 = (1+x)*(1/2-x))
    (eq : q^2 = (1+x)*(7/16-x)) (ec : c^2 = 80/81) :
    0 < x - x^2/9 + p*q/9 - c*x*(p+q) := by
  let v := 2*x*(1/9-x)
  let m := x - x^2/9 + p*q/9
  let n := c*x*(p+q)
  obtain ⟨hu, hw⟩ := positive x lo hi
  have h : W x = U x ^ 2 - (v*p*q)^2 := by
    unfold W v
    rw [← ep, ← eq]
    ring
  have hu' : 0 < U x + v*p*q := by
    rw [h] at hw
    by_contra! h0
    nlinarith [mul_nonpos_of_nonpos_of_nonneg h0 (show 0 ≤ U x - v*p*q by linarith)]
  have diff : m^2-n^2 = U x + v*p*q := by
    unfold U m n v
    rw [← ep, ← eq, mul_pow (c*x), mul_pow c, ec]
    ring
  have mp : 0 < m := by
    unfold m
    nlinarith [mul_nonneg hp hq, mul_nonneg (show 0 ≤ x by linarith) (show 0 ≤ 9-x by linarith)]
  change 0 < m-n
  by_contra! h0
  nlinarith [mul_nonpos_of_nonpos_of_nonneg h0 (show 0 ≤ m+n by linarith)]

theorem side (r z w e f u : ℝ) (hr : 0 < r) (hu : 0 ≤ u) (hur : u ≤ r)
    (hz : z ≤ r) (hw : w ≤ r) (he : 0 ≤ e) (hf : 0 ≤ f)
    (hl : r*(u-z) ≤ e) (hk : r*(u-w) ≤ f) :
    u^2 ≤ e+f+z*w := by
  have one (a b t : ℝ) (hb : 0 ≤ b) (hb' : b ≤ r) (ht : 0 ≤ t)
      (h : r*(u-a) ≤ t) : b*u ≤ t+a*b := by
    by_cases ha : u ≤ a
    · nlinarith [mul_le_mul_of_nonneg_left ha hb]
    · nlinarith [mul_nonneg (sub_nonneg.mpr hb') (show 0 ≤ u-a by linarith)]
  by_cases h : 0 ≤ w
  · nlinarith [one z w e h hw he hl, one w u f hu hur hf hk]
  by_cases k : 0 ≤ z
  · nlinarith [one w z f k hz hf hk, one z u e hu hur he hl]
  nlinarith [mul_nonneg (show 0 ≤ -z by linarith) (show 0 ≤ -w by linarith),
    mul_nonneg (show 0 ≤ r-u by linarith) hu, mul_nonneg hr.le (show 0 ≤ -z by linarith)]

theorem clipping (s a b t v e f : ℝ)
    (ht : a ≤ t) (hv : b ≤ v) (ht' : t ≤ s) (hv' : v ≤ s)
    (he : s*(t-a) ≤ e) (hf : s*(v-b) ≤ f) :
    t*v ≤ a*b+e+f := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hv'),
    mul_nonneg (sub_nonneg.mpr hv) (show 0 ≤ s-a by linarith)]

#print axioms positive
#print axioms scalar
#print axioms side
#print axioms clipping
end Strips
