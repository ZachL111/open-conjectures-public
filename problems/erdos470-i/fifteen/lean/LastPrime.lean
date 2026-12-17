import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! # The last prime test at excess fifteen

All quantities here are integers. The first hypothesis on the excess is the
value at exponent two bounded by the true excess. The second is positivity
at the limiting exponent. No floating-point operations are modeled. -/
namespace LastPrime

theorem enclosure {s d q r : ℤ} (hs : 15 < s) (hd : 0 < d)
    (hq : 0 < q) (hr : q < r)
    (h2 : s + r * (s - r * d) ≤ 15)
    (hlim : r * d < s + d) :
    s < r*d ∧ q * (s + d - r*d) ≤ 16*d := by
  have h0 : 0 ≤ r := by omega
  constructor
  · by_contra! h
    have hmul := mul_nonneg h0 (sub_nonneg.mpr h)
    omega
  · have hgap : 0 ≤ s + d - r*d := by omega
    have hu := mul_le_mul_of_nonneg_right (show q ≤ r+1 by omega) hgap
    calc
      q * (s+d-r*d) ≤ (r+1) * (s+d-r*d) := hu
      _ = s + r * (s-r*d) + d := by ring
      _ ≤ 16*d := by omega

/-- Acceptance by the rounded integer test, given rational enclosures
for (s+d)/d by A/F and B/G. -/
theorem accepts {s d q r A B F G : ℤ} (hd : 0 < d)
    (hq : 0 < q) (hr : q < r) (hF : 0 < F) (hG : 0 < G)
    (hlo : A*d ≤ F*(s+d)) (hhi : G*(s+d) ≤ B*d)
    (hlim : r*d < s+d) (hgap : q*(s+d-r*d) ≤ 16*d) :
    q < B/G ∧ A ≤ (B/G)*F + 16*(F/q+1) := by
  have hfloor : r ≤ B/G := by
    apply (Int.le_ediv_iff_mul_le hG).mpr
    apply le_of_mul_le_mul_right _ hd
    calc
      r*G*d = G*(r*d) := by ring
      _ ≤ G*(s+d) := mul_le_mul_of_nonneg_left hlim.le hG.le
      _ ≤ B*d := hhi
  refine ⟨lt_of_lt_of_le hr hfloor, ?_⟩
  have h₁ : q*(A-r*F)*d ≤ 16*F*d := by
    calc
      q*(A-r*F)*d = q*(A*d)-q*r*F*d := by ring
      _ ≤ q*(F*(s+d))-q*r*F*d :=
        by have := mul_le_mul_of_nonneg_left hlo hq.le
           omega
      _ = F*(q*(s+d-r*d)) := by ring
      _ ≤ F*(16*d) := mul_le_mul_of_nonneg_left hgap hF.le
      _ = 16*F*d := by ring
  have h₂ := le_of_mul_le_mul_right h₁ hd
  have h₃ : A-r*F ≤ 16*(F/q+1) := by
    apply le_of_mul_le_mul_left _ hq
    calc
      q*(A-r*F) ≤ 16*F := h₂
      _ ≤ 16*((F/q+1)*q) :=
        mul_le_mul_of_nonneg_left (Int.lt_ediv_add_one_mul_self F hq).le (by decide)
      _ = q*(16*(F/q+1)) := by ring
  have h₄ := mul_le_mul_of_nonneg_right hfloor hF.le
  omega

#print axioms enclosure
#print axioms accepts
end LastPrime
