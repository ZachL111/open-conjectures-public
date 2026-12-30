import Spectral

/-! An integral correction to the spectral bound.
The variable t may be any representative of the indicated residue class.
-/
namespace Eventown.Model

private lemma scalar_descent (q w u s a : ℤ) (h : q < 2*w) (hs : |s| = 1)
    (hw : (w+1)*(q-(w+1)) ≤ a - 2*w + q - 1)
    (hu : (u+s)*(q-(u+s)) ≤ a - 2*w + q - 1) :
    u*(q-u) ≤ a := by
  have hv : w * (q-w) ≤ a := by linarith
  by_cases h₁ : w ≤ u
  · nlinarith [mul_nonneg (sub_nonneg.mpr h₁) (show 0 ≤ u+w-q by omega)]
  by_cases h₂ : u ≤ q-w
  · nlinarith [mul_nonneg (show 0 ≤ w-u by omega) (show 0 ≤ q-w-u by omega)]
  have h₃ : s = 1 ∨ s = -1 := by
    rcases le_total 0 s with hs'|hs'
    · left; rwa [abs_of_nonneg hs'] at hs
    · right; rw [abs_of_nonpos hs'] at hs; omega
  rcases h₃ with rfl|rfl <;> linarith

variable {n : ℕ} (A : Model n) {q : ℤ}

def Corrected (q : ℤ) (f : Vec n) : Prop :=
  ∀ (x : Cube n) (a : ℤ), (A.gap q f x + q * a) * (q - (A.gap q f x + q * a)) ≤ A.Q q f

lemma small_gap_case (hp : 0 < q) (hq : q*q = 2^n) (f : Vec n)
    (hb : Bounded q (A.gap q f)) : A.Corrected q f := by
  intro x a
  by_cases hm : 4 * A.Q q f < q*q
  · rw [A.gap_zero hp hq f hm hb x,zero_add]
    have h1 := Int.le_self_sq a
    nlinarith [A.Q_nn hp hq f,mul_nonneg (sq_nonneg q) (sub_nonneg.mpr h1)]
  · linarith [sq_nonneg (q - 2*(A.gap q f x + q*a))]

lemma large_gap_case (f : Vec n) (v : Cube n) (h : q < 2*|A.gap q f v|)
    (ih : ∀ f', A.Q q f' < A.Q q f → A.Corrected q f') : A.Corrected q f := by
  let w := |A.gap q f v|
  obtain ⟨d,hd,hdv⟩ : ∃ d : ℤ, (d = 1 ∨ d = -1) ∧ d * A.gap q f v = w := by
    unfold w
    rcases le_total 0 (A.gap q f v) with hx|hx
    · exact ⟨1,Or.inl rfl,by rw [one_mul,abs_of_nonneg hx]⟩
    · exact ⟨-1,Or.inr rfl,by rw [neg_one_mul,abs_of_nonpos hx]⟩
  have hd2 : d ^ 2 = 1 := by rcases hd with rfl|rfl <;> norm_num
  have hq' : A.Q q (step f v d) = A.Q q f - 2*w + q - 1 := by
    rw [Q_step,hd2]
    linarith
  have ih' := ih (step f v d) (by rw [hq']; change q < 2*w at h; omega)
  have hw : (w+1)*(q-(w+1)) ≤ A.Q q f - 2*w + q - 1 := by
    rw [← hq']
    rcases hd with rfl|rfl
    · have he : w+1 = A.gap q (step f v 1) v + q * 1 := by
        rw [gap_step,A.diag,show axis v v = 1 by simp [axis]]
        linarith
      rw [he]
      exact ih' v 1
    · have he : w+1 = q - (A.gap q (step f v (-1)) v + q * 0) := by
        rw [gap_step,A.diag,show axis v v = 1 by simp [axis]]
        linarith
      rw [he,sub_sub_cancel,mul_comm]
      exact ih' v 0
  intro x a
  apply scalar_descent q w _ (d * entry (A.perm x) v) _ h _ hw
  · rw [← hq']
    have ht : A.gap q f x + q * a + d * entry (A.perm x) v =
        A.gap q (step f v d) x + q * (a + d * axis v x) := by
      rw [gap_step]
      ring
    rw [ht]
    exact ih' x _
  · rw [abs_mul,abs_entry]
    rcases hd with rfl|rfl <;> norm_num

theorem integer_bound (hp : 0 < q) (hq : q*q = 2^n) (f : Vec n) : A.Corrected q f := by
  generalize hw : (A.Q q f).toNat = D
  induction D using Nat.strong_induction_on generalizing f with
  | h D smaller =>
    by_cases hb : Bounded q (A.gap q f)
    · exact A.small_gap_case hp hq f hb
    unfold Bounded at hb
    obtain ⟨v,hv⟩ := not_forall.mp hb
    apply A.large_gap_case f v (lt_of_not_ge hv)
    intro f' hlt
    have hn := A.Q_nn hp hq f'
    exact smaller _ (by omega) f' rfl

#print axioms integer_bound
end Eventown.Model
