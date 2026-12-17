import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! # The integer test with unrestricted final exponents

If the last exponent is one the target integer is r+1. If it
is at least two the target is r. We assume the exact bounds on
the index at the minimum and limiting exponents in the latter case.
-/
namespace Boundary

def Close (s d q z : ℤ) : Prop :=
  q < z ∧ z*d < s+d ∧ q*(s+d-z*d) ≤ 19*d

theorem single {s d q r : ℤ} (hq : 0 < q) (hr : q < r) (hd : q ≤ d)
    (he : 0 < s-r*d) (he' : s-r*d ≤ 18) : Close s d q (r+1) := by
  refine ⟨by omega, ?_, ?_⟩
  · linarith
  · have hx := mul_le_mul_of_nonneg_left he' hq.le
    linarith

theorem higher {s d q r : ℤ} (hr : q < r) (hd : 0 < d)
    (he : s+r*(s-r*d) ≤ 18) (hu : r*d < s+d) : Close s d q r := by
  refine ⟨hr, hu, ?_⟩
  calc
    q*(s+d-r*d) ≤ (r+1)*(s+d-r*d) :=
      mul_le_mul_of_nonneg_right (by omega) (by omega)
    _ = s+r*(s-r*d)+d := by ring
    _ ≤ 19*d := by omega

/-- Acceptance by the rounded integer test, given rational enclosures
for (s+d)/d by A/F and B/G. -/
theorem accepts {s d q r A B F G : ℤ} (hd : 0 < d)
    (hq : 0 < q) (hr : q < r) (hF : 0 < F) (hG : 0 < G)
    (hlo : A*d ≤ F*(s+d)) (hhi : G*(s+d) ≤ B*d)
    (hlim : r*d < s+d) (hgap : q*(s+d-r*d) ≤ 19*d) :
    q < B/G ∧ A ≤ (B/G)*F + 19*(F/q+1) := by
  have hfloor : r ≤ B/G := by
    apply (Int.le_ediv_iff_mul_le hG).mpr
    apply le_of_mul_le_mul_right _ hd
    calc
      r*G*d = G*(r*d) := by ring
      _ ≤ G*(s+d) := mul_le_mul_of_nonneg_left hlim.le hG.le
      _ ≤ B*d := hhi
  refine ⟨lt_of_lt_of_le hr hfloor, ?_⟩
  have h₁ : q*(A-r*F)*d ≤ 19*F*d := by
    calc
      q*(A-r*F)*d = q*(A*d)-q*r*F*d := by ring
      _ ≤ q*(F*(s+d))-q*r*F*d :=
        by have := mul_le_mul_of_nonneg_left hlo hq.le
           omega
      _ = F*(q*(s+d-r*d)) := by ring
      _ ≤ F*(19*d) := mul_le_mul_of_nonneg_left hgap hF.le
      _ = 19*F*d := by ring
  have h₂ := le_of_mul_le_mul_right h₁ hd
  have h₃ : A-r*F ≤ 19*(F/q+1) := by
    apply le_of_mul_le_mul_left _ hq
    calc
      q*(A-r*F) ≤ 19*F := h₂
      _ ≤ 19*((F/q+1)*q) :=
        mul_le_mul_of_nonneg_left (Int.lt_ediv_add_one_mul_self F hq).le (by decide)
      _ = q*(19*(F/q+1)) := by ring
  have h₄ := mul_le_mul_of_nonneg_right hfloor hF.le
  omega


/-- Together these implications cover both choices of target integer. -/
theorem test {s d q r A B F G : ℤ} (hd : q ≤ d) (hq : 0 < q) (hr : q < r)
    (hF : 0 < F) (hG : 0 < G)
    (hlo : A*d ≤ F*(s+d)) (hhi : G*(s+d) ≤ B*d)
    (h : (0 < s-r*d ∧ s-r*d ≤ 18) ∨ (s+r*(s-r*d) ≤ 18 ∧ r*d < s+d)) :
    q < B/G ∧ A ≤ (B/G)*F + 19*(F/q+1) := by
  have hd' := lt_of_lt_of_le hq hd
  rcases h with ⟨e,f⟩ | ⟨e,f⟩
  · obtain ⟨i,j,k⟩ := single hq hr hd e f
    exact accepts hd' hq i hF hG hlo hhi j k
  · obtain ⟨i,j,k⟩ := higher hr hd' e f
    exact accepts hd' hq i hF hG hlo hhi j k

#print axioms single
#print axioms higher
#print axioms accepts
#print axioms test
end Boundary
