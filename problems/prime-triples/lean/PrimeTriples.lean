import Mathlib.Data.Int.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebra in the prime triples paper. None of the limiting estimates is
formalized. The last theorem assumes the unbounded triples furnished
by the written argument and the defining rules for the derivative.
-/
namespace PrimeTriples

def output (p q r : ℤ) := p*q + p*r + q*r
def index (M u i j r : ℤ) := (i+j)*r + (j-i)*u + i*j*M

theorem changeVariables (M u i j r : ℤ) :
    output (i*M+u) (j*M-u) r = M * index M u i j r - u^2 := by
  unfold output index
  ring

theorem collision (M u i j k l r t : ℤ) (hM : 0 < M) :
    output (i*M+u) (j*M-u) r = output (k*M+u) (l*M-u) t ↔
    (i+j)*r - (k+l)*t + ((j-i)-(l-k))*u = (k*l-i*j)*M := by
  rw [changeVariables, changeVariables, sub_left_inj, mul_right_inj' hM.ne']
  unfold index
  constructor <;> intro h <;> linarith

theorem equalSlopeResidue (a b r t r' t' : ℤ) (hb : 0 < b)
    (heq : a*r - b*t = a*r' - b*t') :
    r ≡ r' [ZMOD b / Int.gcd b a] := by
  apply Int.ModEq.cancel_left_div_gcd hb
  rw [Int.modEq_iff_dvd]
  refine ⟨t'-t, ?_⟩
  linarith

theorem outputResidue (p q r : ℤ) :
    output p q r ≡ -(p^2) [ZMOD p+q] := by
  rw [Int.modEq_iff_dvd]
  refine ⟨-(p+r), ?_⟩
  unfold output
  ring

/-- Cleared denominators for the two local factors at an odd prime. -/
theorem localFactor (l : ℤ) :
    ((l-1)^2-1)*((l-1)*(l-2)+1) = (l-2)*((l-1)^3+1) := by
  ring

theorem derivativeImplication
    (D : ℕ → ℕ) (onPrime : ∀ p : ℕ, p.Prime → D p = 1)
    (leibniz : ∀ a b : ℕ, D (a*b) = D a * b + a * D b)
    (triples : ∀ N : ℕ, ∃ p q r : ℕ, N < p ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧
      (p*q+p*r+q*r).Prime) :
    ∀ N : ℕ, ∃ n > N, D (D n) = 1 := by
  intro N
  obtain ⟨p,q,r,hN,hp,hq,hr,hP⟩ := triples N
  refine ⟨p*q*r, ?_, ?_⟩
  · exact lt_of_lt_of_le hN
      ((Nat.le_mul_of_pos_right p hq.pos).trans (Nat.le_mul_of_pos_right _ hr.pos))
  · have heq : D (p*q*r) = p*q+p*r+q*r := by
      rw [leibniz, leibniz, onPrime _ hp, onPrime _ hq, onPrime _ hr]
      ring
    rw [heq, onPrime _ hP]

#print axioms changeVariables
#print axioms collision
#print axioms equalSlopeResidue
#print axioms outputResidue
#print axioms localFactor
#print axioms derivativeImplication

end PrimeTriples
