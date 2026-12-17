import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A narrow integer enclosure and its preservation by an integer upper
bound rounded down to a permissible residue. The true last prime is r.
The variables s and d refer to the completed prefix before adjoining r. -/
namespace TightGap

theorem narrow {s d q r e : ℤ} (hs : e < s)
    (hq : 0 < q) (hr : q < r) (he : 2*e ≤ q)
    (h2 : s + r * (s - r*d) ≤ e) (hlim : r*d < s + d) :
    e < d ∧ s < r*d ∧ q*(s+d-r*d) < 2*d := by
  have hpos : 1 ≤ s+d-r*d := by omega
  have hprod : (r+1)*(s+d-r*d) ≤ d+e := by
    calc
      (r+1)*(s+d-r*d) = s+r*(s-r*d)+d := by ring
      _ ≤ d+e := by omega
  have hlow := mul_le_mul_of_nonneg_left hpos (show 0 ≤ r+1 by omega)
  have hde : e < d := by omega
  refine ⟨hde, ?_, ?_⟩
  · by_contra! h
    have hmul := mul_nonneg (show 0 ≤ r by omega) (sub_nonneg.mpr h)
    omega
  · have hmul := mul_le_mul_of_nonneg_right (show q ≤ r+1 by omega)
      (show 0 ≤ s+d-r*d by omega)
    omega

/-- The greatest admissible integer below the upper enclosure still
exceeds q, and it satisfies the lower test with any constant at least two. -/
theorem accept {s d q r A B F G z C : ℤ} {allowed : ℤ → Prop}
    (hd : 0 < d) (hq : 0 < q) (hr : q < r)
    (hF : 0 < F) (hG : 0 < G) (hC : 2 ≤ C)
    (hlo : A*d ≤ F*(s+d)) (hhi : G*(s+d) ≤ B*d)
    (hlim : r*d < s+d) (hgap : q*(s+d-r*d) < 2*d)
    (hrOK : allowed r) (hz : ∀ v, allowed v → v ≤ B/G → v ≤ z) :
    q < z ∧ A ≤ z*F + C*(F/q+1) := by
  have hfloor : r ≤ B/G := by
    apply (Int.le_ediv_iff_mul_le hG).mpr
    apply le_of_mul_le_mul_right _ hd
    calc
      r*G*d = G*(r*d) := by ring
      _ ≤ G*(s+d) := mul_le_mul_of_nonneg_left hlim.le hG.le
      _ ≤ B*d := hhi
  have hrz := hz r hrOK hfloor
  have h₁ : q*(A-r*F)*d ≤ 2*F*d := by
    calc
      q*(A-r*F)*d = q*(A*d)-q*r*F*d := by ring
      _ ≤ q*(F*(s+d))-q*r*F*d := by
        have := mul_le_mul_of_nonneg_left hlo hq.le
        omega
      _ = F*(q*(s+d-r*d)) := by ring
      _ ≤ F*(2*d) := mul_le_mul_of_nonneg_left hgap.le hF.le
      _ = 2*F*d := by ring
  have h₂ := le_of_mul_le_mul_right h₁ hd
  have h₃ : A-r*F ≤ 2*(F/q+1) := by
    apply le_of_mul_le_mul_left _ hq
    calc
      q*(A-r*F) ≤ 2*F := h₂
      _ ≤ 2*((F/q+1)*q) :=
        mul_le_mul_of_nonneg_left (Int.lt_ediv_add_one_mul_self F hq).le (by decide)
      _ = q*(2*(F/q+1)) := by ring
  have h₄ := mul_le_mul_of_nonneg_right hrz hF.le
  have h₅ := Int.ediv_nonneg hF.le hq.le
  have h₆ := mul_le_mul_of_nonneg_right hC (show 0 ≤ F/q+1 by omega)
  exact ⟨by omega, by omega⟩

#print axioms narrow
#print axioms accept
end TightGap
