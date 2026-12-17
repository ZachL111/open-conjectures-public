import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
A finite Bellman proof of the cover comparison. We derive the weight
inequalities directly from the visit recursion, with no limit arguments.
The input is deterministic data for finite chains (see Reference and Policy).
-/

open Finset
namespace CoverTransfer
noncomputable section

variable {V : Type} [Fintype V]

structure Kernel (V : Type) [Fintype V] where
  p : V → V → ℝ
  pos : ∀ x y, 0 ≤ p x y
  prob : ∀ x, ∑ y, p x y = 1

namespace Kernel
variable (P : Kernel V)
def avg (f : V → ℝ) (x : V) : ℝ := ∑ y, P.p x y * f y

lemma lin (f g : V → ℝ) (a b : ℝ) (x : V) :
    P.avg (fun y => f y - a*g y + b) x = P.avg f x - a*P.avg g x + b := by
  unfold avg
  simp only [mul_add, mul_sub, sum_add_distrib, sum_sub_distrib, ← sum_mul, P.prob, one_mul]
  rw [mul_sum]
  congr 2
  exact sum_congr rfl fun i _ => by ring

lemma sub (f g : V → ℝ) (x : V) :
    P.avg (fun y => f y - g y) x = P.avg f x - P.avg g x := by
  simp [avg, mul_sub, sum_sub_distrib]

lemma mono (f g : V → ℝ) (h : ∀ y, f y ≤ g y) (x : V) : P.avg f x ≤ P.avg g x :=
  sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (P.pos x i)

lemma const (a : ℝ) (x : V) : P.avg (fun _ => a) x = a := by
  simp [avg, ← sum_mul, P.prob]

lemma combine (a : V → ℝ) (f : V → V → ℝ) (x : V) :
    P.avg (fun z => ∑ y, a y * f y z) x = ∑ y, a y * P.avg (f y) x := by
  unfold avg
  simp only [mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

/-- A finite hitting supersolution supplies a strict barrier. -/
theorem compare (S : Finset V) (f g h : V → ℝ)
    (boundary : ∀ x ∈ S, f x ≤ g x)
    (inside : ∀ x ∉ S, f x - g x ≤ P.avg f x - P.avg g x)
    (barrier : ∀ x ∉ S, 1 + P.avg h x ≤ h x) (z : V) : f z ≤ g z := by
  by_contra! bad
  obtain ⟨y,_,hy⟩ := exists_min_image univ h ⟨z,mem_univ _⟩
  let ε := (f z - g z) / (h z - h y + 1)
  have hp : 0 < h z - h y + 1 := by linarith [hy z (mem_univ z)]
  have he : 0 < ε := div_pos (sub_pos.mpr bad) hp
  have heq : ε * (h z - h y + 1) = f z - g z := div_mul_cancel₀ _ hp.ne'
  let d := fun i => f i - g i - ε * h i + 0
  obtain ⟨x,_,hx⟩ := exists_max_image univ d ⟨z,mem_univ _⟩
  have hxz := hx z (mem_univ z)
  have hxd : P.avg d x ≤ d x := (P.mono d (fun _ => d x)
    (fun i => hx i (mem_univ i)) x).trans_eq (P.const (d x) x)
  unfold d at hxz hxd
  by_cases k : x ∈ S
  · linarith [boundary x k, mul_le_mul_of_nonneg_left (hy x (mem_univ x)) he.le]
  · rw [P.lin (fun i => f i - g i) h ε 0, P.sub] at hxd
    linarith [inside x k, mul_le_mul_of_nonneg_left (barrier x k) he.le]
end Kernel
variable [DecidableEq V]

/-- H S x counts the time to visit all of S, including visits at time zero. -/
structure Reference (V : Type) [Fintype V] [DecidableEq V] where
  P : Kernel V
  π : V → ℝ
  pos : ∀ x, 0 < π x
  prob : ∑ x, π x = 1
  stat : ∀ f, ∑ x, π x * P.avg f x = ∑ x, π x * f x
  H : Finset V → V → ℝ
  empty : ∀ x, H ∅ x = 0
  visit : ∀ S, ∀ x ∈ S, H S x = H (S.erase x) x
  wait : ∀ S : Finset V, S.Nonempty → ∀ x ∉ S, H S x = 1 + P.avg (H S) x

namespace Reference
variable (R : Reference V)

def h (y : V) := R.H {y}
def diff (S : Finset V) (x : V) := fun z => R.H S z - R.H (S.erase x) z

lemma off (S : Finset V) (z : V) (hz : z ∉ S) :
    R.H S z - R.P.avg (R.H S) z = if S.Nonempty then 1 else 0 := by
  split
  · rename_i hn; linarith [R.wait S hn z hz]
  · rename_i h; rw [not_nonempty_iff_eq_empty.mp h]
    have hh : R.H ∅ = fun _ => 0 := funext R.empty
    rw [hh, R.P.const, sub_zero]

lemma drift (S : Finset V) (x z : V) (hz : z ∉ S) :
    0 ≤ R.diff S x z - R.P.avg (R.diff S x) z ∧
    ((S.erase x).Nonempty → R.diff S x z = R.P.avg (R.diff S x) z) := by
  unfold diff
  rw [R.P.sub]
  have h₁ := R.off S z hz
  have h₂ := R.off (S.erase x) z (fun a => hz (mem_of_mem_erase a))
  by_cases h : (S.erase x).Nonempty
  · rw [if_pos (h.mono (erase_subset x S))] at h₁
    rw [if_pos h] at h₂
    constructor
    · linarith
    · intro; linarith
  · rw [if_neg h] at h₂
    refine ⟨?_, fun h' => (h h').elim⟩
    split at h₁ <;> linarith

lemma same (S : Finset V) (x : V) (hx : x ∈ S) : R.diff S x x = 0 := by
  exact sub_eq_zero.mpr (R.visit S x hx)

lemma other (S : Finset V) (x z : V) (hz : z ∈ S) (hne : z ≠ x) :
    R.diff S x z = R.diff (S.erase z) x z := by
  unfold diff
  rw [R.visit S z hz, R.visit (S.erase x) z (mem_erase.mpr ⟨hne,hz⟩), erase_right_comm]

lemma diff_nonneg (S : Finset V) : ∀ x ∈ S, ∀ z, 0 ≤ R.diff S x z := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    intro x hx
    have hn : S.Nonempty := ⟨x,hx⟩
    apply R.P.compare S (fun _ => 0) (R.diff S x) (R.H S)
    · intro y hy
      by_cases h : y = x
      · subst y; exact (R.same S x hx).ge
      rw [R.other S x y hy h]
      exact ih _ (erase_ssubset hy) x (mem_erase.mpr ⟨Ne.symm h,hx⟩) y
    · intro z hz; rw [R.P.const]; linarith [(R.drift S x z hz).1]
    · intro z hz; exact (R.wait S hn z hz).ge

/-- Diminishing returns for cover values, derived from the Bellman equations. -/
theorem diminishing (S : Finset V) :
    ∀ x ∈ S, ∀ y ∈ S, x ≠ y → ∀ z, R.diff S x z ≤ R.diff (S.erase y) x z := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    intro x hx y hy hxy
    have hn : S.Nonempty := ⟨x,hx⟩
    apply R.P.compare S (R.diff S x) (R.diff (S.erase y) x) (R.H S)
    · intro z hz
      by_cases h : z = x
      · subst z; rw [R.same S x hx, R.same _ x (mem_erase.mpr ⟨hxy,hx⟩)]
      by_cases k : z = y
      · subst z; exact (R.other S x y hy hxy.symm).le
      rw [R.other S x z hz h, R.other _ x z (mem_erase.mpr ⟨k,hz⟩) h, erase_right_comm]
      exact ih _ (erase_ssubset hz) x (mem_erase.mpr ⟨Ne.symm h,hx⟩) y
        (mem_erase.mpr ⟨Ne.symm k,hy⟩) hxy z
    · intro z hz
      have a := (R.drift S x z hz).2 ⟨y,mem_erase.mpr ⟨hxy.symm,hy⟩⟩
      have b := (R.drift (S.erase y) x z (fun p => hz (mem_of_mem_erase p))).1
      linarith
    · intro z hz; exact (R.wait S hn z hz).ge

def w (S : Finset V) (x : V) : ℝ :=
  R.π x * (1 - (R.H S x - R.P.avg (R.H S) x))

lemma total (S : Finset V) : ∑ y, R.w S y = 1 := by
  simp only [w, mul_sub, mul_one, sum_sub_distrib, R.stat, R.prob, sub_self, sub_zero]

lemma support {S : Finset V} (hs : S.Nonempty) {x : V} (h : x ∉ S) :
    R.w S x = 0 := by
  simp [w, R.off S x h, hs]

lemma weight_eq {S : Finset V} {x : V} (hx : x ∈ S) :
    R.w S x = R.π x * ((if (S.erase x).Nonempty then 0 else 1) +
      R.P.avg (R.diff S x) x) := by
  unfold w diff
  rw [R.P.sub, R.visit S x hx]
  have a := R.off (S.erase x) x (notMem_erase _ _)
  congr 1
  split <;> split at a <;> first | contradiction | linarith

lemma positive {S : Finset V} (hs : S.Nonempty) (x : V) : 0 ≤ R.w S x := by
  by_cases hx : x ∈ S
  · rw [R.weight_eq hx]
    refine mul_nonneg (R.pos x).le (add_nonneg (by split <;> norm_num) ?_)
    exact le_trans (R.P.const 0 x).ge (R.P.mono _ _ (R.diff_nonneg S x hx) x)
  · exact (R.support hs hx).ge

theorem decreasing {S : Finset V} {x y : V} (hx : x ∈ S) (hy : y ∈ S) (hne : x ≠ y) :
    R.w S x ≤ R.w (S.erase y) x := by
  rw [R.weight_eq hx, R.weight_eq (mem_erase.mpr ⟨hne,hx⟩)]
  apply mul_le_mul_of_nonneg_left _ (R.pos x).le
  apply add_le_add _ (R.P.mono _ _ (R.diminishing S x hx y hy hne) x)
  rw [if_pos (show (S.erase x).Nonempty from ⟨y,mem_erase.mpr ⟨hne.symm,hy⟩⟩)]
  split <;> norm_num

lemma singleton (x : V) : R.w {x} x = 1 := by
  have t := R.total {x}
  rw [sum_eq_single x] at t
  · exact t
  · intro y _ h; exact R.support (singleton_nonempty _) (by simpa using h)
  · simp

def mix (S : Finset V) (f : V → V → ℝ) (z : V) := ∑ y, R.w S y * f y z

lemma harmonic (S : Finset V) (z : V) :
    R.H S z - R.mix S R.h z =
    R.P.avg (fun x => R.H S x - R.mix S R.h x) z := by
  have hsum : ∑ y, R.w S y * R.w {y} z = R.w S z := by
    rw [sum_eq_single z]
    · rw [R.singleton, mul_one]
    · intro y _ h; rw [R.support (singleton_nonempty y) (by simpa using Ne.symm h), mul_zero]
    · simp
  have he : R.π z * (R.mix S R.h z - R.P.avg (R.mix S R.h) z) = R.π z - R.w S z := by
    unfold mix
    rw [R.P.combine, ← sum_sub_distrib, mul_sum]
    calc
      _ = ∑ y, (R.w S y * R.π z - R.w S y * R.w {y} z) := by
          apply sum_congr rfl
          intro y _
          unfold w h
          ring
      _ = _ := by rw [sum_sub_distrib, ← sum_mul, R.total, one_mul, hsum]
  rw [R.P.sub]
  apply mul_left_cancel₀ (R.pos z).ne'
  unfold w at he
  linarith

theorem shift (S : Finset V) (x y : V) :
    R.H S x - R.mix S R.h x = R.H S y - R.mix S R.h y := by
  let f := fun z => R.H S z - R.mix S R.h z
  have hf : ∀ u v, f u ≤ f v := by
    intro u v
    apply R.P.compare {v} f (fun _ => f v) (R.h v)
    · intro z hz; simp only [mem_singleton] at hz; exact (congrArg f hz).le
    · intro z _; rw [R.P.const, ← show f z = R.P.avg f z from R.harmonic S z]
    · intro z hz; exact (R.wait _ (singleton_nonempty v) z hz).ge
  exact le_antisymm (hf x y) (hf y x)

lemma hit_self (x : V) : R.h x x = 0 := by
  unfold h
  rw [R.visit _ _ (mem_singleton_self _), erase_singleton, R.empty]

end Reference

/-- The selected row can depend on both state and remaining set. The same
single-target supersolutions must be valid for every selected row. -/
structure Policy (V : Type) [Fintype V] [DecidableEq V] where
  Q : Finset V → Kernel V
  q : V → V → ℝ
  T : Finset V → V → ℝ
  hit : ∀ S y x, x ≠ y → 1 + (Q S).avg (q y) x ≤ q y x
  diag : ∀ x, q x x = 0
  visit : ∀ S, ∀ x ∈ S, T S x ≤ T (S.erase x) x
  wait : ∀ S : Finset V, S.Nonempty → ∀ x ∉ S, T S x ≤ 1 + (Q S).avg (T S) x

namespace Policy
variable (R : Reference V) (A : Policy V) (L B : ℝ) (G : V → ℝ)

def loss (y x : V) := A.q y x - L * R.h y x + G x - G y

def upper (S : Finset V) (x : V) :=
  L * R.H S x - G x + B + R.mix S (loss R A L G) x

lemma expand (S : Finset V) (z x : V) :
    upper R A L B G S x = R.mix S A.q x - 0 * R.H S x +
      (L * (R.H S z - R.mix S R.h z) + B - ∑ y, R.w S y * G y) := by
  rw [← R.shift S x z]
  unfold upper loss Reference.mix
  simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib]
  have eq : ∑ y, R.w S y * (L * R.h y x) = L * ∑ y, R.w S y * R.h y x := by
    rw [mul_sum]
    exact sum_congr rfl fun i _ => by ring
  rw [eq, ← sum_mul, R.total]
  ring

lemma advance {S : Finset V} (hs : S.Nonempty) {x : V} (hx : x ∉ S) :
    1 + (A.Q S).avg (upper R A L B G S) x ≤ upper R A L B G S x := by
  have h : 1 + (A.Q S).avg (R.mix S A.q) x ≤ R.mix S A.q x := by
    unfold Reference.mix
    rw [Kernel.combine, ← R.total S, ← sum_add_distrib]
    apply sum_le_sum
    intro y _
    by_cases he : x = y
    · subst y; simp [R.support hs hx]
    · have hh := mul_le_mul_of_nonneg_left (A.hit S y x he) (R.positive hs y)
      rwa [mul_add, mul_one] at hh
  rw [funext (expand R A L B G S x), Kernel.lin]
  linarith

theorem transfer
    (dom : ∀ y x, loss R A L G y x ≤ 0)
    (terminal : ∀ x, A.T ∅ x ≤ B - G x) (S : Finset V) (x : V) :
    A.T S x ≤ L * R.H S x - G x + B := by
  have aux : ∀ U : Finset V, U.Nonempty → ∀ z, A.T U z ≤ upper R A L B G U z := by
    intro U
    induction U using Finset.strongInductionOn with
    | _ U ih =>
      intro hu
      obtain ⟨target,ht⟩ := hu
      have hu : U.Nonempty := ⟨target,ht⟩
      apply (A.Q U).compare U (A.T U) (upper R A L B G U) (A.q target)
      · intro z hz
        apply (A.visit U z hz).trans
        by_cases hd : (U.erase z).Nonempty
        · apply (ih _ (erase_ssubset hz) hd z).trans
          unfold upper Reference.mix
          rw [R.visit _ z hz]
          apply add_le_add_right
          apply sum_le_sum
          intro y _
          by_cases h : y = z
          · subst y; simp [loss, A.diag, R.hit_self]
          by_cases hy : y ∈ U
          · exact mul_le_mul_of_nonpos_right (R.decreasing hy hz h) (dom y z)
          · simp [R.support hu hy, R.support hd (show y ∉ U.erase z from
              fun a => hy (mem_of_mem_erase a))]
        · have hu' := not_nonempty_iff_eq_empty.mp hd
          unfold upper Reference.mix
          rw [R.visit _ z hz, hu', R.empty]
          have hzero : ∑ y, R.w U y * loss R A L G y z = 0 := by
            apply sum_eq_zero
            intro y _
            by_cases h : y = z
            · subst y; simp [loss, A.diag, R.hit_self]
            · have hn : y ∉ U := fun a => hd ⟨y,mem_erase.mpr ⟨h,a⟩⟩
              rw [R.support hu hn, zero_mul]
          linarith [terminal z]
      · intro z hz; linarith [A.wait U hu z hz, advance R A L B G hu hz]
      · intro z hz
        exact A.hit U target z (fun e => hz (e.symm ▸ ht))
  by_cases hs : S.Nonempty
  · apply (aux S hs x).trans
    exact add_le_of_nonpos_right (sum_nonpos fun y _ =>
      mul_nonpos_of_nonneg_of_nonpos (R.positive hs y) (dom y x))
  · rw [not_nonempty_iff_eq_empty.mp hs, R.empty]
    linarith [terminal x]

/-- A comparison for every target set, with no loss in the constant. -/
theorem ordered_pairs (dom : ∀ y x, A.q y x ≤ L * R.h y x)
    (terminal : ∀ x, A.T ∅ x = 0) (S : Finset V) (x : V) :
    A.T S x ≤ L * R.H S x := by
  simpa using transfer R A L 0 (fun _ => 0)
    (fun y z => by simpa [loss] using sub_nonpos.mpr (dom y z))
    (fun z => by simp [terminal]) S x

end Policy
namespace Reference
variable (R : Reference V)

def mean (y : V) := ∑ x, R.π x * R.h y x
def rev := ∀ x y, R.π x * R.P.p x y = R.π y * R.P.p y x

lemma green (y x : V) :
    ∑ z, R.π z * R.h y z * R.P.avg (R.h x) z =
      (∑ z, R.π z * R.h y z * R.h x z) - R.mean y + R.h y x := by
  have e : ∑ z, R.h y z * R.w {x} z = R.h y x := by
    rw [sum_eq_single x]
    · rw [R.singleton, mul_one]
    · intro z _ h; simp [R.support (singleton_nonempty x) (show z ∉ ({x} : Finset V) by simpa using h)]
    · simp
  rw [← e]
  unfold mean w h
  rw [← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro z _
  ring

theorem skew (hr : R.rev) (x y : V) :
    R.h y x - R.h x y = R.mean y - R.mean x := by
  have symm : (∑ z, R.π z * R.h y z * R.P.avg (R.h x) z) =
      ∑ z, R.π z * R.h x z * R.P.avg (R.h y) z := by
    simp only [Kernel.avg, mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun z _ => sum_congr rfl fun t _ => ?_
    linarith only [congrArg (fun a => a * R.h x z * R.h y t) (hr t z)]
  have prod : (∑ z, R.π z * R.h y z * R.h x z) = ∑ z, R.π z * R.h x z * R.h y z :=
    sum_congr rfl fun _ _ => by ring
  rw [R.green, R.green, prod] at symm
  linarith

lemma hit_le (S : Finset V) : ∀ y ∈ S, ∀ z, R.h y z ≤ R.H S z := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    intro y hy z
    by_cases he : S = {y}
    · rw [he]; exact le_rfl
    obtain ⟨x,hx,hxy⟩ : ∃ x ∈ S, x ≠ y := by
      by_contra! bad
      apply he
      ext i
      simp only [mem_singleton]
      exact ⟨bad i, fun h => h.symm ▸ hy⟩
    exact (ih _ (erase_ssubset hx) y (mem_erase.mpr ⟨Ne.symm hxy,hy⟩) z).trans
      (sub_nonneg.mp (R.diff_nonneg S x hx z))

/-- Factor two, including the return to the initial state. The cover
value C is any upper bound uniform in the starting point. -/
theorem commute (D : Reference V) (A : Policy V)
    (hr : R.rev) (hd : D.rev) (hq : A.q = D.h)
    {L C : ℝ} (hl : 0 ≤ L) (hc : ∀ z, R.H univ z ≤ C)
    (dom : ∀ x y, D.h y x + D.h x y ≤ L * (R.h y x + R.h x y))
    (x : V) (terminal : ∀ z, A.T ∅ z ≤ D.h x z) :
    A.T univ x ≤ 2 * L * C := by
  let G := fun z => (D.mean z - L * R.mean z) / 2
  have loss : ∀ y z, Policy.loss R A L G y z ≤ 0 := by
    intro y z
    unfold Policy.loss G
    rw [hq]
    linarith only [D.skew hd z y, dom z y, congrArg (fun a => L * a) (R.skew hr z y)]
  have ret : ∀ z, A.T ∅ z ≤ L*C + G x - G z := by
    intro z
    have h := loss x z
    unfold Policy.loss at h
    rw [hq] at h
    linarith only [terminal z, h, mul_le_mul_of_nonneg_left
      ((R.hit_le univ x (mem_univ _) z).trans (hc z)) hl]
  linarith only [Policy.transfer R A L (L*C + G x) G loss ret univ x,
    mul_le_mul_of_nonneg_left (hc x) hl]

def ordinary : Policy V where
  Q := fun _ => R.P
  q := R.h
  T := R.H
  hit := fun _ y x h => (R.wait {y} (singleton_nonempty _) x (by simpa using h)).ge
  diag := R.hit_self
  visit := fun S x hx => (R.visit S x hx).le
  wait := fun S hs x hx => (R.wait S hs x hx).le

theorem compare_covers (D : Reference V) {L : ℝ}
    (dom : ∀ y x, D.h y x ≤ L * R.h y x) (S : Finset V) (x : V) :
    D.H S x ≤ L * R.H S x :=
  Policy.ordered_pairs R D.ordinary L dom D.empty S x

theorem reversible_covers (D : Reference V) (hr : R.rev) (hd : D.rev)
    {L C : ℝ} (hl : 0 ≤ L) (hc : ∀ z, R.H univ z ≤ C)
    (dom : ∀ x y, D.h y x + D.h x y ≤ L * (R.h y x + R.h x y))
    (x : V) : D.H univ x ≤ 2 * L * C := by
  apply R.commute D D.ordinary hr hd rfl hl hc dom x
  intro z
  change D.H ∅ z ≤ D.H {x} z
  have a := D.diff_nonneg _ x (mem_singleton_self x) z
  unfold diff at a
  rw [erase_singleton] at a
  exact sub_nonneg.mp a

#print axioms compare_covers
#print axioms reversible_covers
end Reference
#print axioms Reference.diminishing
#print axioms Policy.ordered_pairs
#print axioms Reference.commute
end
end CoverTransfer
