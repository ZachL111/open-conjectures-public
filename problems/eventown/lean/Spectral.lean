import Lift

/-!
The quadratic form of a symmetric Walsh matrix with diagonal one.
We prove an inequality simultaneously for every coordinate of its residual.
-/

namespace Eventown

variable {n : ℕ}

structure Model (n : ℕ) where
  perm : Cube n ≃ Cube n
  symm : ∀ x y, entry (perm x) y = entry (perm y) x
  diag : ∀ x, entry (perm x) x = 1

namespace Model
variable (A : Model n)

def H (f : Vec n) (x : Cube n) : ℤ := W f (A.perm x)
def gap (q : ℤ) (f : Vec n) (x : Cube n) : ℤ := A.H f x - q * f x
def Q (q : ℤ) (f : Vec n) : ℤ := q * en f - ip f (A.H f)

lemma H_alt (f : Vec n) : A.H f = W (f ∘ A.perm.symm) := by
  ext x
  unfold H W
  rw [← A.perm.sum_comp (fun y => entry x y * (f ∘ A.perm.symm) y)]
  apply Finset.sum_congr rfl
  intro y _
  rw [Function.comp_apply, Equiv.symm_apply_apply,A.symm x y,entry_comm x]

lemma H_inv (f : Vec n) (x : Cube n) : A.H (A.H f) x = 2^n * f x := by
  rw [A.H_alt (A.H f)]
  have he : A.H f ∘ A.perm.symm = W f := by ext; simp [H]
  rw [he,W_inv]

lemma H_en (f : Vec n) : en (A.H f) = 2^n * en f :=
  (A.perm.sum_comp (fun y => W f y ^ 2)).trans (en_W f)

variable {q : ℤ}
lemma gap_en (hq : q*q = 2^n) (f : Vec n) :
    en (A.gap q f) = 2*q*A.Q q f := by
  have hg : A.gap q f = fun x => A.H f x + (-q) * f x := by
    ext x
    unfold gap
    ring
  rw [hg,en_lin,H_en,← hq]
  unfold Q
  ring

lemma Q_nn (hp : 0 < q) (hq : q*q = 2^n) (f : Vec n) : 0 ≤ A.Q q f := by
  have he := en_nn (A.gap q f)
  rw [A.gap_en hq] at he
  exact nonneg_of_mul_nonneg_right he (by positivity)

lemma gap_eigen (hq : q*q = 2^n) (f : Vec n) (x : Cube n) :
    A.H (A.gap q f) x = -q * A.gap q f x := by
  have hg : A.gap q f = fun x => A.H f x + (-q) * f x := by
    ext x
    unfold gap
    ring
  rw [hg]
  change W _ (A.perm x) = _
  rw [W_lin]
  change A.H (A.H f) x + -q * A.H f x = _
  rw [H_inv,← hq]
  ring

lemma gap_residue (q : ℤ) (f : Vec n) : Residue q (A.gap q f) := by
  refine ⟨f ∘ A.perm.symm,fun x => -f x,?_⟩
  ext x
  rw [← H_alt]
  unfold gap
  ring

lemma gap_zero (hp : 0 < q) (hq : q*q = 2^n) (f : Vec n)
    (hs : 4 * A.Q q f < q*q) (hb : Bounded q (A.gap q f)) :
    ∀ x, A.gap q f x = 0 := by
  have hsm : Small q (A.gap q f) := by
    unfold Small
    rw [A.gap_en hq,← hq]
    linarith [mul_lt_mul_of_pos_left hs hp]
  obtain ⟨u,hu⟩ := walsh_lifting n hp hp hq _ (A.gap_residue q f) hb hsm
  let z := u ∘ A.perm
  have hz : A.gap q f = A.H z := by
    rw [A.H_alt]
    have hu' : z ∘ A.perm.symm = u := by ext; simp [z]
    rwa [hu']
  intro x
  have he := A.gap_eigen hq f x
  rw [hz,A.H_inv,← hq] at he
  have he' : q * z x = -A.gap q f x := by
    apply mul_left_cancel₀ hp.ne'
    rw [hz]
    linarith
  have hx : z x = 0 := zero_short_multiple hp (by
    rw [he',abs_neg]
    have := hb x
    omega)
  rw [hx,mul_zero] at he'
  exact neg_eq_zero.mp he'.symm

def axis (v : Cube n) : Vec n := fun x => if x = v then 1 else 0
def step (f : Vec n) (v : Cube n) (d : ℤ) : Vec n := fun x => f x + d * axis v x

lemma axis_en (v : Cube n) : en (axis v) = 1 := by simp [en,axis]
lemma axis_ip (v : Cube n) (f : Vec n) : ip (axis v) f = f v := by simp [ip,axis]
lemma H_axis (v x : Cube n) : A.H (axis v) x = entry (A.perm x) v := by
  simp [H,W,axis]
lemma H_step (f : Vec n) (v x : Cube n) (d : ℤ) :
    A.H (step f v d) x = A.H f x + d * entry (A.perm x) v := by
  rw [← A.H_axis]
  exact W_lin _ _ _ _

lemma ip_step (f : Vec n) (v : Cube n) (d : ℤ) :
    ip (step f v d) (A.H (step f v d)) =
      ip f (A.H f) + 2*d*A.H f v + d^2 := by
  have h : ∀ x, step f v d x * A.H (step f v d) x =
      f x * A.H f x + d * (entry (A.perm v) x * f x) +
      (d * (axis v x * A.H f x) + d^2 * (axis v x * A.H (axis v) x)) := by
    intro x
    rw [H_step,H_axis,A.symm x v]
    unfold step
    ring
  unfold ip
  simp only [h,Finset.sum_add_distrib,← Finset.mul_sum]
  change ip f (A.H f) + d * A.H f v +
    (d * ip (axis v) (A.H f) + d^2 * ip (axis v) (A.H (axis v))) = _
  rw [axis_ip,axis_ip,H_axis,A.diag]
  unfold ip
  ring

lemma Q_step (q : ℤ) (f : Vec n) (v : Cube n) (d : ℤ) :
    A.Q q (step f v d) = A.Q q f - 2*d*A.gap q f v + (q-1)*d^2 := by
  unfold Q
  rw [ip_step]
  unfold step gap
  rw [en_lin,axis_en,axis_ip]
  ring

lemma gap_step (q : ℤ) (f : Vec n) (v x : Cube n) (d : ℤ) :
    A.gap q (step f v d) x =
      A.gap q f x + d * entry (A.perm x) v - q*d*axis v x := by
  unfold gap
  rw [H_step]
  unfold step
  ring

end Model
end Eventown
