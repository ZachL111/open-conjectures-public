import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The integral identities underlying the quadratic-point construction.
The matrices act by change of basis Mᵀ B M, where
M has rows (a,b), (k*c,d) and B has rows (k*g,-k*u), (-k*u,h).
The final inequality separates distinct representatives in the plane,
using the distance formula in the manuscript.
-/
namespace EgyptianPoints

def gNew (k g u h a c : ℤ) := a^2*g - 2*k*a*c*u + k*c^2*h
def hNew (k g u h b d : ℤ) := k*b^2*g - 2*k*b*d*u + d^2*h
def uNew (k g u h a b c d : ℤ) := (a*d+k*b*c)*u - a*b*g - c*d*h

theorem covariant (k g u h a b c d : ℤ) :
    gNew k g u h a c * hNew k g u h b d -
    k * (uNew k g u h a b c d)^2 =
    (a*d-k*b*c)^2 * (g*h-k*u^2) := by
  unfold gNew hNew uNew
  ring

theorem stable (k g u h a b c d : ℤ) (det : a*d-k*b*c = 1)
    (surface : g*h-k*u^2 = 1) :
    gNew k g u h a c * hNew k g u h b d -
    k * (uNew k g u h a b c d)^2 = 1 := by
  rw [covariant, det, surface]
  norm_num

theorem distanceIdentity (k g u h j v m : ℤ)
    (p : g*h-k*u^2 = 1) (q : j*m-k*v^2 = 1) :
    g*j*(g*m + j*h - 2*k*u*v - 2) =
    (g-j)^2 + k*(u*j-v*g)^2 := by
  calc
    _ = (g-j)^2 + k*(u*j-v*g)^2 +
        j^2 * (g*h-k*u^2-1) + g^2 * (j*m-k*v^2-1) := by ring
    _ = _ := by rw [p, q]; ring

theorem separated (k g u h j v m : ℤ) (hk : 0 < k)
    (hg : 0 < g) (hj : 0 < j)
    (p : g*h-k*u^2 = 1) (q : j*m-k*v^2 = 1)
    (ne : g ≠ j ∨ u ≠ v) :
    3 ≤ g*m + j*h - 2*k*u*v := by
  have pos : 0 < (g-j)^2 + k*(u*j-v*g)^2 := by
    by_cases same : g = j
    · subst j
      have hne : u ≠ v := ne.resolve_left (by simp)
      have diff : u*g-v*g ≠ 0 := by
        rw [← sub_mul]
        exact mul_ne_zero (sub_ne_zero.mpr hne) hg.ne'
      have sq := sq_pos_of_ne_zero diff
      exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hk sq)
    · exact add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero (sub_ne_zero.mpr same))
        (mul_nonneg hk.le (sq_nonneg _))
  rw [← distanceIdentity k g u h j v m p q] at pos
  have big : 0 < g*m + j*h - 2*k*u*v - 2 :=
    pos_of_mul_pos_right pos (mul_pos hg hj).le
  omega

#print axioms covariant
#print axioms stable
#print axioms distanceIdentity
#print axioms separated
end EgyptianPoints
