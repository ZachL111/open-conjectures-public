import IntegerBound
/-!
Exact supporting lines for arbitrary cardinalities.
An integer weight from 0 to b is the number of selected sets in a fiber.
We use b = 1 and 2. The quantity pairs4 counts four times the number of
unordered pairs with odd intersection, because we sum over ordered pairs
and the matrix entries differ from one by either zero or two.
-/
namespace Eventown

variable {n : ℕ} (A : Model n)
def mass {ι : Type} [Fintype ι] (p : ι → ℤ) := ∑ i, p i

namespace Model

def pairs4 (p : Vec n) := mass p ^ 2 - ip p (A.H p)
def line (q b l m : ℤ) := l * (b*q) * (2*(m-b) - (l+1)*b*(q-1))

lemma mass_step (f : Vec n) (v : Cube n) (d : ℤ) :
    mass (step f v d) = mass f + d := by
  simp [mass,step,axis,Finset.sum_add_distrib]

lemma pairs_step (f : Vec n) (v : Cube n) (d : ℤ) :
    A.pairs4 (step f v d) = A.pairs4 f + 2*d*(mass f - A.H f v) := by
  unfold pairs4
  rw [mass_step,ip_step]
  ring

lemma H_at_zero (hz : A.perm 0 = 0) (f : Vec n) : A.H f 0 = mass f := by
  simp [H,hz,W,entry,dot,mass]

variable {q l : ℤ}

lemma indicator_bound (hz : A.perm 0 = 0) (hp : 0 < q) (hq : q*q = 2^n)
    (hl : 0 ≤ l) (p : Vec n) (hb : ∀ x, p x = 0 ∨ p x = 1) :
    line q 1 l (mass p) ≤ A.pairs4 p := by
  have hen : en p = mass p := by
    unfold en mass
    apply Finset.sum_congr rfl
    intro x _
    rcases hb x with h|h <;> simp [h]
  let f := step p 0 (l-p 0)
  have hf : A.pairs4 f = A.pairs4 p := by
    rw [pairs_step,H_at_zero A hz]
    ring
  have he : en f = mass p - p 0 + l^2 := by
    unfold f step
    rw [en_lin,hen,axis_en,axis_ip]
    rcases hb 0 with h|h <;> rw [h] <;> ring
  have hm : mass f = mass p + (l-p 0) := mass_step ..
  have hx : f 0 = l := by simp [f,step,axis]
  have hg := A.integer_bound hp hq f 0 0
  have hr : A.Q q f = q*en f + A.pairs4 p - mass f ^ 2 := by
    rw [← hf]
    unfold Q pairs4
    ring
  rw [gap, H_at_zero A hz, hx, hr, he, hm] at hg
  have hpos : 0 ≤ 2*l*q*(1-p 0) := by
    have : 0 ≤ 1-p 0 := by rcases hb 0 with h|h <;> omega
    positivity
  unfold line
  linarith

lemma pairs_scale (d : ℤ) (p : Vec n) :
    A.pairs4 (fun x => d * p x) = d^2 * A.pairs4 p := by
  have h : ip (fun x => d * p x) (A.H (fun x => d * p x)) = d^2 * ip p (A.H p) := by
    unfold ip H
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [W_scale]
    ring
  unfold pairs4
  rw [h]
  unfold mass
  rw [← Finset.mul_sum]
  ring

lemma scaled_indicator_bound (hz : A.perm 0 = 0) (hp : 0 < q) (hq : q*q = 2^n)
    (hl : 0 ≤ l) (b : ℤ) (p : Vec n) (hb : ∀ x, p x = 0 ∨ p x = b) :
    line q b l (mass p) ≤ A.pairs4 p := by
  let t : Vec n := fun x => if p x = 0 then 0 else 1
  have ht : ∀ x, t x = 0 ∨ t x = 1 := by intro x; unfold t; split <;> simp
  have he : p = fun x => b * t x := by
    ext x
    by_cases hx : p x = 0
    · simp [t,hx]
    · simp only [t,if_neg hx,mul_one]
      exact (hb x).resolve_left hx
  have hm : mass (fun x => b * t x) = b * mass t := by simp [mass,Finset.mul_sum]
  rw [he,A.pairs_scale,hm]
  have h := mul_le_mul_of_nonneg_left (A.indicator_bound hz hp hq hl t ht) (sq_nonneg b)
  unfold line at *
  linarith

lemma step_other (p : Vec n) (v x : Cube n) (hx : x ≠ v) (d : ℤ) :
    step p v d x = p x := by simp [step,axis,hx]

lemma step_same (p : Vec n) (v : Cube n) (d : ℤ) :
    step p v d v = p v + d := by simp [step,axis]

def interior (p : Vec n) := Finset.univ.filter (fun x => p x = 1)

lemma interior_drop (p : Vec n) (v : Cube n) (hv : p v = 1) {d : ℤ} (hd : d ≠ 0) :
    (interior (step p v d)).card < (interior p).card := by
  apply Finset.card_lt_card
  constructor
  · intro x hx
    simp only [interior,Finset.mem_filter,Finset.mem_univ,true_and] at hx ⊢
    by_cases he : x = v
    · rwa [he]
    · rwa [step_other _ _ _ he] at hx
  · intro h
    have hh : v ∈ interior p := by simp [interior,hv]
    have hh' := h hh
    simp [interior,step_same,hv,hd] at hh'

theorem weight_bound (hz : A.perm 0 = 0) (hp : 0 < q) (hq : q*q = 2^n)
    (hl : 0 ≤ l) {b : ℤ} (hb : b = 1 ∨ b = 2)
    (p : Vec n) (hw : ∀ x, 0 ≤ p x ∧ p x ≤ b) :
    line q b l (mass p) ≤ A.pairs4 p := by
  rcases hb with rfl|rfl
  · apply A.indicator_bound hz hp hq hl p
    intro x
    have := hw x
    omega
  generalize he : (interior p).card = D
  induction D using Nat.strong_induction_on generalizing p with
  | h D smaller =>
    by_cases hc : ∀ x, p x = 0 ∨ p x = 2
    · exact A.scaled_indicator_bound hz hp hq hl 2 p hc
    obtain ⟨v,hv⟩ := not_forall.mp hc
    have hpv : p v = 1 := by have := hw v; omega
    have hs : ∀ d : ℤ, (d = 1 ∨ d = -1) →
        line q 2 l (mass (step p v d)) ≤ A.pairs4 (step p v d) := by
      intro d hd
      apply smaller _ ((interior_drop p v hpv (show d ≠ 0 by omega)).trans_eq he) _ _ rfl
      intro x
      by_cases hh : x = v
      · rw [hh,step_same,hpv]
        omega
      · rw [step_other _ _ _ hh]
        exact hw x
    have hu := hs 1 (Or.inl rfl)
    have hd := hs (-1) (Or.inr rfl)
    rw [mass_step,pairs_step] at hu hd
    unfold line at *
    linarith

#print axioms weight_bound
end Model
end Eventown
