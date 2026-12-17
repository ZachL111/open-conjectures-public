import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite algebra in the ternary form paper. No analytic estimate
or density statement is assumed or proved in these checks.
-/
namespace Ternary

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

theorem oddResidue (a b c : ℤ) :
    form (2*a+1) (2*b+1) (2*c+1) ≡ 3 [ZMOD 4] := by
  rw [Int.modEq_iff_dvd]
  refine ⟨-(a*b+a*c+b*c+a+b+c), ?_⟩
  unfold form; ring

#print axioms linearization
#print axioms diagonalization
#print axioms inverse
#print axioms translate
#print axioms kernel
#print axioms oddResidue

end Ternary
