import TernaryChallenge
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Rat.Floor

/-! ## Definitions -/

open Finset
namespace Ternary
abbrev Word := ℕ → Fin 3
/-- The Parikh vector of the half-open interval of letter indices [a,b). -/
def parikh (w : Word) (a b : ℕ) : Fin 3 → ℕ :=
  fun c => ((Ico a b).filter fun i => w i = c).card
/-- All Parikh vectors of nonempty factors in the window [a,a+n). -/
def vectors (w : Word) (a n : ℕ) : Finset (Fin 3 → ℕ) :=
  (((Icc a (a+n) ×ˢ Icc a (a+n)).filter fun z => z.1 < z.2).image
    fun z => parikh w z.1 z.2)
/-- An aligned family of factors, parameterized by x,y < 16^k. -/
def band (w : Word) (k q x y : ℕ) : Fin 3 → ℕ :=
  parikh w (4 * (q * 16^(k+1) + x)) (4 * (q * 16^(k+1) + 8 * 16^k + y))
def box {α : Type} [DecidableEq α] (M : ℕ) (f : ℕ → ℕ → α) : Finset α :=
  (range M ×ˢ range M).image fun z => f z.1 z.2
def slope (F : ℕ → ℚ) : Prop :=
  ∀ i, 0 ≤ F (i+1) - F i ∧ F (i+1) - F i < 2
def near (F : ℕ → ℚ) (a c h : ℕ) : Prop :=
  |(F (a+h) - F a) - (F (c+h) - F c)| ≤ 2
end Ternary

/-! ## DigitDefs -/

namespace Ternary
def digit (a j : ℕ) : ℕ := (a / 16^j) % 16
def apart (a c j : ℕ) : Prop :=
  digit a j ≠ digit c j ∧
  (digit a j + 1) % 16 ≠ digit c j ∧
  digit a j ≠ (digit c j + 1) % 16
def hit (u b : ℚ) : ℚ := if |u| ≤ b then 1 else 0
end Ternary

/-! ## DigitFacts -/

open Finset
open scoped BigOperators

namespace Ternary

lemma range_pow_ne (k : ℕ) : (range (16^k)).Nonempty :=
  nonempty_range_iff.mpr (by positivity)

lemma expect_chunks (n m : ℕ) (f : ℕ → ℚ) :
    (𝔼 x ∈ range (n*m), f x) =
    (𝔼 x ∈ range m, 𝔼 r ∈ range n, f (r*m+x)) := by
  have hs : (∑ x ∈ range (n*m), f x) =
      ∑ r ∈ range n, ∑ x ∈ range m, f (r*m+x) := by
    induction n with
    | zero => simp
    | succ n ih => rw [Nat.succ_mul, sum_range_add, sum_range_succ, ih]
  rw [expect_comm]
  simp_rw [expect_eq_sum_div_card, card_range, hs, div_eq_mul_inv]
  rw [← sum_mul, Nat.cast_mul, mul_inv_rev]
  ring

lemma digit_lt (a j : ℕ) : digit a j < 16 := Nat.mod_lt _ (by decide)

lemma digit_repr (a j : ℕ) :
    digit a j = (a % (16^(j+1))) / (16^j) := by
  rw [pow_succ, Nat.mod_mul_right_div_self]
  rfl

lemma digit_low {j k : ℕ} (h : j < k) (q x : ℕ) :
    digit (q * 16^k + x) j = digit x j := by
  rw [digit_repr, digit_repr]
  obtain ⟨d, hd⟩ := Nat.pow_dvd_pow 16 (show j+1 ≤ k from h)
  rw [hd, Nat.mul_left_comm q, Nat.add_comm, Nat.add_mul_mod_self_left]

lemma digit_mod {j k : ℕ} (h : j < k) (x : ℕ) :
    digit (x % 16^k) j = digit x j := by
  rw [digit_repr, digit_repr, Nat.mod_mod_of_dvd x (Nat.pow_dvd_pow 16 h)]

lemma digit_high {j k : ℕ} (h : k ≤ j) (q : ℕ) {x : ℕ} (hx : x < 16^k) :
    digit (q * 16^k + x) j = digit (q * 16^k) j := by
  obtain ⟨d, hd⟩ := Nat.pow_dvd_pow 16 h
  unfold digit
  rw [hd, ← Nat.div_div_eq_div_mul, ← Nat.div_div_eq_div_mul (q * 16^k) (16^k),
    Nat.mul_comm q (16^k), Nat.mul_add_div (by positivity) q x, Nat.div_eq_of_lt hx,
    Nat.mul_div_cancel_left _ (by positivity), Nat.add_zero]

lemma digit_top {k x r : ℕ} (hx : x < 16^k) (hr : r < 16) :
    digit (r * 16^k + x) k = r := by
  unfold digit
  rw [Nat.mul_comm r, Nat.mul_add_div (by positivity) r x, Nat.div_eq_of_lt hx,
    Nat.add_zero, Nat.mod_eq_of_lt hr]


lemma digit_shift {j t : ℕ} (a : ℕ) (ht : t < 16^j) :
    digit (a+t) j = digit a j ∨ digit (a+t) j = (digit a j + 1) % 16 := by
  let m := 16^j
  have hm : 0 < m := by unfold m; positivity
  have h₁ : a/m ≤ (a+t)/m := Nat.div_le_div_right (Nat.le_add_right _ _)
  have h₂ : (a+t)/m < a/m+2 := by
    apply (Nat.div_lt_iff_lt_mul hm).2
    have h := Nat.mod_add_div a m
    have h' := Nat.mod_lt a hm
    rw [Nat.add_mul, Nat.mul_comm (a/m) m]
    change t < m at ht
    omega
  have H : (a+t)/m = a/m ∨ (a+t)/m = a/m + 1 := by omega
  change (a+t)/m%16 = a/m%16 ∨ (a+t)/m%16 = (a/m%16 + 1)%16
  rcases H with H | H
  · left; rw [H]
  · right; rw [H, Nat.mod_add_mod]

lemma apart_low {j k : ℕ} (h : j < k) (x y r t : ℕ) :
    apart (r*16^k + x) (t*16^k + y) j ↔ apart x y j := by
  simp only [apart, digit_low h]

lemma apart_top {k x y : ℕ} (hx : x < 16^k) (hy : y < 16^k) :
    apart x (8*16^k + y) k := by
  have hzero := digit_top hx (show 0 < 16 by decide)
  simp only [zero_mul, zero_add] at hzero
  rw [apart, hzero, digit_top hy (show 8 < 16 by decide)]
  decide

end Ternary

/-! ## Sampling -/

/-!
Conditioning a rational grid on all coordinates except one.
The coordinate swap is the finite resampling idea also used in
constantterm/gln, AbcConjecture/Foundations/JetTheory/Lifts/LeaveOneOut/
Collisions.lean, theorem expect_update (commit 2e2c0bfdd88e).
This file is independent of that library.
-/
open Finset
open scoped BigOperators
namespace Ternary

private theorem resample {ι : Type} [Fintype ι] [DecidableEq ι] {m : ℕ} [NeZero m]
    (r : ι) (F : (ι → Fin m) → ℚ) :
    (𝔼 z, F z) = (𝔼 z, 𝔼 v, F (Function.update z r v)) := by
  let exchange : ((ι → Fin m) × Fin m) → ((ι → Fin m) × Fin m) :=
    fun a => (Function.update a.1 r a.2, a.1 r)
  have twice : Function.Involutive exchange := by
    rintro ⟨z,v⟩
    simp [exchange]
  calc
    _ = 𝔼 a : ((ι → Fin m) × Fin m), F a.1 := by
      rw [← univ_product_univ, expect_product]
      simp
    _ = 𝔼 a : ((ι → Fin m) × Fin m), F (exchange a).1 := by
      exact Fintype.expect_equiv (twice.toPerm exchange)
        (fun a => F a.1) (fun a => F (exchange a).1) (fun a => by
          change F a.1 = F (exchange (exchange a)).1
          rw [twice a])
    _ = _ := by rw [← univ_product_univ, expect_product]

private theorem span_bound {m : ℕ} (s : Finset (Fin m)) (hs : s.Nonempty) :
    (s.card : ℚ) ≤ ((s.max' hs).val : ℚ) + 1 - ((s.min' hs).val : ℚ) := by
  have hh : s.card ≤ (Icc (s.min' hs).val (s.max' hs).val).card := by
    apply card_le_card_of_injOn Fin.val _ Fin.val_injective.injOn
    intro x hx
    exact mem_Icc.mpr ⟨s.min'_le x hx, s.le_max' x hx⟩
  rw [Nat.card_Icc] at hh
  have hle : (s.min' hs).val ≤ (s.max' hs).val := s.min'_le _ (s.max'_mem hs)
  have t : s.card + (s.min' hs).val ≤ (s.max' hs).val + 1 := by omega
  rw [le_sub_iff_add_le]
  exact_mod_cast t

theorem sample_bound {ι : Type} [Fintype ι] [DecidableEq ι] {m : ℕ} [NeZero m]
    (r : ι) (h j : ℕ) (hh : 0 < h) (hm : h ≤ m)
    (b : ℚ) (hb : b ≤ 4)
    (f : (ι → Fin m) → ℚ)
    (hu : ∀ (z : ι → Fin m) (v : Fin m),
      f (Function.update z r v) = f z +
        (h : ℚ) * ((v.val : ℚ) - (z r).val) / (2^(j+1) * (m : ℚ))) :
    (𝔼 z, hit (f z) b) ≤ 17 * 2^j / (h : ℚ) := by
  have hm0 : 0 < (m : ℚ) := by exact_mod_cast hh.trans_le hm
  have hh0 : 0 < (h : ℚ) := by exact_mod_cast hh
  rw [resample r (fun z => hit (f z) b)]
  refine expect_le univ_nonempty ?_
  intro z _
  rw [Fintype.expect_eq_sum_div_card, Fintype.card_fin]
  unfold hit
  rw [sum_boole]
  let S := univ.filter fun v : Fin m => |f (Function.update z r v)| ≤ b
  change (S.card : ℚ) / m ≤ _
  by_cases hs : S.Nonempty
  · have key (v : Fin m) (hv : v ∈ S) := abs_le.mp (mem_filter.mp hv).2
    have h1 := (key _ (S.min'_mem hs)).1
    have h2 := (key _ (S.max'_mem hs)).2
    rw [hu] at h1 h2
    have hd : (h : ℚ) * ((S.max' hs).val - ((S.min' hs).val : ℚ)) /
        (2^(j+1) * (m : ℚ)) ≤ 8 := by
      simp only [div_eq_mul_inv] at h1 h2 ⊢
      linarith only [h1, h2, hb]
    have hy := (div_le_iff₀ (by positivity : (0:ℚ) < 2^(j+1) * (m:ℚ))).mp hd
    rw [pow_succ] at hy
    have hs1 := mul_le_mul_of_nonneg_left (span_bound S hs) hh0.le
    have haux : (h:ℚ) ≤ 2^j * (m:ℚ) := by
      have hml : (h:ℚ) ≤ m := by exact_mod_cast hm
      exact hml.trans (le_mul_of_one_le_left hm0.le (one_le_pow₀ (by norm_num)))
    rw [div_le_div_iff₀ hm0 hh0]
    linarith only [hs1, hy, haux]
  · rw [not_nonempty_iff_eq_empty.mp hs, card_empty, Nat.cast_zero, zero_div]
    positivity

end Ternary

/-! ## Separation -/

open Finset
open scoped BigOperators

namespace Ternary

private lemma row_bound (r : ℕ) (hr : r < 16) (f : ℕ → ℚ)
    (A : ℚ) (ha : 0 ≤ A)
    (htop : ∀ t, t < 16 → f t ≤ 8192 * A)
    (hsep : ∀ t, t < 16 → r ≠ t → (r+1)%16 ≠ t → r ≠ (t+1)%16 → f t ≤ 289 * A) :
    (𝔼 t ∈ range 16, f t) ≤ 2048 * A := by
  let bad : Finset ℕ := {r,(r+1)%16,(r+15)%16}
  have hc : bad.card ≤ 3 := by
    have h₁ := card_insert_le r ({(r+1)%16,(r+15)%16} : Finset ℕ)
    have h₂ := card_insert_le ((r+1)%16) ({(r+15)%16} : Finset ℕ)
    rw [card_singleton] at h₂
    unfold bad
    omega
  have hle : (∑ t ∈ range 16, f t) ≤
      ∑ t ∈ range 16, (289 * A + (if t ∈ bad then 1 else 0 : ℚ) * (8192*A)) := by
    apply sum_le_sum
    intro t ht
    have ht' := mem_range.mp ht
    by_cases hb : t ∈ bad
    · rw [if_pos hb, one_mul]
      linarith [htop t ht']
    · rw [if_neg hb, zero_mul, add_zero]
      simp only [bad, mem_insert, mem_singleton] at hb
      apply hsep t ht' <;> omega
  rw [sum_add_distrib, sum_const, ← sum_mul, sum_boole, card_range, nsmul_eq_mul] at hle
  have hbc : (((range 16).filter fun t => t ∈ bad).card : ℚ) ≤ 3 := by
    exact_mod_cast (le_trans (card_le_card (show (range 16).filter (fun t => t ∈ bad) ⊆ bad from
      fun _ h => (mem_filter.mp h).2)) hc)
  rw [expect_eq_sum_div_card, card_range]
  norm_num at hle ⊢
  linarith [mul_le_mul_of_nonneg_right hbc ha]

lemma expect_two_chunks (n m : ℕ) (f : ℕ → ℕ → ℚ) :
    (𝔼 x ∈ range (n*m), 𝔼 y ∈ range (n*m), f x y) =
    (𝔼 x ∈ range m, 𝔼 y ∈ range m, 𝔼 r ∈ range n, 𝔼 t ∈ range n, f (r*m+x) (t*m+y)) := by
  rw [expect_chunks]
  apply expect_congr rfl
  intro x _
  simp_rw [expect_chunks n m]
  rw [expect_comm]

private lemma join_lt {x r k : ℕ} (hx : x < 16^k) (hr : r < 16) :
    r * 16^k + x < 16^(k+1) := by
  rw [pow_succ, Nat.mul_comm (16^k)]
  exact lt_of_lt_of_le (by rw [Nat.succ_mul]; omega :
    r * 16^k + x < (r+1)*16^k) (Nat.mul_le_mul_right _ hr)


/-- Work downwards from the highest varying digit. At most three of its
sixteen values can use the previous bound instead of the sharper estimate. -/
theorem separation_bound (s k h : ℕ) (hs : s ≤ k)
    (f : ℕ → ℕ → ℚ)
    (htop : ∀ x y, x < 16^k → y < 16^k → f x y ≤ 2^11 * 4^k / (h : ℚ)^2)
    (hsep : ∀ x y j, x < 16^k → y < 16^k → s ≤ j → j < k → apart x y j →
      f x y ≤ 289 * 4^j / (h : ℚ)^2) :
    (𝔼 x ∈ range (16^k), 𝔼 y ∈ range (16^k), f x y)
      ≤ 2^11 * 4^s / (h : ℚ)^2 := by
  induction k, hs using Nat.le_induction generalizing f with
  | base =>
    apply expect_le (range_pow_ne s)
    intro x hx
    apply expect_le (range_pow_ne s)
    intro y hy
    exact htop _ _ (mem_range.mp hx) (mem_range.mp hy)
  | succ k hsk ih =>
    rw [pow_succ', expect_two_chunks]
    apply ih
    · intro x y hx hy
      apply expect_le (show (range 16).Nonempty from ⟨0,by simp⟩)
      intro r hr
      have hr' := mem_range.mp hr
      rw [show (2:ℚ)^11 * 4^k / (h : ℚ)^2 = 2048 * (4^k / (h : ℚ)^2) by ring]
      apply row_bound r hr' _ _ (by positivity)
      · intro t ht
        refine (htop _ _ (join_lt hx hr') (join_lt hy ht)).trans_eq ?_
        ring
      · intro t ht h₁ h₂ h₃
        have ha : apart (r*16^k+x) (t*16^k+y) k := by
          rw [apart, digit_top hx hr', digit_top hy ht]
          exact ⟨h₁,h₂,h₃⟩
        refine (hsep _ _ _ (join_lt hx hr') (join_lt hy ht) hsk (by omega) ha).trans_eq ?_
        ring
    · intro x y j hx hy hsj hjk ha
      apply expect_le (show (range 16).Nonempty from ⟨0,by simp⟩)
      intro r hr
      apply expect_le (show (range 16).Nonempty from ⟨0,by simp⟩)
      intro t ht
      exact hsep _ _ j (join_lt hx (mem_range.mp hr)) (join_lt hy (mem_range.mp ht))
        hsj (by omega) ((apart_low hjk x y r t).2 ha)

end Ternary

/-! ## Shell -/

open Finset
open scoped BigOperators
namespace Ternary

/-! Partition the positive shifts into intervals [16^t, 16^(t+1)).
For each shift we pay for the early scales separately and the tail once. -/

private theorem shift_partition (k : ℕ) (f : ℕ → ℚ) :
    ∑ h ∈ Ico 1 (16^k), f h =
      ∑ t ∈ range k, ∑ h ∈ Ico (16^t) (16^(t+1)), f h := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, ← ih]
    exact (sum_Ico_consecutive f (Nat.pow_pos (by decide : 0 < 16))
      (Nat.pow_le_pow_right (by decide) (Nat.le_succ k))).symm

private theorem shell_series (N : ℕ) :
    (∑ t ∈ range N, (2:ℚ)^19 * (1/2)^t) ≤ 2^20 := by
  have eq : (∑ t ∈ range N, (2:ℚ)^19 * (1/2)^t) = 2^20 * (1 - (1/2)^N) := by
    induction N with
    | zero => simp
    | succ t ih => rw [sum_range_succ, ih, pow_succ]; ring
  rw [eq]
  linarith [show (0 : ℚ) ≤ (1/2)^N by positivity]

private theorem shell_arith (t : ℕ) :
    (16:ℚ)^(t+1) * (4 * (t+1:ℚ) * (2^11 * 4^(t+1) / (16^t)^2)) ≤
      2^19 * (1/2)^t := by
  have ht : (t+1 : ℚ) ≤ 2^t := by
    exact_mod_cast (show t+1 ≤ 2^t from Nat.lt_two_pow_self)
  calc
    _ ≤ (16:ℚ)^(t+1) * (4 * 2^t * (2^11 * 4^(t+1) / (16^t)^2)) := by gcongr
    _ = _ := by
      have p4 : (4:ℚ)^t = (2^t)^2 := by
        rw [← pow_mul, Nat.mul_comm, pow_mul]
        norm_num
      have p16 : (16:ℚ)^t = (2^t)^4 := by
        rw [← pow_mul, Nat.mul_comm, pow_mul]
        norm_num
      rw [pow_succ (16:ℚ), pow_succ (4:ℚ), p4, p16, one_div_pow]
      field_simp
      ring

theorem shell_bound {Ω : Type} [Fintype Ω] [Nonempty Ω] (N : ℕ)
    (X Y : Ω → ℕ → ℕ → ℚ)
    (hx : ∀ ω h k, 0 ≤ X ω h k)
    (hy : ∀ ω h s, 0 ≤ Y ω h s)
    (hearly : ∀ h s k : ℕ, 0 < s → s ≤ N → 16^(s-1) ≤ h → h < 16^s →
      s ≤ k → k < 4*s → (𝔼 ω, X ω h k) ≤ 2^11 * 4^s / (h : ℚ)^2)
    (hlate : ∀ h s : ℕ, 0 < s → s ≤ N → 16^(s-1) ≤ h → h < 16^s →
      (𝔼 ω, Y ω h s) ≤ 2^11 * 4^s / (h : ℚ)^2)
    (hdom : ∀ ω, ∀ h s k : ℕ, 0 < s → s ≤ N → 16^(s-1) ≤ h → h < 16^s →
      4*s ≤ k → k ≤ N → X ω h k ≤ Y ω h s) :
    ∃ ω, ∀ k : ℕ, k ≤ N → (∑ h ∈ Ico 1 (16^k), X ω h k) ≤ 2^20 := by
  let J (t : ℕ) := Ico (16^t) (16^(t+1))
  let K (t : ℕ) := Ico (t+1) (4*(t+1))
  let V (ω : Ω) (t h : ℕ) := Y ω h (t+1) + ∑ k ∈ K t, X ω h k
  let U (ω : Ω) (t : ℕ) := ∑ h ∈ J t, V ω t h
  let T (ω : Ω) := ∑ t ∈ range N, U ω t
  have bound₁ (t : ℕ) (ht : t < N) (h : ℕ) (hh : h ∈ J t) :
      (𝔼 ω, V ω t h) ≤
        4 * (t+1 : ℚ) * (2^11 * 4^(t+1) / (16^t)^2) := by
    have hl := (mem_Ico.mp hh).1
    have hr := (mem_Ico.mp hh).2
    have h₀ : (16:ℚ)^t ≤ h := by exact_mod_cast hl
    let A : ℚ := 2^11 * 4^(t+1) / (16^t)^2
    have hA : 0 ≤ A := by unfold A; positivity
    have fac : 2^11 * 4^(t+1) / (h : ℚ)^2 ≤ A :=
      div_le_div_of_nonneg_left (by positivity) (by positivity)
        (pow_le_pow_left₀ (by positivity) h₀ _)
    have y0 : (𝔼 ω, Y ω h (t+1)) ≤ A :=
      (hlate h (t+1) (Nat.succ_pos _) ht hl hr).trans fac
    have x0 : ∀ k ∈ K t, (𝔼 ω, X ω h k) ≤ A := by
      intro k hk
      obtain ⟨hk₁,hk₂⟩ := mem_Ico.mp hk
      exact (hearly h (t+1) k (Nat.succ_pos _) ht hl hr hk₁ hk₂).trans fac
    have kc : (1:ℚ) + (K t).card ≤ 4 * ((t : ℚ)+1) := by
      exact_mod_cast (show 1 + (K t).card ≤ 4*(t+1) by
        unfold K; rw [Nat.card_Ico]; omega)
    unfold V
    rw [expect_add_distrib, expect_sum_comm]
    calc
      _ ≤ A + ∑ _ ∈ K t, A := add_le_add y0 (sum_le_sum x0)
      _ = (1 + ((K t).card : ℚ)) * A := by rw [sum_const, nsmul_eq_mul]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_right kc hA
  have bound₂ (t : ℕ) (ht : t ∈ range N) :
      (𝔼 ω, U ω t) ≤ 2^19 * (1/2)^t := by
    unfold U
    rw [expect_sum_comm]
    have jc : ((J t).card : ℚ) ≤ 16^(t+1) := by
      exact_mod_cast (show (J t).card ≤ 16^(t+1) by
        unfold J; rw [Nat.card_Ico]; exact Nat.sub_le _ _)
    calc
      _ ≤ ∑ _ ∈ J t, 4 * ((t:ℚ)+1) * (2^11 * 4^(t+1) / (16^t)^2) :=
        sum_le_sum (bound₁ t (mem_range.mp ht))
      _ ≤ (16:ℚ)^(t+1) * (4 * (t+1:ℚ) * (2^11 * 4^(t+1) / (16^t)^2)) := by
        rw [sum_const, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right jc (by positivity)
      _ ≤ _ := shell_arith t
  have tot : (𝔼 ω, T ω) ≤ 2^20 := by
    unfold T
    rw [expect_sum_comm]
    exact (sum_le_sum bound₂).trans (shell_series N)
  obtain ⟨ω, _, hω⟩ := exists_le_of_expect_le univ_nonempty tot
  refine ⟨ω, ?_⟩
  intro k hk
  rw [shift_partition]
  calc
    _ ≤ ∑ t ∈ range k, U ω t := by
      apply sum_le_sum
      intro t ht
      have htk : t+1 ≤ k := mem_range.mp ht
      apply sum_le_sum
      intro h hh
      by_cases he : k < 4*(t+1)
      · exact le_add_of_nonneg_of_le (hy _ _ _)
          (single_le_sum (fun i _ => hx ω h i) (show k ∈ K t from mem_Ico.mpr ⟨htk, he⟩))
      · exact le_add_of_le_of_nonneg
          (hdom ω h (t+1) k (Nat.succ_pos _) (htk.trans hk)
            (mem_Ico.mp hh).1 (mem_Ico.mp hh).2 (le_of_not_gt he) hk)
          (sum_nonneg (fun i _ => hx ω h i))
    _ ≤ T ω := by
      apply sum_le_sum_of_subset_of_nonneg (range_mono hk)
      intro t _ _
      exact sum_nonneg fun h _ =>
        add_nonneg (hy _ _ _) (sum_nonneg fun i _ => hx ω h i)
    _ ≤ _ := hω

end Ternary

/-! ## Signals -/

open Finset
open scoped BigOperators

namespace Ternary

/-!
One scalar coordinate at finite depth. The adjacent-digit average in 'weight'
means that resampling the starting digit affects every step of a sufficiently
short interval, even when the digit changes partway along it. The final
construction uses two independently chosen scalar coordinates.
-/

abbrev Levels (N : ℕ) := 4*N+1
abbrev Grid (N : ℕ) := 16 ^ Levels N

abbrev Seed (N : ℕ) := (Fin (Levels N) × Fin 16) → Fin (Grid N)
abbrev Pair (N : ℕ) := Seed N × Seed N

def slot (N j r : ℕ) : Fin (Levels N) × Fin 16 :=
  (⟨j % Levels N, Nat.mod_lt _ (by unfold Levels; omega)⟩,
   ⟨r % 16, Nat.mod_lt _ (by decide)⟩)

variable {N : ℕ}

def weight (z : Seed N) (j d : ℕ) : ℚ :=
  (((z (slot N j d)).val : ℚ) + (z (slot N j (d + 15))).val) /
    (2^(j+1) * (Grid N : ℚ))

def signal (z : Seed N) (a : ℕ) : ℚ :=
  ∑ i ∈ range a, ∑ j ∈ range (Levels N), weight z j (digit i j)

def piece (z : Seed N) (j a c h : ℕ) : ℚ :=
  ∑ i ∈ range h, (weight z j (digit (a+i) j) - weight z j (digit (c+i) j))

def contrast (z : Seed N) (p a c h : ℕ) : ℚ :=
  ∑ j ∈ range p, piece z j a c h

lemma grid_pos (N : ℕ) : 0 < Grid N := by unfold Grid; positivity

lemma weight_bounds (z : Seed N) (j d : ℕ) :
    0 ≤ weight z j d ∧ weight z j d ≤ 1 / 2^j := by
  have hm : 0 < (Grid N : ℚ) := by exact_mod_cast grid_pos N
  unfold weight
  refine ⟨by positivity, ?_⟩
  have h₁ : ((z (slot N j d)).val : ℚ) < Grid N := by exact_mod_cast (z (slot N j d)).isLt
  have h₂ : ((z (slot N j (d+15))).val : ℚ) < Grid N := by
    exact_mod_cast (z (slot N j (d+15))).isLt
  rw [pow_succ]
  field_simp
  linarith

lemma geo_block (k n : ℕ) :
    (∑ j ∈ range n, (1:ℚ) / 2^(k+j)) = 2 / 2^k - 2 / 2^(k+n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, ← add_assoc, pow_succ (2:ℚ) (k+n)]
    field_simp
    ring

lemma signal_slope (z : Seed N) : slope (signal z) := by
  intro i
  unfold signal
  rw [sum_range_succ, add_sub_cancel_left]
  refine ⟨sum_nonneg (fun j _ => (weight_bounds z j _).1), ?_⟩
  calc
    _ ≤ ∑ j ∈ range (Levels N), (1:ℚ) / 2^j :=
      sum_le_sum (fun j _ => (weight_bounds z j _).2)
    _ = 2 - 2 / 2^(Levels N) := by simpa using geo_block 0 (Levels N)
    _ < 2 := sub_lt_self _ (by positivity)

lemma signal_diff (z : Seed N) (a c h : ℕ) :
    (signal z (a+h) - signal z a) - (signal z (c+h) - signal z c) =
      contrast z (Levels N) a c h := by
  unfold signal contrast piece
  rw [sum_range_add, add_sub_cancel_left, sum_range_add, add_sub_cancel_left,
    ← sum_sub_distrib]
  simp_rw [← sum_sub_distrib]
  rw [sum_comm]

end Ternary

/-! ## Response -/

open Finset
open scoped BigOperators

namespace Ternary

variable {N : ℕ}

lemma slot_inj {j k : ℕ} (hj : j < Levels N) (hk : k < Levels N) (d r : ℕ) :
    slot N j d = slot N k r ↔ j = k ∧ d % 16 = r % 16 := by
  simp [slot, Nat.mod_eq_of_lt hj, Nat.mod_eq_of_lt hk]

private lemma weight_update_other (z : Seed N) (v : Fin (Grid N))
    {j k : ℕ} (hj : j < Levels N) (hk : k < Levels N) (hne : j ≠ k) (r d : ℕ) :
    weight (Function.update z (slot N j r) v) k d = weight z k d := by
  have ht (e : ℕ) : slot N k e ≠ slot N j r := by
    rw [Ne, slot_inj hk hj]
    exact fun h => hne h.1.symm
  simp only [weight, Function.update_of_ne (ht _)]

lemma weight_update_first (z : Seed N) (v : Fin (Grid N))
    {j : ℕ} (hj : j < Levels N) (a : ℕ) {i : ℕ} (hi : i < 16^j) :
    weight (Function.update z (slot N j (digit a j)) v) j (digit (a+i) j) =
      weight z j (digit (a+i) j) +
        ((v.val : ℚ) - (z (slot N j (digit a j))).val) / (2^(j+1) * (Grid N : ℚ)) := by
  have ha := digit_lt a j
  have hi' := digit_shift a hi
  have hd := digit_lt (a+i) j
  unfold weight
  rcases hi' with h | h
  · have hne : slot N j (digit (a+i) j + 15) ≠ slot N j (digit a j) := by
      rw [Ne, slot_inj hj hj]
      omega
    rw [Function.update_of_ne hne, h, Function.update_self]
    ring
  · have hne : slot N j (digit (a+i) j) ≠ slot N j (digit a j) := by
      rw [Ne, slot_inj hj hj]
      omega
    have he : slot N j (digit (a+i) j + 15) = slot N j (digit a j) := by
      rw [slot_inj hj hj]
      omega
    rw [Function.update_of_ne hne, he, Function.update_self]
    ring

lemma weight_update_second (z : Seed N) (v : Fin (Grid N))
    {j : ℕ} (hj : j < Levels N) {a c : ℕ} (hac : apart a c j) {i : ℕ} (hi : i < 16^j) :
    weight (Function.update z (slot N j (digit a j)) v) j (digit (c+i) j) =
      weight z j (digit (c+i) j) := by
  have ha := digit_lt a j
  have hc := digit_lt c j
  have hi' := digit_shift c hi
  have hd := digit_lt (c+i) j
  unfold apart at hac
  have hne₁ : slot N j (digit (c+i) j) ≠ slot N j (digit a j) := by
    rw [Ne, slot_inj hj hj]
    omega
  have hne₂ : slot N j (digit (c+i) j + 15) ≠ slot N j (digit a j) := by
    rw [Ne, slot_inj hj hj]
    omega
  unfold weight
  rw [Function.update_of_ne hne₁, Function.update_of_ne hne₂]

lemma piece_response (z : Seed N) (v : Fin (Grid N))
    {j : ℕ} (hj : j < Levels N) {a c : ℕ} (hac : apart a c j) {h : ℕ} (hh : h ≤ 16^j) :
    piece (Function.update z (slot N j (digit a j)) v) j a c h =
      piece z j a c h +
        (h : ℚ) * ((v.val : ℚ) - (z (slot N j (digit a j))).val) /
          (2^(j+1) * (Grid N : ℚ)) := by
  let R := ((v.val : ℚ) - (z (slot N j (digit a j))).val) / (2^(j+1) * (Grid N : ℚ))
  have hv : (h : ℚ) * ((v.val : ℚ) - (z (slot N j (digit a j))).val) /
          (2^(j+1) * (Grid N : ℚ)) = ∑ _ ∈ range h, R := by
    rw [sum_const, nsmul_eq_mul, card_range]
    unfold R
    ring
  unfold piece
  rw [hv, ← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  have hlt := (mem_range.mp hi).trans_le hh
  rw [weight_update_first z v hj a hlt, weight_update_second z v hj hac hlt]
  unfold R
  ring

/-- Only the chosen level changes. Its starting digit contributes to
all h terms on the left and to none of the terms on the right. -/
lemma contrast_response (z : Seed N) (v : Fin (Grid N))
    {j p : ℕ} (hjp : j < p) (hp : p ≤ Levels N)
    {a c : ℕ} (hac : apart a c j) {h : ℕ} (hh : h ≤ 16^j) :
    contrast (Function.update z (slot N j (digit a j)) v) p a c h =
      contrast z p a c h +
        (h : ℚ) * ((v.val : ℚ) - (z (slot N j (digit a j))).val) /
          (2^(j+1) * (Grid N : ℚ)) := by
  have hj := hjp.trans_le hp
  let R := (h : ℚ) * ((v.val : ℚ) - (z (slot N j (digit a j))).val) /
          (2^(j+1) * (Grid N : ℚ))
  have hv : R = ∑ k ∈ range p, if k = j then R else 0 := by
    simp only [sum_ite_eq', mem_range, if_pos hjp]
  change _ = _ + R
  unfold contrast
  rw [hv, ← sum_add_distrib]
  apply sum_congr rfl
  intro k hk
  by_cases hkj : k = j
  · subst k
    rw [if_pos rfl]
    exact piece_response z v hj hac hh
  · rw [if_neg hkj, add_zero]
    have hk' := (mem_range.mp hk).trans_le hp
    simp only [piece, weight_update_other z v hj hk' (Ne.symm hkj)]

def passes (z : Pair N) (p a c h : ℕ) (b : ℚ) : ℚ :=
  hit (contrast z.1 p a c h) b * hit (contrast z.2 p a c h) b

lemma hit_bounds (u b : ℚ) : 0 ≤ hit u b ∧ hit u b ≤ 1 := by
  unfold hit
  split <;> norm_num

lemma passes_bounds (z : Pair N) (p a c h : ℕ) (b : ℚ) :
    0 ≤ passes z p a c h b ∧ passes z p a c h b ≤ 1 := by
  unfold passes
  constructor
  · exact mul_nonneg (hit_bounds _ _).1 (hit_bounds _ _).1
  · exact mul_le_one₀ (hit_bounds _ _).2 (hit_bounds _ _).1 (hit_bounds _ _).2

lemma pass_rate (N : ℕ) {p j a c h : ℕ} {b : ℚ}
    (hjp : j < p) (hp : p ≤ Levels N) (hac : apart a c j)
    (hh₀ : 0 < h) (hh : h ≤ 16^j) (hb : b ≤ 4) :
    (𝔼 z : Pair N, passes z p a c h b) ≤ 289 * 4^j / (h : ℚ)^2 := by
  have hm : h ≤ Grid N := hh.trans (Nat.pow_le_pow_right (by decide) (by omega : j ≤ Levels N))
  let test (z : Seed N) := hit (contrast z p a c h) b
  have H : (𝔼 z, test z) ≤ 17 * 2^j / (h : ℚ) :=
    sample_bound (slot N j (digit a j)) h j hh₀ hm b hb (fun z => contrast z p a c h)
      (fun z v => contrast_response z v hjp hp hac hh)
  have H₀ : 0 ≤ (𝔼 z, test z) := expect_nonneg (fun _ _ => (hit_bounds _ _).1)
  rw [← univ_product_univ, expect_product]
  change (𝔼 x, 𝔼 y, test x * test y) ≤ _
  rw [← Fintype.expect_mul_expect]
  refine (mul_self_le_mul_self H₀ H).trans_eq ?_
  have heq : (4:ℚ)^j = (2^j)^2 := by
    rw [← pow_mul, Nat.mul_comm, pow_mul]
    norm_num
  rw [heq]
  ring

end Ternary

/-! ## Rates -/

open Finset
open scoped BigOperators

namespace Ternary

variable {N : ℕ}

/-- The early test, with two separated subintervals at digit k. -/
def testX (z : Pair N) (h k x y : ℕ) :=
  passes z (k+1) x (8*16^k+y) h 2

def early (z : Pair N) (h k : ℕ) : ℚ :=
  𝔼 x ∈ range (16^k), 𝔼 y ∈ range (16^k), testX z h k x y

/-- The tail test on all pairs of residues. -/
def late (z : Pair N) (h s : ℕ) : ℚ :=
  𝔼 x ∈ range (16^(4*s)), 𝔼 y ∈ range (16^(4*s)), passes z (4*s) x y h 4

lemma early_nonneg (z : Pair N) (h k : ℕ) : 0 ≤ early z h k :=
  expect_nonneg fun _ _ => expect_nonneg fun _ _ => (passes_bounds _ _ _ _ _ _).1

lemma late_nonneg (z : Pair N) (h s : ℕ) : 0 ≤ late z h s :=
  expect_nonneg fun _ _ => expect_nonneg fun _ _ => (passes_bounds _ _ _ _ _ _).1

private lemma reorder {Ω : Type} [Fintype Ω] (k : ℕ) (F : Ω → ℕ → ℕ → ℚ) :
    (𝔼 z, 𝔼 x ∈ range (16^k), 𝔼 y ∈ range (16^k), F z x y) =
    (𝔼 x ∈ range (16^k), 𝔼 y ∈ range (16^k), 𝔼 z, F z x y) := by
  rw [expect_comm]
  apply expect_congr rfl
  intro x _
  rw [expect_comm]

lemma early_rate (N h s k : ℕ) (hs : s ≤ N) (hh₀ : 0 < h)
    (hh : h < 16^s) (hsk : s ≤ k) (hk : k < 4*s) :
    (𝔼 z : Pair N, early z h k) ≤ 2^11 * 4^s / (h : ℚ)^2 := by
  have hp : k+1 ≤ Levels N := by unfold Levels; omega
  unfold early
  rw [reorder]
  apply separation_bound s k h hsk
  · intro x y hx hy
    have hh' : h ≤ 16^k := hh.le.trans (Nat.pow_le_pow_right (by decide) hsk)
    unfold testX
    refine (pass_rate N (p:=k+1) (b:=2) (by omega) hp (apart_top hx hy)
      hh₀ hh' (by norm_num)).trans ?_
    gcongr
    norm_num
  · intro x y j _ _ hj hjk ha
    have hh' : h ≤ 16^j := hh.le.trans (Nat.pow_le_pow_right (by decide) hj)
    have hac : apart x (8*16^k+y) j := by
      simpa only [zero_mul, zero_add] using (apart_low hjk x y 0 8).2 ha
    exact pass_rate N (by omega) hp hac hh₀ hh' (by norm_num)

lemma late_cut {h s : ℕ} (hh : h < 16^s) : h ≤ 2^(4*s) := by
  rw [pow_mul]
  exact hh.le

lemma late_rate (N h s : ℕ) (hs : s ≤ N) (hh₀ : 0 < h) (hh : h < 16^s) :
    (𝔼 z : Pair N, late z h s) ≤ 2^11 * 4^s / (h : ℚ)^2 := by
  have hp : 4*s ≤ Levels N := by unfold Levels; omega
  unfold late
  rw [reorder (4*s) (fun z x y => passes z (4*s) x y h 4)]
  apply separation_bound s (4*s) h (by omega)
  · intro x y _ _
    refine le_trans (expect_le univ_nonempty (fun _ _ => (passes_bounds _ _ _ _ _ _).2)) ?_
    rw [le_div_iff₀ (by positivity), one_mul]
    have ht : (h : ℚ) ≤ 2^(4*s) := by exact_mod_cast late_cut hh
    have hpow : ((2:ℚ)^(4*s))^2 = 4^(4*s) := by
      rw [← pow_mul, Nat.mul_comm, pow_mul]
      norm_num
    refine (pow_le_pow_left₀ (by positivity) ht 2).trans ?_
    rw [hpow]
    exact le_mul_of_one_le_left (by positivity) (by norm_num)
  · intro x y j _ _ hj hjk ha
    have hh' : h ≤ 16^j := hh.le.trans (Nat.pow_le_pow_right (by decide) hj)
    exact pass_rate N hjk hp ha hh₀ hh' (by norm_num)

end Ternary

/-! ## Tail -/

open Finset
open scoped BigOperators

namespace Ternary

variable {N : ℕ}

private lemma piece_abs_le (z : Seed N) (j a c h : ℕ) :
    |piece z j a c h| ≤ (h : ℚ) * (1 / 2^j) := by
  unfold piece
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [show (h : ℚ) * (1 / 2^j) = ∑ _ ∈ range h, (1:ℚ) / 2^j by
    rw [sum_const, card_range, nsmul_eq_mul]]
  apply sum_le_sum
  intro i _
  have h₁ := weight_bounds z j (digit (a+i) j)
  have h₂ := weight_bounds z j (digit (c+i) j)
  rw [abs_le]
  constructor <;> linarith

lemma contrast_tail (z : Seed N) {K p a c h : ℕ}
    (hp : K ≤ p) (hh : h ≤ 2^K) :
    |contrast z p a c h - contrast z K a c h| ≤ 2 := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le hp
  unfold contrast
  rw [sum_range_add, add_sub_cancel_left]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ j ∈ range n, (h : ℚ) * (1 / 2^(K+j)) :=
      sum_le_sum fun j _ => piece_abs_le z _ a c h
    _ ≤ 2 := by
      rw [← mul_sum, geo_block]
      have hh' : (h : ℚ) ≤ 2^K := by exact_mod_cast hh
      calc
        _ ≤ (h : ℚ) * (2 / 2^K) := by gcongr; exact sub_le_self _ (by positivity)
        _ ≤ 2^K * ((2:ℚ) / 2^K) := by gcongr
        _ = 2 := by field_simp

lemma contrast_periodic (z : Seed N) (p a c h r t : ℕ) :
    contrast z p (r*16^p+a) (t*16^p+c) h = contrast z p a c h := by
  unfold contrast
  apply sum_congr rfl
  intro j hj
  have hlt := mem_range.mp hj
  unfold piece
  apply sum_congr rfl
  intro i _
  rw [Nat.add_assoc, Nat.add_assoc (t*16^p), digit_low hlt, digit_low hlt]

private lemma hit_tail (z : Seed N) {K p a c h : ℕ}
    (hp : K ≤ p) (hh : h ≤ 2^K) :
    hit (contrast z p a c h) 2 ≤ hit (contrast z K a c h) 4 := by
  have ht := abs_le.mp (contrast_tail z (a:=a) (c:=c) hp hh)
  by_cases hv : |contrast z p a c h| ≤ 2
  · have hv' := abs_le.mp hv
    have hv₄ : |contrast z K a c h| ≤ 4 := abs_le.mpr (by constructor <;> linarith)
    simp only [hit, if_pos hv, if_pos hv₄, le_refl]
  · rw [hit, if_neg hv]
    exact (hit_bounds _ _).1

lemma passes_tail (z : Pair N) {K p a c h : ℕ}
    (hp : K ≤ p) (hh : h ≤ 2^K) :
    passes z p a c h 2 ≤ passes z K a c h 4 := by
  exact mul_le_mul (hit_tail z.1 hp hh) (hit_tail z.2 hp hh)
    (hit_bounds _ _).1 (hit_bounds _ _).1

/-- Every late test is bounded by the same average over residue pairs,
without any summation over the later scales. -/
lemma early_le_late (z : Pair N) {h s k : ℕ} (hh : h < 16^s) (hk : 4*s ≤ k) :
    early z h k ≤ late z h s := by
  have hcut := late_cut hh
  let K := 4*s
  obtain ⟨n, hn⟩ := Nat.pow_dvd_pow 16 hk
  have hn' : 16^k = n * 16^K := hn.trans (Nat.mul_comm _ _)
  have hpos : 0 < n := by
    by_contra! h
    have hn₀ : n = 0 := by omega
    have hp : 0 < 16^k := by positivity
    rw [hn', hn₀, zero_mul] at hp
    omega
  have hne : (range n).Nonempty := nonempty_range_iff.mpr hpos.ne'
  unfold early late
  rw [hn', expect_two_chunks]
  apply expect_le_expect
  intro x _
  apply expect_le_expect
  intro y _
  apply expect_le hne
  intro r _
  apply expect_le hne
  intro t _
  unfold testX
  refine (passes_tail z (K:=K) (by unfold K; omega) hcut).trans_eq ?_
  rw [hn', show (8 * (n * 16^K) + (t * 16^K + y)) = (8*n+t) * 16^K + y by ring]
  unfold passes K
  rw [contrast_periodic z.1, contrast_periodic z.2]

theorem choose_pair (N : ℕ) :
    ∃ z : Pair N, ∀ k : ℕ, k ≤ N → (∑ h ∈ Ico 1 (16^k), early z h k) ≤ 2^20 := by
  apply shell_bound N early late early_nonneg late_nonneg
  · intro h s k _ hs hlo hhi hsk hk
    exact early_rate N h s k hs (lt_of_lt_of_le (by positivity) hlo) hhi hsk hk
  · intro h s _ hs hlo hhi
    exact late_rate N h s hs (lt_of_lt_of_le (by positivity) hlo) hhi
  · intro z h s k _ _ _ hhi hk _
    exact early_le_late z hhi hk

end Ternary

/-! ## Energy -/

open Finset
namespace Ternary

/-! The collision inequality uses ordered pairs throughout, including the
diagonal. The bound on positive shifts can be any rational-valued majorant. -/

private theorem energy_image {α β : Type} [DecidableEq α] [DecidableEq β]
    (D : Finset β) (F : β → α) :
    D.card ^ 2 ≤ (D.image F).card *
      (((D ×ˢ D).filter fun p => F p.1 = F p.2).card) := by
  let r (a : α) := (D.filter fun z => F z = a).card
  have hmem : ∀ z ∈ D, F z ∈ D.image F := fun z hz => mem_image_of_mem F hz
  have mass : ∑ a ∈ D.image F, r a = D.card := by
    simpa [r] using sum_fiberwise_of_maps_to hmem (fun _ => (1 : ℕ))
  have pairs : ∑ a ∈ D.image F, r a ^ 2 =
      ((D ×ˢ D).filter fun p => F p.1 = F p.2).card := by
    calc
      _ = ∑ z ∈ D, r (F z) := by
        simpa [sum_const, smul_eq_mul, pow_two, r] using
          sum_fiberwise_of_maps_to' hmem r
      _ = _ := by
        rw [card_filter, sum_product]
        apply sum_congr rfl
        intro z _
        dsimp [r]
        rw [card_filter]
        simp [eq_comm]
  have cs := sum_mul_sq_le_sq_mul_sq (D.image F) (fun _ => (1 : ℕ)) r
  simpa [mass, pairs] using cs

private def record (p : (ℕ × ℕ) × (ℕ × ℕ)) : (ℕ × (ℕ × ℕ)) × ℕ :=
  if p.1.1 ≤ p.2.1 then ((p.2.1 - p.1.1, p.1), 0)
  else ((p.1.1 - p.2.1, p.2), 1)

private def recover (p : (ℕ × (ℕ × ℕ)) × ℕ) : (ℕ × ℕ) × (ℕ × ℕ) :=
  let z := p.1.2
  let z' := (z.1 + p.1.1, z.2 + p.1.1)
  if p.2 = 0 then (z, z') else (z', z)

private theorem recover_record (x y x' y' : ℕ) (h : y + x' = y' + x) :
    recover (record ((x,y),(x',y'))) = ((x,y),(x',y')) := by
  by_cases hl : x ≤ x'
  · simp [record, recover, hl]
    omega
  · simp [record, recover, hl]
    omega

theorem image_bound {α : Type} [DecidableEq α] (M : ℕ) (f : ℕ → ℕ → α)
    (P : ℕ → ℕ → ℕ → ℚ)
    (hnonneg : ∀ h x y, 0 ≤ P h x y)
    (hlen : ∀ x y x' y', x < M → y < M → x' < M → y' < M →
      f x y = f x' y' → y + x' = y' + x)
    (hshift : ∀ h x y, 0 < h → x+h < M → y+h < M →
      f x y = f (x+h) (y+h) → 1 ≤ P h x y)
    (hsum : (∑ h ∈ Ico 1 M, ∑ x ∈ range M, ∑ y ∈ range M, P h x y)
        ≤ 2^20 * (M : ℚ)^2) :
    M^2 ≤ 2^22 * (box M f).card := by
  by_cases hM : M = 0
  · simp [hM]
  have hpos : 0 < M := Nat.pos_of_ne_zero hM
  let D := range M ×ˢ range M
  let F (z : ℕ × ℕ) := f z.1 z.2
  let C := (D ×ˢ D).filter fun p => F p.1 = F p.2
  let W (h : ℕ) (z : ℕ × ℕ) : ℚ := if h = 0 then 1 else P h z.1 z.2
  let J := (range M ×ˢ D).filter fun p => 1 ≤ W p.1 p.2
  have cardD : D.card = M ^ 2 := by simp [D, pow_two]
  have wbound : ∀ x y x' y', x < M → y < M → x' < M → y' < M → x ≤ x' →
      f x y = f x' y' → (x'-x,(x,y)) ∈ J := by
    intro x y x' y' hx hy hx' hy' hl heq
    have dist := hlen x y x' y' hx hy hx' hy' heq
    have hd : x' - x < M := by omega
    simp only [J, D, mem_filter, mem_product, mem_range, W]
    refine ⟨⟨hd,hx,hy⟩, ?_⟩
    split
    · exact le_rfl
    · apply hshift _ _ _ (by omega) (by omega) (by omega)
      rw [show x+(x'-x) = x' by omega, show y+(x'-x) = y' by omega]
      exact heq
  have dec : ∀ p ∈ C, recover (record p) = p := by
    rintro ⟨⟨x,y⟩,⟨x',y'⟩⟩ hp
    simp only [C, D, F, mem_filter, mem_product, mem_range] at hp
    obtain ⟨⟨⟨hx,hy⟩,hx',hy'⟩,heq⟩ := hp
    exact recover_record x y x' y' (hlen _ _ _ _ hx hy hx' hy' heq)
  have inj : C.card ≤ (J ×ˢ range 2).card := by
    apply card_le_card_of_injOn record
    · rintro ⟨⟨x,y⟩,⟨x',y'⟩⟩ hp
      change ((x,y),(x',y')) ∈ C at hp
      simp only [C, D, F, mem_filter, mem_product, mem_range] at hp
      obtain ⟨⟨⟨hx,hy⟩,hx',hy'⟩,heq⟩ := hp
      change record ((x,y),(x',y')) ∈ J ×ˢ range 2
      by_cases hl : x ≤ x'
      · simpa [record, hl] using wbound _ _ _ _ hx hy hx' hy' hl heq
      · simpa [record, hl] using wbound _ _ _ _ hx' hy' hx hy (by omega) heq.symm
    · intro p hp p' hp' h
      exact (dec p hp).symm.trans ((congrArg recover h).trans (dec p' hp'))
  have jbound : (J.card : ℚ) ≤ (1+2^20) * (M : ℚ)^2 := by
    calc
      _ ≤ ∑ p ∈ range M ×ˢ D, W p.1 p.2 := by
        unfold J
        rw [← sum_boole]
        apply sum_le_sum
        intro p _
        split
        · assumption
        · unfold W
          split
          · exact zero_le_one
          · exact hnonneg _ _ _
      _ = (M : ℚ)^2 + ∑ h ∈ Ico 1 M, ∑ x ∈ range M, ∑ y ∈ range M, P h x y := by
        rw [sum_product, ← sum_range_add_sum_Ico _ (show 1 ≤ M from hpos)]
        congr 1
        · simp [W, cardD]
        · apply sum_congr rfl
          intro h hh
          have hn : h ≠ 0 := Nat.ne_of_gt (mem_Ico.mp hh).1
          simp [W, hn, D, sum_product]
      _ ≤ _ := by linarith
  have cbound : C.card ≤ 2^22 * M^2 := by
    rw [card_product, card_range] at inj
    have hq : (J.card : ℚ) * 2 ≤ 2^22 * (M : ℚ)^2 := by
      nlinarith [sq_nonneg (M : ℚ)]
    exact inj.trans (by exact_mod_cast hq)
  have cs : D.card ^ 2 ≤ (box M f).card * C.card := energy_image D F
  rw [cardD, pow_two (M^2)] at cs
  apply Nat.le_of_mul_le_mul_right _ (show 0 < M^2 by positivity)
  calc
    _ ≤ _ := cs
    _ ≤ (box M f).card * (2^22 * M^2) := Nat.mul_le_mul_left _ cbound
    _ = _ := by ring

end Ternary

/-! ## Coding -/

/-!
Code the two coordinate increments in four letters. The count of either
distinguished letter telescopes at code boundaries. The third letter pads
each block to length four, so equality also determines the length.
-/

open Finset

namespace Ternary

private def step (F : ℕ → ℚ) (i : ℕ) : ℕ :=
  (⌊F (i+1)⌋ - ⌊F i⌋).toNat

private lemma step_spec {F : ℕ → ℚ} (h : slope F) (i : ℕ) :
    (step F i : ℤ) = ⌊F (i+1)⌋ - ⌊F i⌋ ∧ step F i ≤ 2 := by
  obtain ⟨h₀, h₂⟩ := h i
  have hle : ⌊F i⌋ ≤ ⌊F (i+1)⌋ := Int.floor_mono (sub_nonneg.mp h₀)
  have hhi : ⌊F (i+1)⌋ ≤ ⌊F i⌋ + 2 := by
    apply Int.floor_le_iff.mpr
    push_cast
    linarith [Int.lt_floor_add_one (F i)]
  unfold step
  omega

private def letter (v w r : ℕ) : Fin 3 :=
  if r < v then 0 else if r < v+w then 1 else 2

private def encode (F G : ℕ → ℚ) : Word :=
  fun n => letter (step F (n/4)) (step G (n/4)) (n%4)

private lemma four_count (v w : ℕ) (hv : v ≤ 2) (hw : w ≤ 2) :
    (∑ r ∈ range 4, if letter v w r = 0 then 1 else 0) = v ∧
    (∑ r ∈ range 4, if letter v w r = 1 then 1 else 0) = w := by
  have complete : ∀ a b : Fin 3,
      (∑ r ∈ range 4, if letter a b r = 0 then 1 else 0) = a.val ∧
      (∑ r ∈ range 4, if letter a b r = 1 then 1 else 0) = b.val := by
    decide
  exact complete ⟨v, by omega⟩ ⟨w, by omega⟩

private lemma block_count {F G : ℕ → ℚ} (hf : slope F) (hg : slope G) (i : ℕ) :
    (∑ r ∈ range 4, if encode F G (4*i+r) = 0 then 1 else 0) = step F i ∧
    (∑ r ∈ range 4, if encode F G (4*i+r) = 1 then 1 else 0) = step G i := by
  have h (r : ℕ) (hr : r ∈ range 4) :
      encode F G (4*i+r) = letter (step F i) (step G i) r := by
    have hr' := mem_range.mp hr
    simp [encode, Nat.mul_add_div (by decide : 4 > 0),
      Nat.div_eq_of_lt hr', Nat.mod_eq_of_lt hr']
  obtain ⟨hv, hw⟩ := four_count _ _ (step_spec hf i).2 (step_spec hg i).2
  constructor
  · refine Eq.trans (sum_congr rfl ?_) hv
    intro r hr
    rw [h r hr]
  · refine Eq.trans (sum_congr rfl ?_) hw
    intro r hr
    rw [h r hr]

private lemma coordinate_count {F : ℕ → ℚ} (hf : slope F)
    (w : Word) (b : Fin 3)
    (hblock : ∀ i, (∑ r ∈ range 4, if w (4*i+r) = b then 1 else 0) = step F i)
    {a c : ℕ} (hac : a < c) :
    (parikh w (4*a) (4*c) b : ℤ) = ⌊F c⌋ - ⌊F a⌋ := by
  let f : ℕ → ℕ := fun n => if w n = b then 1 else 0
  have hprefix (i : ℕ) :
      ((∑ n ∈ range (4*i), f n : ℕ) : ℤ) = ⌊F i⌋ - ⌊F 0⌋ := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [Nat.mul_succ, sum_range_add, Nat.cast_add, ih]
      have hi : (∑ r ∈ range 4, f (4*i+r)) = step F i := hblock i
      rw [hi, (step_spec hf i).1]
      omega
  have split := sum_range_add_sum_Ico f (by omega : 4*a ≤ 4*c)
  have split' : (∑ n ∈ range (4*a), f n) + parikh w (4*a) (4*c) b =
      ∑ n ∈ range (4*c), f n := by
    unfold parikh
    rw [card_filter]
    exact split
  have ha := hprefix a
  have hc := hprefix c
  omega

private lemma length_count (w : Word) (a c : ℕ) :
    c - a = ∑ b, parikh w a c b := by
  rw [← Nat.card_Ico]
  exact card_eq_sum_card_fiberwise (f := w) (t := univ) (by intro i _; exact mem_univ _)

private lemma near_of_count {F : ℕ → ℚ} (hf : slope F)
    (w : Word) (b : Fin 3)
    (hblock : ∀ i, (∑ r ∈ range 4, if w (4*i+r) = b then 1 else 0) = step F i)
    {a c h : ℕ} (hac : a < c)
    (heq : parikh w (4*a) (4*c) = parikh w (4*(a+h)) (4*(c+h))) :
    near F a c h := by
  have h₁ := coordinate_count hf w b hblock hac
  have h₂ := coordinate_count hf w b hblock (Nat.add_lt_add_right hac h)
  rw [heq, h₂] at h₁
  have h₃ := congrArg (Int.cast : ℤ → ℚ) h₁
  push_cast at h₃
  unfold near
  rw [abs_le]
  constructor <;> linarith only [h₃, Int.floor_le (F a), Int.lt_floor_add_one (F a),
    Int.floor_le (F c), Int.lt_floor_add_one (F c),
    Int.floor_le (F (a+h)), Int.lt_floor_add_one (F (a+h)),
    Int.floor_le (F (c+h)), Int.lt_floor_add_one (F (c+h))]

theorem code_exists (F G : ℕ → ℚ) (hf : slope F) (hg : slope G) :
    ∃ w : Word,
    (∀ a c a' c' : ℕ, a < c → a' < c' →
      parikh w (4*a) (4*c) = parikh w (4*a') (4*c') → c + a' = c' + a) ∧
    (∀ a c h : ℕ, a < c →
      parikh w (4*a) (4*c) = parikh w (4*(a+h)) (4*(c+h)) →
      near F a c h ∧ near G a c h) := by
  refine ⟨encode F G, ?_, ?_⟩
  · intro a c a' c' hac hac' heq
    have h := length_count (encode F G) (4*a) (4*c)
    rw [heq, ← length_count (encode F G) (4*a') (4*c')] at h
    omega
  · intro a c h hac heq
    exact ⟨near_of_count hf _ 0 (fun i => (block_count hf hg i).1) hac heq,
      near_of_count hg _ 1 (fun i => (block_count hf hg i).2) hac heq⟩

end Ternary

/-! ## Window -/

open Finset
namespace Ternary

/-- Extract a word whose every finite prefix recurs arbitrarily far in the
    sequence of words.  At step i we keep an infinite fiber of the i-th letter. -/
private theorem window_diagonal (u : ℕ → Word) :
    ∃ w : Word, ∀ m b : ℕ, ∃ N : ℕ, b ≤ N ∧ ∀ i < m, u N i = w i := by
  classical
  let Subs := {s : Set ℕ // s.Infinite}
  have split (i : ℕ) (s : Subs) :
      ∃ c : Fin 3, {N : ℕ | N ∈ s.val ∧ u N i = c}.Infinite := by
    by_contra h
    apply s.property
    have hf (c : Fin 3) : {N : ℕ | N ∈ s.val ∧ u N i = c}.Finite := by
      by_contra hn
      exact h ⟨c, hn⟩
    apply (Set.finite_iUnion hf).subset
    intro N hN
    exact Set.mem_iUnion.mpr ⟨u N i, hN, rfl⟩
  let letter (i : ℕ) (s : Subs) := Classical.choose (split i s)
  let keep (i : ℕ) (s : Subs) : Subs :=
    ⟨{N | N ∈ s.val ∧ u N i = letter i s}, Classical.choose_spec (split i s)⟩
  let S : ℕ → Subs := Nat.rec (motive := fun _ => Subs) ⟨Set.univ, Set.infinite_univ⟩ keep
  let w : Word := fun i => letter i (S i)
  have agree (m N : ℕ) (hN : N ∈ (S m).val) : ∀ i < m, u N i = w i := by
    induction m with
    | zero => intro i hi; omega
    | succ m ih =>
      change N ∈ (S m).val ∧ u N m = w m at hN
      intro i hi
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hl|he
      · exact ih hN.1 i hl
      · subst i
        exact hN.2
  refine ⟨w, ?_⟩
  intro m b
  obtain ⟨N, hN, hb⟩ := (S m).property.exists_gt b
  exact ⟨N, hb.le, agree m N hN⟩

private theorem window_eq (w v : Word) (a n : ℕ)
    (h : ∀ i < a + n, w i = v i) : vectors w a n = vectors v a n := by
  unfold vectors
  apply image_congr
  intro z hz
  have hb := (mem_Icc.mp (mem_product.mp (mem_filter.mp hz).1).2).2
  change parikh w z.1 z.2 = parikh v z.1 z.2
  funext c
  unfold parikh
  apply congrArg Finset.card
  apply filter_congr
  intro i hi
  rw [h i ((mem_Ico.mp hi).2.trans_le hb)]

private theorem window_scale (n : ℕ) (hn : 128 ≤ n) :
    ∃ k : ℕ, k ≤ n ∧ 128 * 16^k ≤ n ∧ n < 2048 * 16^k := by
  let P (k : ℕ) := 128 * 16^k ≤ n
  let k := Nat.findGreatest P n
  have hk : k ≤ n := Nat.findGreatest_le n
  have hl : P k := Nat.findGreatest_spec (m := 0) (Nat.zero_le _) (by simpa [P] using hn)
  refine ⟨k, hk, hl, ?_⟩
  have hnxt : ¬ P (k+1) := by
    by_cases hb : k+1 ≤ n
    · exact Nat.findGreatest_is_greatest (Nat.lt_succ_self k) hb
    · have hp : k+1 < 16^(k+1) := Nat.lt_pow_self (by decide)
      unfold P
      omega
  unfold P at hnxt
  rw [pow_succ] at hnxt
  omega

private theorem window_contains (w : Word) (a n k : ℕ) (h : 128 * 16^k ≤ n) :
    ∃ q : ℕ, box (16^k) (band w k q) ⊆ vectors w a n := by
  let D := 64 * 16^k
  let q := a / D + 1
  have hd : 0 < D := by unfold D; positivity
  have hlo : a < q * D := by
    rw [Nat.mul_comm]
    exact Nat.lt_mul_div_succ a hd
  have hhi : q * D ≤ a + D := by
    unfold q
    rw [Nat.add_mul, Nat.one_mul]
    exact Nat.add_le_add_right (Nat.div_mul_le_self a D) D
  have he : q * D = 4 * (q * 16^(k+1)) := by
    unfold D
    rw [pow_succ]
    ring
  rw [he] at hlo hhi
  unfold D at hhi
  refine ⟨q, ?_⟩
  intro v hv
  obtain ⟨⟨x,y⟩, hxy, rfl⟩ := mem_image.mp hv
  have hx : x < 16^k := mem_range.mp (mem_product.mp hxy).1
  have hy : y < 16^k := mem_range.mp (mem_product.mp hxy).2
  let l := 4 * (q * 16^(k+1) + x)
  let r := 4 * (q * 16^(k+1) + 8 * 16^k + y)
  refine mem_image.mpr ⟨(l,r), mem_filter.mpr ⟨mem_product.mpr ⟨mem_Icc.mpr ?_,
    mem_Icc.mpr ?_⟩, ?_⟩, rfl⟩ <;> dsimp [l, r] <;> omega

theorem window_bound
    (h : ∀ N : ℕ, ∃ w : Word, ∀ k : ℕ, k ≤ N → ∀ q : ℕ,
      (16^k)^2 ≤ 2^22 * (box (16^k) (band w k q)).card) :
    ∃ w : Word, ∀ a n : ℕ, n^2 ≤ 2^44 * (vectors w a n).card := by
  let u (N : ℕ) := Classical.choose (h N)
  obtain ⟨w, hw⟩ := window_diagonal u
  refine ⟨w, ?_⟩
  intro a n
  by_cases hn : 128 ≤ n
  · obtain ⟨k, hk, hlo, hhi⟩ := window_scale n hn
    obtain ⟨N, hN, hagree⟩ := hw (a+n) n
    rw [← window_eq (u N) w a n hagree]
    obtain ⟨q, hsub⟩ := window_contains (u N) a n k hlo
    have hbox : (16^k)^2 ≤ 2^22 * (box (16^k) (band (u N) k q)).card :=
      Classical.choose_spec (h N) k (hk.trans hN) q
    calc
      n^2 ≤ (2048 * 16^k)^2 := Nat.pow_le_pow_left hhi.le 2
      _ = 2^22 * (16^k)^2 := by rw [mul_pow]; rfl
      _ ≤ 2^22 * (2^22 * (vectors (u N) a n).card) :=
        Nat.mul_le_mul_left _ (hbox.trans (Nat.mul_le_mul_left _ (card_le_card hsub)))
      _ = 2^44 * (vectors (u N) a n).card := by rw [← Nat.mul_assoc]; rfl
  · by_cases hz : n = 0
    · simp [hz]
    · have hpos : 0 < (vectors w a n).card := by
        refine card_pos.mpr ⟨parikh w a (a+1), mem_image.mpr ⟨(a,a+1), ?_, rfl⟩⟩
        simp only [mem_filter, mem_product, mem_Icc]
        omega
      have hs := Nat.pow_le_pow_left (Nat.le_of_not_gt hn) 2
      omega
end Ternary

/-! ## Projection -/

open Finset
open scoped BigOperators

namespace Ternary

variable {N : ℕ}

/-- Two intervals inside one aligned block have identical upper-digit
contributions, hence only the low digits remain in their contrast. -/
lemma aligned_contrast (z : Seed N) {p x y h : ℕ} (q : ℕ)
    (hp : p ≤ Levels N) (hx : x+h ≤ 16^p) (hy : y+h ≤ 16^p) :
    contrast z (Levels N) (q*16^p + x) (q*16^p + y) h =
      contrast z p x y h := by
  rw [← contrast_periodic z p x y h q q]
  unfold contrast
  refine (sum_subset (range_mono hp) ?_).symm
  intro j _ hj
  have hj' : p ≤ j := le_of_not_gt (fun h => hj (mem_range.mpr h))
  unfold piece
  apply sum_eq_zero
  intro i hi
  have hi' := mem_range.mp hi
  rw [Nat.add_assoc, Nat.add_assoc (q*16^p) y,
    digit_high hj' q (show x+i < 16^p by omega),
    digit_high hj' q (show y+i < 16^p by omega), sub_self]

lemma aligned_hit (z : Seed N) {k x y h : ℕ} (q : ℕ)
    (hk : k ≤ N) (hx : x+h < 16^k) (hy : y+h < 16^k)
    (hne : near (signal z) (q*16^(k+1)+x) (q*16^(k+1)+8*16^k+y) h) :
    hit (contrast z (k+1) x (8*16^k+y) h) 2 = 1 := by
  have hp : k+1 ≤ Levels N := by unfold Levels; omega
  have hx' : x+h ≤ 16^(k+1) := by rw [pow_succ]; omega
  have hy' : 8*16^k+y+h ≤ 16^(k+1) := by rw [pow_succ]; omega
  rw [near, signal_diff, Nat.add_assoc (q*16^(k+1)) (8*16^k) y,
    aligned_contrast z q hp hx' hy'] at hne
  exact if_pos hne

private lemma denormalize (z : Pair N) (h k : ℕ) :
    (∑ x ∈ range (16^k), ∑ y ∈ range (16^k), testX z h k x y) =
      early z h k * ((16^k:ℕ) : ℚ)^2 := by
  unfold early
  simp_rw [← card_mul_expect, card_range, ← mul_expect]
  ring

private lemma count_sum (z : Pair N) (k : ℕ)
    (hs : (∑ h ∈ Ico 1 (16^k), early z h k) ≤ 2^20) :
    (∑ h ∈ Ico 1 (16^k), ∑ x ∈ range (16^k), ∑ y ∈ range (16^k), testX z h k x y)
      ≤ 2^20 * ((16^k:ℕ) : ℚ)^2 := by
  simp_rw [denormalize]
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right hs (sq_nonneg _)

theorem aligned_bound (N : ℕ) :
    ∃ w : Word, ∀ k : ℕ, k ≤ N → ∀ q : ℕ,
      (16^k)^2 ≤ 2^22 * (box (16^k) (band w k q)).card := by
  obtain ⟨z, hz⟩ := choose_pair N
  obtain ⟨w, hlen, hnear⟩ :=
    code_exists (signal z.1) (signal z.2) (signal_slope z.1) (signal_slope z.2)
  refine ⟨w, ?_⟩
  intro k hk q
  apply image_bound (16^k) (band w k q) (fun h x y => testX z h k x y)
  · intro h x y
    exact (passes_bounds _ _ _ _ _ _).1
  · intro x y x' y' hx hy hx' hy' heq
    specialize hlen (q*16^(k+1)+x) (q*16^(k+1)+8*16^k+y)
      (q*16^(k+1)+x') (q*16^(k+1)+8*16^k+y') (by omega) (by omega) heq
    omega
  · intro h x y _ hx hy heq
    unfold band at heq
    rw [← Nat.add_assoc (q*16^(k+1)) x h, ← Nat.add_assoc (q*16^(k+1)+8*16^k) y h] at heq
    obtain ⟨hx₁, hx₂⟩ := hnear (q*16^(k+1)+x) (q*16^(k+1)+8*16^k+y) h (by omega) heq
    rw [testX, passes, aligned_hit z.1 q hk hx hy hx₁,
      aligned_hit z.2 q hk hx hy hx₂, one_mul]
  · exact count_sum z k (hz k hk)

/-- The sharp three-letter case of quadratic abelian saturation.
Every window, regardless of position, contains at least n²/2⁴⁴
different Parikh vectors of nonempty factors. -/
theorem ternary_saturation :
    ∃ w : ℕ → Fin 3, ∀ a n : ℕ, n^2 ≤ 2^44 * (vectors w a n).card :=
  window_bound aligned_bound

end Ternary

/-! ## Verification -/

open Finset
namespace Abelian

/-- The interval and the offset descriptions of a letter count agree. -/
theorem counts_eq (w : ℕ → Fin 3) (x d : ℕ) :
    counts w x d = Ternary.parikh w x (x+d) := by
  funext c
  unfold counts Ternary.parikh
  apply card_bij (fun t _ => x+t)
  · intro t ht
    simp only [mem_filter, mem_range] at ht
    exact mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega,by omega⟩, ht.2⟩
  · intro a _ b _ hab
    omega
  · intro i hi
    simp only [mem_filter, mem_Ico] at hi
    refine ⟨i-x, mem_filter.mpr ⟨mem_range.mpr (by omega), ?_⟩, by omega⟩
    rw [show x+(i-x)=i by omega]
    exact hi.2

/-- The two descriptions list exactly the same vectors, including at n=0. -/
theorem formulations_eq (w : ℕ → Fin 3) (a n : ℕ) :
    distinctCounts w a n = Ternary.vectors w a n := by
  ext v
  constructor
  · intro hv
    obtain ⟨⟨i,d⟩, hp, rfl⟩ := mem_image.mp hv
    simp only [mem_filter, mem_product, mem_range, mem_Icc] at hp
    refine mem_image.mpr ⟨(a+i,a+i+d), ?_, (counts_eq w (a+i) d).symm⟩
    simp only [mem_filter, mem_product, mem_Icc]
    omega
  · intro hv
    obtain ⟨⟨x,y⟩, hp, rfl⟩ := mem_image.mp hv
    simp only [mem_filter, mem_product, mem_Icc] at hp
    refine mem_image.mpr ⟨(x-a,y-x), ?_, ?_⟩
    · simp only [mem_filter, mem_product, mem_range, mem_Icc]
      omega
    · dsimp
      rw [counts_eq, show a+(x-a)=x by omega, show x+(y-x)=y by omega]

theorem solved : Challenge := by
  obtain ⟨w, hw⟩ := Ternary.ternary_saturation
  refine ⟨w, fun a n => ?_⟩
  rw [formulations_eq]
  exact hw a n

end Abelian

#print Abelian.Challenge
#print Abelian.distinctCounts
#print Abelian.counts
#print axioms Abelian.solved
