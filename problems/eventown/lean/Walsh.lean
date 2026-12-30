import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Integral Walsh transforms and coordinate cuts for Eventown.
All energies in the formalization are unnormalized.
-/
namespace Eventown

abbrev Bit := ZMod 2
abbrev Cube (n : ℕ) := Fin n → Bit
abbrev Vec (n : ℕ) := Cube n → ℤ

def eps (a : Bit) : ℤ := if a = 0 then 1 else -1

@[simp] lemma eps_zero : eps 0 = 1 := by decide
@[simp] lemma eps_one : eps 1 = -1 := by decide
lemma bit_cases (a : Bit) : a = 0 ∨ a = 1 := by revert a; decide
lemma bit_add_self (a : Bit) : a + a = 0 := by revert a; decide
lemma bit_mul_self (a : Bit) : a * a = a := by revert a; decide
lemma eps_add (a b : Bit) : eps (a + b) = eps a * eps b := by revert a b; decide
@[simp] lemma abs_eps (a : Bit) : |eps a| = 1 := by
  rcases bit_cases a with rfl|rfl <;> norm_num

variable {n : ℕ}

def dot (x y : Cube n) : Bit := ∑ i, x i * y i
def entry (x y : Cube n) : ℤ := eps (dot x y)
def W (f : Vec n) (x : Cube n) : ℤ := ∑ y, entry x y * f y
def en {ι : Type} [Fintype ι] (f : ι → ℤ) : ℤ := ∑ x, f x ^ 2
def ip {ι : Type} [Fintype ι] (f g : ι → ℤ) : ℤ := ∑ x, f x * g x

lemma dot_comm (x y : Cube n) : dot x y = dot y x := by
  unfold dot
  simp_rw [mul_comm (x _) (y _)]
lemma entry_comm (x y : Cube n) : entry x y = entry y x :=
  congrArg eps (dot_comm x y)
@[simp] lemma abs_entry (x y : Cube n) : |entry x y| = 1 := abs_eps _
lemma en_nn {ι : Type} [Fintype ι] (f : ι → ℤ) : 0 ≤ en f :=
  Finset.sum_nonneg (fun _ _ => sq_nonneg _)
lemma abs_le_sq (t : ℤ) : |t| ≤ t ^ 2 := by
  simpa only [sq_abs] using Int.le_self_sq |t|
lemma abs_W (f : Vec n) (x : Cube n) : |W f x| ≤ en f := by
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum ?_)
  intro i _
  rw [abs_mul, abs_entry, one_mul]
  exact abs_le_sq _

def ins (i : Fin (n+1)) (a : Bit) (x : Cube n) : Cube (n+1) :=
  i.insertNth (α := fun _ => Bit) a x
def cut (i : Fin (n+1)) (a : Bit) (f : Vec (n+1)) : Vec n :=
  fun x => f (ins i a x)
def mix (i : Fin (n+1)) (a : Bit) (f : Vec (n+1)) : Vec n :=
  fun x => cut i 0 f x + eps a * cut i 1 f x

@[simp] lemma ins_at (i : Fin (n+1)) (a : Bit) (x : Cube n) :
    ins i a x i = a := i.insertNth_apply_same (α := fun _ => Bit) a x
lemma ins_drop (i : Fin (n+1)) (y : Cube (n+1)) :
    ins i (y i) (i.removeNth y) = y := by simp [ins]
lemma dot_ins (i : Fin (n+1)) (a b : Bit) (x y : Cube n) :
    dot (ins i a x) (ins i b y) = a*b + dot x y := by
  unfold dot
  rw [Fin.sum_univ_succAbove _ i]
  simp [ins]
lemma sum_bit {M : Type} [AddCommMonoid M] (f : Bit → M) :
    ∑ a, f a = f 0 + f 1 := Fin.sum_univ_two f
lemma sum_cut {M : Type} [AddCommMonoid M] (i : Fin (n+1)) (f : Cube (n+1) → M) :
    ∑ x, f x = (∑ x, f (ins i 0 x)) + ∑ x, f (ins i 1 x) := by
  rw [← (Fin.insertNthEquiv (fun _ => Bit) i).sum_comp f, Fintype.sum_prod_type, sum_bit]
  rfl
lemma en_cut (i : Fin (n+1)) (f : Vec (n+1)) :
    en f = en (cut i 0 f) + en (cut i 1 f) := sum_cut i _
lemma cut_W (i : Fin (n+1)) (a : Bit) (f : Vec (n+1)) :
    cut i a (W f) = W (mix i a f) := by
  ext x
  unfold cut W
  rw [sum_cut i]
  simp only [mix, cut, entry, dot_ins, mul_zero, mul_one, zero_add, eps_add,
    mul_add, Finset.sum_add_distrib]
  congr 1
  apply Finset.sum_congr rfl
  intro y _
  ring

lemma W_lin (f g : Vec n) (a : ℤ) (x : Cube n) :
    W (fun y => f y + a * g y) x = W f x + a * W g x := by
  simp only [W, mul_add, Finset.sum_add_distrib, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  ring

lemma W_scale (a : ℤ) (g : Vec n) (x : Cube n) :
    W (fun y => a * g y) x = a * W g x := by
  simp only [W, Finset.mul_sum, mul_left_comm a]

lemma W_mix (i : Fin (n+1)) (a : Bit) (f : Vec (n+1)) (x : Cube n) :
    W (mix i a f) x = W (cut i 0 f) x + eps a * W (cut i 1 f) x :=
  W_lin _ _ _ _

lemma W_inv (f : Vec n) (x : Cube n) : W (W f) x = 2^n * f x := by
  induction n with
  | zero =>
    have hu : ∀ y : Cube 0, y = x := fun _ => Subsingleton.elim ..
    unfold W
    rw [Fintype.sum_eq_single x (by intro y hy; exact (hy (hu y)).elim),
        Fintype.sum_eq_single x (by intro y hy; exact (hy (hu y)).elim)]
    simp [entry, dot]
  | succ n ih =>
    let i : Fin (n+1) := 0
    obtain ⟨a,y,rfl⟩ : ∃ (a : Bit) (y : Cube n), x = ins i a y :=
      ⟨x i, i.removeNth x, (ins_drop i x).symm⟩
    change cut i a (W (W f)) y = 2^(n+1) * cut i a f y
    rw [cut_W, W_mix, cut_W, cut_W, ih, ih]
    rcases bit_cases a with rfl|rfl <;> simp only [mix,eps_zero,eps_one] <;> ring

lemma ip_W (f g : Vec n) : ip (W f) g = ip f (W g) := by
  unfold ip W
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rw [entry_comm j i]
  ring

lemma en_W (f : Vec n) : en (W f) = (2:ℤ)^n * en f := by
  calc
    _ = ip (W f) (W f) := by simp [ip, en, pow_two]
    _ = ip f (W (W f)) := ip_W _ _
    _ = _ := by
      simp only [ip, en, W_inv, Finset.mul_sum]
      exact Finset.sum_congr rfl (by intros; ring)

lemma en_scale {ι : Type} [Fintype ι] (a : ℤ) (f : ι → ℤ) :
    en (fun y => a * f y) = a^2 * en f := by
  simp [en, mul_pow, Finset.mul_sum]

lemma en_lin {ι : Type} [Fintype ι] (f g : ι → ℤ) (a : ℤ) :
    en (fun i => f i + a * g i) = en f + a^2 * en g + 2*a * ip g f := by
  simp only [ip, en, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (by intros; ring)

lemma ip_bound (u v : Vec n) : |ip u (W v)| ≤ en u * en v := by
  unfold ip
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  unfold en
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i _
  rw [abs_mul]
  exact mul_le_mul (abs_le_sq _) (abs_W v i) (abs_nonneg _) (sq_nonneg _)

end Eventown
