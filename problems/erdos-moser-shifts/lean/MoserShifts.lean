import Std

/-!
An arithmetic step in "Pairs of large prime divisors in the Erdős–Moser
equation". Use C = 2A, so that the quadratic identity has integer coefficients.
Input: two rows of the shift table after the local congruences, u = p − 1,
w = q − 1, and a positive common divisor g of u and w.
Output: a linear bound for g when the offsets differ, and a quadratic
bound for g when the offsets agree. No analytic estimates are assumed.
-/
namespace MoserShifts

/-- The four choices of (2A, B), in paper order, after eliminating b. -/
def Row (M C B : Int) : Prop :=
  (C = 2*M     ∧ B = 2*M-1) ∨
  (C = 2*M + 6 ∧ B = 2*M+4) ∨
  (C = 2*M + 1 ∧ B = 2*M)   ∨
  (C = 2*M + 5 ∧ B = 2*M+3)

/-- Cross-multiplication separates the four values B²/C.
An admissible odd M is positive or equal to −1. -/
theorem separate {M C B D E : Int}
    (hm : M = -1 ∨ 1 ≤ M) (r : Row M C B) (s : Row M D E)
    (h : C * E ^ 2 = D * B ^ 2) : C = D ∧ B = E := by
  rcases r with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
    rcases s with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  all_goals try exact ⟨rfl, rfl⟩
  all_goals
    rcases hm with rfl | hm
    · exact (by decide : ¬ _) h |>.elim
    have hsq := Int.mul_pos (show 0 < M by omega) (show 0 < M by omega)
    grind

/-- In the equal-offset case the linear terms cannot cancel. -/
theorem no_cancel {M C B D E u w : Int}
    (hm : M = -1 ∨ 1 ≤ M) (r : Row M C B) (s : Row M D E)
    (hc : 0 < C) (hu : 0 < u) (hw : 0 < w) (hne : u ≠ w)
    (heq : C * u^2 + 2*B*u = D * w^2 + 2*E*w) :
    2*B*u - 2*E*w ≠ 0 := by
  intro hz
  have hl : B*u = E*w := by grind
  have hq : C*u^2 = D*w^2 := by omega
  have hu2 := Int.mul_ne_zero (show u ≠ 0 by omega) (show u ≠ 0 by omega)
  have hx : C * E^2 = D * B^2 := by
    apply Int.eq_of_mul_eq_mul_right hu2
    calc
      C * E^2 * (u*u) = (C*u^2)*E^2 := by grind
      _ = (D*w^2)*E^2 := by rw [hq]
      _ = D * (E*w)^2 := by grind
      _ = D * (B*u)^2 := by rw [hl]
      _ = D * B^2 * (u*u) := by grind
  obtain ⟨cd, _⟩ := separate hm r s hx
  rw [← cd] at hq
  have hs := Int.eq_of_mul_eq_mul_left (show C ≠ 0 by omega) hq
  have hp : (u+w) * (u-w) = (u+w)*0 := by grind
  have := Int.eq_of_mul_eq_mul_left (show u+w ≠ 0 by omega) hp
  omega

/-- Integer output of the shift transformation. -/
def Shift (m u M C B : Int) : Prop :=
  Row M C B ∧ 0 < C ∧ (M = -1 ∨ 1 ≤ M) ∧ 2 ∣ u ∧
  2*m = C*u^2 + 2*B*u + 2*M

theorem shift_dvd {m u M C B : Int} (h : Shift m u M C B) : u ∣ m - M := by
  obtain ⟨_, _, _, ⟨v,hv⟩, h⟩ := h
  refine ⟨C*v + B, ?_⟩
  rw [hv] at h ⊢
  have hx : C*(2*v)^2 + 2*B*(2*v) + 2*M = 2*(2*v*(C*v+B)) + 2*M := by grind
  omega

/-- The finite divisibility dichotomy used in both analytic cases. -/
theorem dichotomy {m u w M N C D B E g : Int}
    (r : Shift m u M C B) (s : Shift m w N D E)
    (hu : 0 < u) (hw : 0 < w) (hne : u ≠ w)
    (gu : g ∣ u) (gw : g ∣ w) :
    (M ≠ N ∧ g ∣ M-N) ∨
    (M = N ∧ 2*B*u-2*E*w ≠ 0 ∧ g*g ∣ 2*B*u-2*E*w) := by
  by_cases h : M = N
  · subst N
    obtain ⟨r, hc, hm, _, hmu⟩ := r
    obtain ⟨s, _, _, _, hmw⟩ := s
    have heq : C*u^2 + 2*B*u = D*w^2 + 2*E*w := by omega
    refine Or.inr ⟨rfl, no_cancel hm r s hc hu hw hne heq, ?_⟩
    obtain ⟨v, hv⟩ := gu
    obtain ⟨z, hz⟩ := gw
    refine ⟨D*z^2-C*v^2, ?_⟩
    calc
      2*B*u - 2*E*w = D*w^2 - C*u^2 := by omega
      _ = g*g * (D*z^2-C*v^2) := by rw [hv,hz]; grind
  · refine Or.inl ⟨h, ?_⟩
    obtain ⟨v, hv⟩ := Int.dvd_trans gu (shift_dvd r)
    obtain ⟨z, hz⟩ := Int.dvd_trans gw (shift_dvd s)
    refine ⟨z-v, ?_⟩
    rw [Int.mul_sub]
    omega

private theorem build {m u C B L : Int} (hodd : m % 2 = 1) (hev : 2 ∣ u)
    (hc : 0 < C) (h : 2*m = C*u^2 + 2*B*u + L)
    (r : ∀ M : Int, 2*M = L → Row M C B) :
    ∃ M C B, Shift m u M C B := by
  obtain ⟨v,hv⟩ := hev
  let M := m - 2*(v*(C*v+B))
  have hlo : 2*M = L := by
    rw [hv] at h
    have hx : C*(2*v)^2 + 2*B*(2*v) = 4*(v*(C*v+B)) := by grind
    unfold M
    omega
  have hr := r M hlo
  have hm : M = -1 ∨ 1 ≤ M := by
    unfold Row at hr
    have : M % 2 = 1 := by unfold M; omega
    omega
  exact ⟨M,C,B,hr,hc,hm,⟨v,hv⟩,by omega⟩

/-- The four identities b p² = s m + d + c p, with p = u + 1. -/
def Local (m u b : Int) : Prop :=
  b*(u+1)^2 = m-1+(u+1) ∨
  b*(u+1)^2 = m+1+2*(u+1) ∨
  b*(u+1)^2 = 2*m-1+2*(u+1) ∨
  b*(u+1)^2 = 2*m+1+4*(u+1)

theorem of_local {m u b : Int} (hodd : m % 2 = 1) (hev : 2 ∣ u)
    (hb : 0 < b) (h : Local m u b) : ∃ M C B, Shift m u M C B := by
  rcases h with h | h | h | h
  · exact build (C:=2*b) (B:=2*b-1) (L:=2*b) hodd hev
      (by omega) (by grind) (by unfold Row; omega)
  · exact build (C:=2*b) (B:=2*b-2) (L:=2*b-6) hodd hev
      (by omega) (by grind) (by unfold Row; omega)
  · exact build (C:=b) (B:=b-1) (L:=b-1) hodd hev
      (by omega) (by grind) (by unfold Row; omega)
  · exact build (C:=b) (B:=b-2) (L:=b-5) hodd hev
      (by omega) (by grind) (by unfold Row; omega)

private theorem bound {g x : Int} (h : x ≠ 0) (hd : g ∣ x) : g ≤ ↑x.natAbs :=
  Int.le_of_dvd (by omega) (Int.dvd_natAbs.mpr hd)

/-- Main arithmetic estimate. The hypotheses can be applied to any positive
common divisor g, in particular the gcd. No numerical lower bound on m is used. -/
theorem common_divisor {m u w b c g : Int}
    (hodd : m % 2 = 1) (eu : 2 ∣ u) (ew : 2 ∣ w)
    (hb : 0 < b) (hc : 0 < c) (r : Local m u b) (s : Local m w c)
    (hu : 0 < u) (hw : 0 < w) (hne : u ≠ w) (gu : g ∣ u) (gw : g ∣ w) :
    ∃ M N C D B E, Shift m u M C B ∧ Shift m w N D E ∧
    ((M ≠ N ∧ g ≤ ↑(M-N).natAbs) ∨
     (M = N ∧ g*g ≤ ↑((2*B*u).natAbs + (2*E*w).natAbs))) := by
  obtain ⟨M,C,B,r⟩ := of_local hodd eu hb r
  obtain ⟨N,D,E,s⟩ := of_local hodd ew hc s
  refine ⟨M,N,C,D,B,E,r,s,?_⟩
  rcases dichotomy r s hu hw hne gu gw with ⟨h,d⟩ | ⟨h,hne,d⟩
  · exact Or.inl ⟨h,bound (by omega) d⟩
  · exact Or.inr ⟨h,Int.le_trans (bound hne d) (Int.ofNat_le.mpr (Int.natAbs_sub_le _ _))⟩

#print axioms separate
#print axioms dichotomy
#print axioms of_local
#print axioms common_divisor
end MoserShifts
