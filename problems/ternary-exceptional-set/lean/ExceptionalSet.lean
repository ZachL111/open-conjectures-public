import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite algebra in the exceptional set paper. No analytic estimate
or density statement is assumed or proved in these checks.
-/
namespace ExceptionalSet

def form {R : Type*} [CommRing R] (x y z : R) := x*y + x*z + y*z

theorem linearization (M u i j z : ℤ) :
    form (i*M+u) (j*M-u) z =
    M*((i+j)*z+(j-i)*u+i*j*M)-u^2 := by
  unfold form; ring

theorem diagonalization (x y z : ℤ) :
    4*form x y z = (x+y+2*z)^2-(x-y)^2-(2*z)^2 := by
  unfold form; ring

theorem inverse (x y z U V Z : ℤ)
    (hu : U = x+y+2*z) (hv : V = x-y) (hz : Z = 2*z) :
    U-Z+V = 2*x ∧ U-Z-V = 2*y := by
  constructor <;> linarith

theorem translate {R : Type*} [CommRing R] (x y z a b c : R) :
    form (x+a) (y+b) (z+c) - form x y z =
    form a b c + x*(b+c) + y*(a+c) + z*(a+b) := by
  unfold form; ring

/-- The translation kernel argument works in particular in Z/qZ. -/
theorem kernel {R : Type*} [CommRing R] (a b c : R) :
    (b+c=0 ∧ a+c=0 ∧ a+b=0) ↔ (a=b ∧ b=c ∧ 2*a=0) := by
  constructor
  · rintro ⟨hbc,hac,hab⟩
    have hab' : a=b := add_right_cancel (hac.trans hbc.symm)
    have hbc' : b=c := add_left_cancel (hab.trans hac.symm)
    exact ⟨hab', hbc', by rw [two_mul]; rw [← hab'] at hab; exact hab⟩
  · rintro ⟨rfl,rfl,h⟩
    rw [two_mul] at h
    exact ⟨h,h,h⟩

theorem collision (M t i j z i' j' z' : ℤ) :
    form (i*M+t) (j*M-t) z - form (i'*M+t) (j'*M-t) z' =
    M*((i+j)*z-(i'+j')*z'+((j-i)-(j'-i'))*t-(i'*j'-i*j)*M) := by
  unfold form; ring

theorem split {R : Type*} [CommRing R] (x z : R) :
    form x (-x) z = -x^2 := by
  unfold form; ring

theorem ratio {K : Type*} [Field K] (x y z N : K) (h : x+y ≠ 0) :
    form x y z = N ↔ z = (N-x*y)/(x+y) := by
  rw [eq_div_iff h]
  unfold form
  rw [eq_sub_iff_add_eq]
  ring_nf

theorem firstLift (a b c : ℤ) :
    form (1+24*a) (1+24*b) (-1+24*c) ≡ -1 [ZMOD 48] ∧
    (1+24*a)*(1+24*b)*(-1+24*c) ≡ -1 [ZMOD 24] := by
  constructor
  · rw [Int.modEq_iff_dvd]
    refine ⟨-(c + 12*(a*b+a*c+b*c)), ?_⟩
    unfold form; ring
  · rw [Int.modEq_iff_dvd]
    refine ⟨a+b-c+24*(a*b-a*c-b*c)-576*a*b*c, ?_⟩
    ring

theorem secondLift (a b c : ℤ) :
    form (13+24*a) (1+24*b) (11+24*c) ≡ 23 [ZMOD 48] ∧
    (13+24*a)*(1+24*b)*(11+24*c) ≡ -1 [ZMOD 24] := by
  constructor
  · rw [Int.modEq_iff_dvd]
    refine ⟨-(3+6*a+12*b+7*c + 12*(a*b+a*c+b*c)), ?_⟩
    unfold form; ring
  · rw [Int.modEq_iff_dvd]
    refine ⟨-(6+11*a+143*b+13*c+24*(11*a*b+a*c+13*b*c)+576*a*b*c), ?_⟩
    ring

#print axioms linearization
#print axioms diagonalization
#print axioms inverse
#print axioms translate
#print axioms kernel
#print axioms collision
#print axioms split
#print axioms ratio
#print axioms firstLift
#print axioms secondLift

end ExceptionalSet
