import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Finite parts of the large-square argument. The product rule and D(p)=1
are explicit hypotheses. No prime counting estimate is formalized here.
-/

namespace SquarefreeDerivative

def SqFree (a : ℕ) : Prop := ∀ p : ℕ, p.Prime → ¬ p*p ∣ a

variable {D : ℕ → ℕ}

/-- Each logarithmic derivative of a squarefree input is reduced. -/
theorem primitive (leib : ∀ a b, D (a*b) = a * D b + b * D a)
    (prime : ∀ p : ℕ, p.Prime → D p = 1)
    {a : ℕ} (ha : SqFree a) : a.Coprime (D a) := by
  apply Nat.coprime_of_dvd
  intro p hp hpa hpd
  obtain ⟨m, rfl⟩ := hpa
  rw [leib, prime p hp, mul_one] at hpd
  have hm : p ∣ m := (Nat.dvd_add_right (dvd_mul_right p (D m))).mp hpd
  exact ha p hp (mul_dvd_mul_left p hm)

/-- Reduced fractions with the same cross product have equal input. -/
theorem same_input {a c : ℕ} (ha : a.Coprime (D a)) (hc : c.Coprime (D c))
    (h : c * D a = a * D c) : a = c := by
  have hm : a ∣ c * D a := h.symm ▸ dvd_mul_right a (D c)
  have hn : c ∣ a * D c := h ▸ dvd_mul_right c (D a)
  exact Nat.dvd_antisymm (ha.dvd_of_dvd_mul_right hm) (hc.dvd_of_dvd_mul_right hn)

/-- Congruence at a common complementary factor. -/
theorem determinant (leib : ∀ a b, D (a*b) = a * D b + b * D a)
    {a b c M : ℕ} (hc : M.Coprime b)
    (ha : M ∣ D (a*b)) (hd : M ∣ D (c*b)) :
    M ∣ a * D c - c * D a := by
  rw [leib] at ha hd
  have h₁ := ha.modEq_zero_nat.mul_left c
  have h₂ := hd.modEq_zero_nat.mul_left a
  have h : a*c*D b+b*(c*D a) ≡ a*c*D b+b*(a*D c) [MOD M] := by
    rw [show a*c*D b+b*(c*D a) = c*(a*D b+b*D a) by ring,
        show a*c*D b+b*(a*D c) = a*(c*D b+b*D c) by ring]
    simp only [mul_zero] at h₁ h₂
    exact h₁.trans h₂.symm
  have hdiv := (Nat.ModEq.add_left_cancel' _ h).dvd'
  rw [← Nat.mul_sub] at hdiv
  exact hc.dvd_of_dvd_mul_left hdiv

noncomputable def slope (D : ℕ → ℕ) (a : ℕ) : ℝ := (D a : ℝ) / (a : ℝ)

/-- The spacing argument holds with any modulus, in particular p². -/
theorem spacing (leib : ∀ a b, D (a*b) = a * D b + b * D a)
    {a b c M : ℕ} (hc : M.Coprime b) (ha : M ∣ D (a*b)) (hd : M ∣ D (c*b))
    {A : ℝ} (apos : 0 < a) (cpos : 0 < c)
    (haA : (a : ℝ) ≤ 2*A) (hcA : (c : ℝ) ≤ 2*A)
    (hlt : slope D a < slope D c) :
    (M : ℝ) ≤ 4*A^2 * (slope D c - slope D a) := by
  have hpos : 0 < (a : ℝ) := by exact_mod_cast apos
  have hpos' : 0 < (c : ℝ) := by exact_mod_cast cpos
  have hlt' := hlt
  unfold slope at hlt'
  rw [div_lt_div_iff₀ hpos hpos', mul_comm _ (c : ℝ), mul_comm _ (a : ℝ)] at hlt'
  have hnat : c * D a < a * D c := by exact_mod_cast hlt'
  have hle := Nat.le_of_dvd (Nat.sub_pos_of_lt hnat) (determinant leib hc ha hd)
  have hdet : (M : ℝ) ≤ (a : ℝ)*D c - (c : ℝ)*D a := by
    have hh : (M : ℝ) ≤ ((a * D c - c * D a : ℕ) : ℝ) := by exact_mod_cast hle
    rwa [Nat.cast_sub hnat.le, Nat.cast_mul, Nat.cast_mul] at hh
  have heq : (a : ℝ)*D c - (c : ℝ)*D a =
      (a : ℝ)*c * (slope D c - slope D a) := by
    unfold slope
    rw [mul_sub, mul_assoc, mul_div_cancel₀ _ hpos'.ne', mul_comm (a : ℝ) (c : ℝ),
        mul_assoc, mul_div_cancel₀ _ hpos.ne']
  rw [heq] at hdet
  have hu : (a : ℝ)*c ≤ 4*A^2 := by
    have h2 : 0 ≤ 2*A := hpos.le.trans haA
    calc
      _ ≤ (2*A)*(2*A) := mul_le_mul haA hcA hpos'.le h2
      _ = _ := by ring
  exact hdet.trans (mul_le_mul_of_nonneg_right hu (sub_nonneg.mpr hlt.le))

/-- The bound on the number of solutions after indexing by increasing slope.
There are k+1 points, with indices 0,...,k. -/
theorem packing (leib : ∀ a b, D (a*b) = a * D b + b * D a)
    {A R : ℝ} {b M k : ℕ} (hb : M.Coprime b) (a : ℕ → ℕ)
    (hpos : ∀ i ≤ k, 0 < a i) (hA : ∀ i ≤ k, (a i : ℝ) ≤ 2*A)
    (hd : ∀ i ≤ k, M ∣ D (a i*b))
    (hinc : ∀ i < k, slope D (a i) < slope D (a (i+1)))
    (hR : slope D (a k) ≤ R) :
    (k : ℝ) * M ≤ 4*A^2*R := by
  have step : ∀ j ≤ k, (j : ℝ)*M ≤ 4*A^2 * slope D (a j) := by
    intro j
    induction j with
    | zero =>
      intro _
      simp only [Nat.cast_zero, zero_mul]
      unfold slope
      positivity
    | succ i ih =>
      intro hi
      have hle : i ≤ k := Nat.le_of_succ_le hi
      have hh := spacing leib hb (hd i hle) (hd _ hi) (hpos i hle) (hpos _ hi)
        (hA i hle) (hA _ hi) (hinc i hi)
      rw [Nat.cast_succ, add_mul, one_mul]
      rw [mul_sub] at hh
      linarith only [ih hle, hh]
  exact (step k le_rfl).trans (mul_le_mul_of_nonneg_left hR (by positivity))


/-- First hitting a threshold strictly above a previous value. -/
theorem hit {U : ℕ → ℝ} {s r : ℕ} {x : ℝ}
    (hs : s ≤ r) (h₀ : U s < x) (h₁ : x ≤ U r) :
    ∃ i, s ≤ i ∧ i < r ∧ U i < x ∧ x ≤ U (i+1) := by
  induction r with
  | zero =>
    have he : s = 0 := Nat.eq_zero_of_le_zero hs
    subst s
    exact (not_lt_of_ge h₁ h₀).elim
  | succ r ih =>
    have hs' : s ≤ r := by
      have hn : s ≠ r+1 := by
        intro he
        rw [he] at h₀
        exact not_lt_of_ge h₁ h₀
      exact Nat.le_of_lt_succ (lt_of_le_of_ne hs hn)
    rcases lt_or_ge (U r) x with h | h
    · exact ⟨r, hs', Nat.lt_succ_self _, h, h₁⟩
    · obtain ⟨i, hi, hir, hu, hv⟩ := ih hs' h
      exact ⟨i, hi, Nat.lt_succ_of_lt hir, hu, hv⟩

/-- If neither the original list nor the list omitting its first
hitting factor crosses the entire interval, there is a consecutive
block comparable to that factor. Indices of q start at 1.
Use x=p/W, y=p*W. The last inequalities bound U(j)/U(i+1)
between q(i+1)*x/y and q(i+1)*y/x. -/
theorem omission {U q : ℕ → ℝ} {r : ℕ} {x y : ℝ}
    (hx : 0 < x) (hxy : x ≤ y) (h₀ : U 0 < x) (hr : y < U r)
    (hq : ∀ i < r, 0 < q (i+1))
    (hrec : ∀ i < r, U (i+1) = U i * q (i+1))
    (miss : ∀ i < r, U i < x → U (i+1) < y)
    (room : ∀ i < r, U i < x → x ≤ U (i+1) → y * q (i+1) < U r)
    (miss' : ∀ i < r, ∀ j < r, i < j →
      U j < x * q (i+1) → U (j+1) < y * q (i+1)) :
    ∃ i j, i+1 < j ∧ j < r ∧
      x * q (i+1) * U (i+1) ≤ y * U j ∧
      x * U j ≤ y * q (i+1) * U (i+1) := by
  obtain ⟨i, _, hir, hi, hi'⟩ := hit (Nat.zero_le r) h₀ (hxy.trans hr.le)
  have hp := hq i hir
  have hv : U (i+1) < x * q (i+1) := by
    rw [hrec i hir]
    exact mul_lt_mul_of_pos_right hi hp
  have hy := hx.trans_le hxy
  have hh := room i hir hi hi'
  obtain ⟨j, hij, hjr, hj, hj'⟩ := hit (Nat.succ_le_of_lt hir) hv
    ((mul_le_mul_of_nonneg_right hxy hp.le).trans hh.le)
  have hu := miss' i hir j hjr hij hj
  have hlt : j+1 < r := by
    refine lt_of_le_of_ne (Nat.succ_le_of_lt hjr) ?_
    intro he
    rw [he] at hu
    exact lt_asymm hu hh
  refine ⟨i, j+1, Nat.succ_lt_succ hij, hlt, ?_, ?_⟩
  · calc
      _ ≤ x * q (i+1) * y :=
        mul_le_mul_of_nonneg_left (miss i hir hi).le (by positivity)
      _ = y * (x * q (i+1)) := mul_comm _ _
      _ ≤ _ := mul_le_mul_of_nonneg_left hj' hy.le
  · calc
      _ ≤ x * (y * q (i+1)) := mul_le_mul_of_nonneg_left hu.le hx.le
      _ = y * q (i+1) * x := mul_comm _ _
      _ ≤ _ := mul_le_mul_of_nonneg_left hi' (by positivity)

end SquarefreeDerivative

#print axioms SquarefreeDerivative.primitive
#print axioms SquarefreeDerivative.same_input
#print axioms SquarefreeDerivative.packing

#print axioms SquarefreeDerivative.omission
