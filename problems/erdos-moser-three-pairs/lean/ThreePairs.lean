import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Ring

/-! The algebra behind the three-pair obstruction. -/
namespace MoserThreePairs

theorem completion {p q Y D c : ℤ}
    (h : D*p*q = Y*(p+q)+c) :
    Y*p*q - (p-1)*(q-1)*(Y+D) = D*(q-1)+(D*p-Y)-c := by
  calc
    _ = D*(q-1)+(D*p-Y)-c + (Y*(p+q)+c-D*p*q) := by ring
    _ = _ := by rw [h]; ring

theorem common_divisor {p q Y D c h : ℤ}
    (hp : h ∣ p-1) (hq : h ∣ q-1)
    (he : D*p*q = Y*(p+q)+c) :
    h ∣ 2*Y*p*q - (D-c) := by
  obtain ⟨u,hu⟩ := hp
  obtain ⟨v,hv⟩ := hq
  refine ⟨(Y+D)*(u*q+v) + Y*(u*q+v-u-v), ?_⟩
  calc
    _ = (Y+D)*((p-1)*q+(q-1)) +
        Y*((p-1)*q+(q-1)-(p-1)-(q-1)) +
        (Y*(p+q)+c-D*p*q) := by ring
    _ = _ := by rw [he, hu, hv]; ring

variable {R : Type*} [CommRing R]

def quartic (x y z : R) : R :=
  x^2+y^2+z^2-2*(x*y+y*z+z*x)

theorem three_minors (x y u v w z : R) :
    ((x*v-u*y)*(u*z-w*v)*(w*y-x*z))^2 =
      quartic (x*y*(u*z-w*v)^2) (u*v*(w*y-x*z)^2) (w*z*(x*v-u*y)^2) := by
  unfold quartic
  ring

theorem shear (l x y u v : R) : (x-l*y)*v-(u-l*v)*y=x*v-u*y := by ring

theorem polynomial (s e a c D q : R) :
    let b := e*a+s-e*(D+c)
    let F := s+e*(D*(q-1)+a-c)
    e*D^2*(s+e*(a*q^2-c*q)) =
      a*F^2-(2*a*b+e*c*D)*F+(a*b^2+e*c*D*b+e*D^2*s) := by
  dsimp
  ring

#print axioms completion
#print axioms common_divisor
#print axioms three_minors
#print axioms shear
#print axioms polynomial
end MoserThreePairs
