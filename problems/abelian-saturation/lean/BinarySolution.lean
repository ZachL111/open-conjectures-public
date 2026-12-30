import BinaryChallenge
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace BinarySaturation
open Finset

theorem ones_add (w : Word) (a l t : ℕ) :
    ones w a (l+t) = ones w a l + ones w (a+l) t := by
  simp only [ones, sum_range_add, Nat.add_assoc]

@[simp] theorem ones_zero (w : Word) (a : ℕ) : ones w a 0 = 0 := by simp [ones]

@[simp] theorem ones_one (w : Word) (a : ℕ) : ones w a 1 = (w a).val := by simp [ones]

theorem ones_le (w : Word) (a l : ℕ) : ones w a l ≤ l := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [ones_add, ones_one]
    have := (w (a+l)).isLt
    omega

theorem values_iff (w : Word) (a n t r : ℕ) :
    r ∈ values w a n t ↔ ∃ i, i + t ≤ n ∧ ones w (a+i) t = r := by
  simp only [values, mem_image, mem_range]
  exact exists_congr fun i => and_congr (by omega) Iff.rfl

theorem values_nonempty (w : Word) {a n t : ℕ} (ht : t ≤ n) :
    (values w a n t).Nonempty := by
  exact ⟨ones w a t, (values_iff ..).mpr ⟨0, by omega, by simp⟩⟩

theorem member_count (w : Word) {a n s t : ℕ} (hs : a ≤ s) (ht : s+t ≤ a+n) :
    ones w s t ∈ values w a n t := by
  exact (values_iff ..).mpr ⟨s-a, by omega, by rw [Nat.add_sub_of_le hs]⟩


theorem score_ge_length (w : Word) (a n : ℕ) : n ≤ score w a n := by
  calc
    n = ∑ _ ∈ range n, 1 := by simp
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      exact card_pos.mpr (values_nonempty w (mem_range.mp hi))

theorem stride (w : Word) (a t : ℕ) :
    ones w a t ≤ ones w (a+1) t + 1 ∧ ones w (a+1) t ≤ ones w a t + 1 := by
  have h : ones w a (t+1) = ones w a (1+t) := by rw [add_comm t]
  rw [ones_add, ones_add w a 1, ones_one, ones_one] at h
  have h0 := (w a).isLt
  have h1 := (w (a+t)).isLt
  omega

theorem no_gaps {w : Word} {a n t u v : ℕ}
    (hu : u ∈ values w a n t) (hv : v ∈ values w a n t) :
    Icc u v ⊆ values w a n t := by
  intro r hr
  obtain ⟨hur, hrv⟩ := mem_Icc.mp hr
  obtain ⟨i,hi,rfl⟩ := (values_iff ..).mp hu
  obtain ⟨j,hj,rfl⟩ := (values_iff ..).mp hv
  by_contra h
  have neq (l : ℕ) (hl : l+t ≤ n) : ones w (a+l) t ≠ r :=
    fun he => h ((values_iff ..).mpr ⟨l,hl,he⟩)
  have same (l : ℕ) (hl : l+t ≤ n) :
      ones w (a+l) t < r ↔ ones w a t < r := by
    induction l with
    | zero => simp
    | succ l ih =>
      have hn := neq l (by omega)
      have hn' := neq (l+1) hl
      have hs := stride w (a+l) t
      rw [add_assoc] at hs
      specialize ih (by omega)
      omega
  have hi' := same i hi
  have hj' := same j hj
  have ni := neq i hi
  omega

theorem count_span {w : Word} {a n t u v : ℕ}
    (hu : u ∈ values w a n t) (hv : v ∈ values w a n t) :
    (v : ℝ) + 1 - u ≤ ((values w a n t).card : ℝ) := by
  have h := card_le_card (no_gaps hu hv)
  rw [Nat.card_Icc] at h
  rw [sub_le_iff_le_add]
  exact_mod_cast (show v + 1 ≤ (values w a n t).card + u by omega)

theorem count_bound {w : Word} {a n t : ℕ} (ht : t ≤ n) {C : ℝ}
    (h : ∀ u ∈ values w a n t, ∀ v ∈ values w a n t, (v : ℝ) + 1 - u ≤ C) :
    ((values w a n t).card : ℝ) ≤ C := by
  let T := values w a n t
  have he : T.Nonempty := values_nonempty w ht
  have hsub : T ⊆ Icc (T.min' he) (T.max' he) := by
    intro v hv
    exact mem_Icc.mpr ⟨T.min'_le _ hv, T.le_max' _ hv⟩
  have hb := card_le_card hsub
  rw [Nat.card_Icc] at hb
  have hm := T.min'_le _ (T.max'_mem he)
  apply le_trans _ (h _ (T.min'_mem he) _ (T.max'_mem he))
  rw [le_sub_iff_add_le]
  exact_mod_cast (show T.card + T.min' he ≤ T.max' he + 1 by omega)

theorem score_sum (w : Word) (a n : ℕ) :
    (score w a n : ℝ) = ∑ i ∈ range n, ((values w a n (i+1)).card : ℝ) := by
  simp [score]


theorem score_subsum (w : Word) (a n H : ℕ) (hH : H < n) :
    (∑ i ∈ range (H+1), ((values w a n i).card : ℝ)) ≤ (score w a n : ℝ) := by
  rw [score_sum]
  let g (i : ℕ) := ((values w a n i).card : ℝ)
  have hzero : g 0 ≤ g (H+1) := by
    have hle : values w a n 0 ⊆ {0} := by
      intro v hv
      obtain ⟨i,_,rfl⟩ := (values_iff ..).mp hv
      simp
    have hc := card_le_card hle
    rw [card_singleton] at hc
    have hh : 0 < (values w a n (H+1)).card := card_pos.mpr (values_nonempty w hH)
    dsimp [g]
    exact_mod_cast (show (values w a n 0).card ≤ (values w a n (H+1)).card by omega)
  calc
    _ ≤ ∑ i ∈ range (H+1), g (i+1) := by
      change (∑ i ∈ range (H+1), g i) ≤ _
      rw [sum_range_succ' g, sum_range_succ]
      exact add_le_add_right hzero _
    _ ≤ _ := by
      refine sum_le_sum_of_subset_of_nonneg (range_mono hH) ?_
      intro i _ _
      positivity


theorem score_from_halves (w : Word) {a n H s : ℕ} {b : ℝ}
    (hH : H < n) (hs : a ≤ s) (hs' : s+2*H ≤ a+n) (hb : 0 ≤ b)
    (hwt : (H:ℝ)*b ≤ (ones w s H : ℝ) - ones w (s+H) H + 2) :
    (H:ℝ)^2 * b / 2 ≤ (score w a n : ℝ) := by
  let g (i : ℕ) := ((values w a n i).card : ℝ)
  have ht : ∀ t ∈ range (H+1), (H:ℝ)*b ≤ g t + g (H-t) := by
    intro t hit
    have hle := mem_range.mp hit
    have h1 := count_span (member_count w (a:=a) (n:=n) (s:=s+H) (t:=t)
      (by omega) (by omega)) (member_count w hs (by omega))
    have h2 := count_span (member_count w (a:=a) (n:=n) (s:=s+H+t) (t:=H-t)
      (by omega) (by omega)) (member_count w (s:=s+t) (by omega) (by omega))
    have split (i : ℕ) : (ones w i H : ℝ) = ones w i t + (ones w (i+t) (H-t) : ℝ) := by
      rw [← Nat.cast_add, ← ones_add, Nat.add_sub_of_le (by omega : t ≤ H)]
    rw [split s,split (s+H)] at hwt
    dsimp [g]
    linarith only [h1,h2,hwt]
  have hsum := sum_le_sum ht
  rw [sum_const, card_range, nsmul_eq_mul, sum_add_distrib] at hsum
  have hrev := sum_range_reflect g (H+1)
  rw [Nat.add_sub_cancel] at hrev
  rw [hrev, Nat.cast_add, Nat.cast_one] at hsum
  have haux : ∑ i ∈ range (H+1), g i ≤ (score w a n : ℝ) := score_subsum w a n H hH
  nlinarith only [hsum,haux,mul_nonneg (Nat.cast_nonneg H : (0:ℝ) ≤ H) hb]

end BinarySaturation

namespace BinarySaturation
open Finset
noncomputable section

private theorem max_exists (w : Word) (l : ℕ) :
    ∃ a : ℕ, ∀ s : ℕ, ones w s l ≤ ones w a l := by
  classical
  let P (x : ℕ) := ∃ a, ones w a l = x
  obtain ⟨a,ha⟩ : P (Nat.findGreatest P l) :=
    Nat.findGreatest_spec (ones_le w 0 l) (show P _ from ⟨0,rfl⟩)
  refine ⟨a,fun s => ?_⟩
  rw [ha]
  exact Nat.le_findGreatest (ones_le w s l) (show P _ from ⟨s,rfl⟩)

def start (w : Word) (k : ℕ) := Classical.choose (max_exists w (2^k))

def density (w : Word) (k : ℕ) : ℝ :=
  (ones w (start w k) (2^k) : ℝ) / (2:ℝ)^k

theorem density_eq (w : Word) (k : ℕ) :
    (ones w (start w k) (2^k) : ℝ) = 2^k * density w k := by
  unfold density
  field_simp

theorem density_bound (w : Word) (k s : ℕ) :
    (ones w s (2^k) : ℝ) ≤ 2^k * density w k := by
  rw [← density_eq]
  exact_mod_cast (show ones w s (2^k) ≤ ones w (start w k) (2^k) from
    Classical.choose_spec (max_exists w (2^k)) s)

theorem density_nonneg (w : Word) (k : ℕ) : 0 ≤ density w k := by
  unfold density
  positivity

theorem density_step (w : Word) (k : ℕ) : density w (k+1) ≤ density w k := by
  apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < 2^(k+1))
  rw [← density_eq, pow_succ, mul_two, ones_add, Nat.cast_add, pow_succ, mul_two, add_mul]
  exact add_le_add (density_bound ..) (density_bound ..)

def err (w : Word) : ℕ → ℝ
  | 0 => 0
  | k+1 => err w k / 2 + (density w k - density w (k+1))

theorem err_nonneg (w : Word) (k : ℕ) : 0 ≤ err w k := by
  induction k with
  | zero => simp [err]
  | succ k ih => rw [err]; linarith [density_step w k]

theorem err_sum (w : Word) : Summable (err w) := by
  have telescope (n : ℕ) :
      (∑ i ∈ range n, err w i) / 2 + err w n + density w n = density w 0 := by
    induction n with
    | zero => simp [err]
    | succ k ih => rw [sum_range_succ, err]; linarith only [ih]
  apply summable_of_sum_range_le (c:=2*density w 0) (err_nonneg w)
  intro n
  linarith [telescope n,err_nonneg w n,density_nonneg w n]


theorem err_bound (w : Word) (k a t : ℕ) (ht : t ≤ 2^k) :
    (ones w a t : ℝ) ≤ t * density w k + 2^k * err w k := by
  induction k generalizing a t with
  | zero =>
    rw [pow_zero] at ht
    rcases Nat.eq_zero_or_pos t with rfl | hp
    · simp [err]
    · have eq : t = 2^(0:ℕ) := by simp; omega
      rw [eq, Nat.cast_pow, Nat.cast_ofNat, err, mul_zero, add_zero]
      exact density_bound w 0 a
  | succ k ih =>
    have pre : (ones w a t : ℝ) ≤ t * density w k + 2^k * err w k := by
      by_cases hl : t ≤ 2^k
      · exact ih a t hl
      have hs : t - 2^k ≤ 2^k := by rw [pow_succ] at ht; omega
      have hsplit (i : ℕ) (hi : i ≤ t) :
          (ones w a t : ℝ) = ones w a i + (ones w (a+i) (t-i) : ℝ) := by
        rw [← Nat.cast_add, ← ones_add, Nat.add_sub_of_le hi]
      rw [hsplit _ (le_of_not_ge hl)]
      have hb := ih (a+2^k) _ hs
      rw [Nat.cast_sub (le_of_not_ge hl), Nat.cast_pow, Nat.cast_ofNat] at hb
      linarith only [hb, density_bound w k a]
    have hr : (t:ℝ) ≤ 2^(k+1) := by exact_mod_cast ht
    have hd := mul_le_mul_of_nonneg_right hr (sub_nonneg.mpr (density_step w k))
    rw [err, pow_succ]
    rw [pow_succ] at hd
    linarith only [pre,hd]

theorem err_complement (w : Word) (k i t : ℕ) (hi : i+t ≤ 2^k) :
    t * density w k - 2 * 2^k * err w k ≤ (ones w (start w k+i) t : ℝ) := by
  have hd := density_eq w k
  let s := start w k
  have hlen : (2:ℕ)^k = (i+t) + (2^k - (i+t)) := (Nat.add_sub_of_le hi).symm
  have split :
      (ones w s (2^k) : ℝ) = ones w s i + (ones w (s+i) t : ℝ) +
      ones w (s+(i+t)) (2^k-(i+t)) := by
    rw [← Nat.cast_add, ← Nat.cast_add, ← ones_add, ← ones_add, ← hlen]
  rw [split] at hd
  have pre := err_bound w k s i (by omega)
  have post := err_bound w k (s+(i+t)) (2^k-(i+t)) (by omega)
  rw [Nat.cast_sub hi, Nat.cast_pow, Nat.cast_ofNat, Nat.cast_add] at post
  change _ ≤ (ones w (s+i) t : ℝ)
  linarith only [pre,post,hd]

theorem score_upper (w : Word) (k : ℕ) :
    (score w (start w k) (2^k) : ℝ) ≤ 2^k * (1 + 3 * 2^k * err w k) := by
  rw [score_sum]
  calc
    _ ≤ ∑ _ ∈ range (2^k), (1 + 3 * 2^k * err w k) := by
      apply sum_le_sum
      intro t ht
      apply count_bound (mem_range.mp ht)
      intro u hu v hv
      obtain ⟨i, hi, rfl⟩ := (values_iff ..).mp hu
      obtain ⟨j, _, rfl⟩ := (values_iff ..).mp hv
      linarith only [err_complement w k i (t+1) hi,
        err_bound w k (start w k+j) (t+1) (mem_range.mp ht)]
    _ = _ := by simp [nsmul_eq_mul]; ring


theorem necessary {f : ℕ → ℝ} (hf : ∀ n, 0 ≤ f n) (ha : Attains f) :
    Summable (rate f) := by
  obtain ⟨w,c,hc,hf'⟩ := ha
  have hgeo := summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have hs := (hgeo.add ((err_sum w).mul_left 3)).div_const c
  refine Summable.of_nonneg_of_le ?_ ?_ hs
  · intro k
    exact div_nonneg (hf _) (sq_nonneg _)
  intro k
  have h := (hf' (start w k) (2^k) (by positivity)).trans (score_upper w k)
  change f (2^k) / ((2:ℝ)^k)^2 ≤ ((1/2)^k + 3*err w k) / c
  rw [div_pow, one_pow]
  have hp : (0:ℝ) < 2^k := by positivity
  field_simp
  linarith only [h]

end
end BinarySaturation

namespace BinarySaturation
open Finset
noncomputable section

def digitWeight (b : ℕ → ℝ) (i k : ℕ) : ℝ := if i.testBit k then 0 else b k

def raw (b : ℕ → ℝ) (i : ℕ) := ∑' k, digitWeight b i k

theorem digit_summable {b : ℕ → ℝ} (hs : Summable b) (hb : ∀ k, 0 ≤ b k) (i : ℕ) :
    Summable (digitWeight b i) := by
  refine Summable.of_nonneg_of_le ?_ ?_ hs
  · intro k
    unfold digitWeight
    split <;> simp [hb]
  intro k
  unfold digitWeight
  split <;> simp [hb]

theorem raw_bounds {b : ℕ → ℝ} (hs : Summable b) (hb : ∀ k, 0 ≤ b k) (i : ℕ) :
    0 ≤ raw b i ∧ raw b i ≤ ∑' k, b k := by
  constructor
  · apply tsum_nonneg
    intro k
    unfold digitWeight
    split <;> simp [hb]
  · refine (digit_summable hs hb i).tsum_le_tsum ?_ hs
    intro k
    unfold digitWeight
    split <;> simp [hb]

theorem matching_bits (j q i : ℕ) (hi : i < 2^j) :
    ∀ k, (2^(j+1)*q+i+2^j).testBit k =
      if k = j then true else (2^(j+1)*q+i).testBit k := by
  intro k
  rw [add_assoc, Nat.testBit_two_pow_mul_add q (by rw [pow_succ]; omega : i+2^j < 2^(j+1)),
    Nat.testBit_two_pow_mul_add q (by rw [pow_succ]; omega : i < 2^(j+1))]
  by_cases hk : k < j+1
  · rw [if_pos hk, if_pos hk, add_comm i]
    by_cases he : k = j
    · subst k
      simp [Nat.testBit_two_pow_add_eq, Nat.testBit_lt_two_pow hi]
    · rw [if_neg he,Nat.testBit_two_pow_add_gt (by omega : k < j)]
  · rw [if_neg hk,if_neg hk,if_neg (by omega : k ≠ j)]


theorem raw_diff {b : ℕ → ℝ} (hs : Summable b) (hb : ∀ k, 0 ≤ b k)
    (j q i : ℕ) (hi : i < 2^j) :
    raw b (2^(j+1)*q+i) - raw b (2^(j+1)*q+i+2^j) = b j := by
  have hj : (2^(j+1)*q+i).testBit j = false := by
    rw [Nat.testBit_two_pow_mul_add q (by rw [pow_succ]; omega : i < 2^(j+1))]
    exact (if_pos (Nat.lt_succ_self _)).trans (Nat.testBit_lt_two_pow hi)
  unfold raw
  rw [← (digit_summable hs hb _).tsum_sub (digit_summable hs hb _)]
  rw [tsum_eq_single j]
  · simp [digitWeight, matching_bits j q i hi, hj]
  · intro k hne
    simp [digitWeight, matching_bits j q i hi, hne]

def acc (u : ℕ → ℝ) (n : ℕ) := ∑ i ∈ range n, u i

theorem acc_step (u : ℕ → ℝ) (n : ℕ) :
    acc u (n+1) = acc u n + u n := sum_range_succ u n

theorem acc_nonneg {u : ℕ → ℝ} (hu : ∀ i, 0 ≤ u i ∧ u i ≤ 1) (n : ℕ) :
    0 ≤ acc u n := sum_nonneg (fun i _ => (hu i).1)

def encode (u : ℕ → ℝ) (hu : ∀ i, 0 ≤ u i ∧ u i ≤ 1) : Word :=
  fun i => ⟨⌊acc u (i+1)⌋₊ - ⌊acc u i⌋₊, by
    have he := Nat.floor_mono (add_le_add_right (hu i).2 (acc u i))
    rw [Nat.floor_add_one (acc_nonneg hu i)] at he
    rw [acc_step]
    omega⟩


theorem encode_telescope (u : ℕ → ℝ) (hu : ∀ i, 0 ≤ u i ∧ u i ≤ 1) (s t : ℕ) :
    ones (encode u hu) s t + ⌊acc u s⌋₊ = ⌊acc u (s+t)⌋₊ := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [ones_add, ones_one]
    have hmono : acc u (s+t) ≤ acc u (s+t+1) := by
      rw [acc_step]
      exact le_add_of_nonneg_right (hu _).1
    have hh := Nat.floor_mono hmono
    simp only [encode, ← add_assoc]
    omega

theorem rounding (u : ℕ → ℝ) (hu : ∀ i, 0 ≤ u i ∧ u i ≤ 1) (s t : ℕ) :
    |(ones (encode u hu) s t : ℝ) - ∑ i ∈ range t, u (s+i)| ≤ 1 := by
  have h := congrArg (fun x : ℕ => (x:ℝ)) (encode_telescope u hu s t)
  simp only [Nat.cast_add] at h
  have hs := Nat.floor_le (acc_nonneg hu s)
  have ht := Nat.floor_le (acc_nonneg hu (s+t))
  have hs' := Nat.lt_floor_add_one (acc u s)
  have ht' := Nat.lt_floor_add_one (acc u (s+t))
  have ht0 : acc u (s+t) = acc u s + ∑ i ∈ range t, u (s+i) :=
    sum_range_add u s t
  rw [abs_le]
  constructor <;> linarith only [h,hs,ht,hs',ht',ht0]


/-- A single comparison between adjacent full blocks supplies a lower bound
throughout a window at every nearby length. -/
theorem blocks {b : ℕ → ℝ} {A : ℝ} (hA : 0 < A) (hs : Summable b)
    (hb : ∀ j, 0 ≤ b j) {u : ℕ → ℝ} (hu : ∀ i, 0 ≤ u i ∧ u i ≤ 1)
    (he : ∀ i, u i = raw b i / A) {a n j : ℕ} (hn : 4 * 2^j ≤ n) :
    (2^j:ℝ)^2 * (b j / A) / 2 ≤ score (encode u hu) a n := by
  let H : ℕ := 2^j
  let q := a / 2^(j+1) + 1
  let s := 2^(j+1) * q
  have hpos : 0 < H := by unfold H; positivity
  have hh : a ≤ s ∧ s + 2 * H ≤ a+n := by
    have hr := Nat.div_add_mod a (2^(j+1))
    have hlt := Nat.mod_lt a (by positivity : 0 < 2^(j+1))
    unfold s q H
    rw [Nat.mul_add, Nat.mul_one]
    rw [pow_succ] at hr hlt ⊢
    omega
  have hsum : (∑ i ∈ range H, u (s+i)) - (∑ i ∈ range H, u (s+H+i)) =
      (H:ℝ) * (b j / A) := by
    rw [← sum_sub_distrib]
    calc
      _ = ∑ _ ∈ range H, (b j / A) := by
        refine sum_congr rfl ?_
        intro i hi
        rw [he, he, ← sub_div, add_right_comm s H i, raw_diff hs hb j q i (mem_range.mp hi)]
      _ = _ := by rw [sum_const,card_range,nsmul_eq_mul]
  have hp := (abs_le.mp (rounding u hu s H)).1
  have hm := (abs_le.mp (rounding u hu (s+H) H)).2
  have hN : H < n := by change 4*H ≤ n at hn; omega
  have hscore := score_from_halves (encode u hu) hN hh.1 hh.2 (div_nonneg (hb j) hA.le)
    (by linarith only [hp,hm,hsum])
  simpa [H] using hscore

theorem sufficient {f : ℕ → ℝ} (hf : ∀ n, 0 ≤ f n) (hmono : Monotone f)
    (hs : Summable (rate f)) : Attains f := by
  let b (j : ℕ) := rate f (j+3)
  let A : ℝ := 1 + ∑' k, rate f k
  have hr (j : ℕ) : 0 ≤ rate f j := div_nonneg (hf _) (sq_nonneg _)
  have hb (j : ℕ) : 0 ≤ b j := hr (j+3)
  have hsb : Summable b := (summable_nat_add_iff 3).mpr hs
  have hA : 0 < A := add_pos_of_pos_of_nonneg zero_lt_one (tsum_nonneg hr)
  have hsum : (∑' k, b k) ≤ A := by
    unfold A b
    have he := hs.sum_add_tsum_nat_add 3
    have hnn : 0 ≤ ∑ k ∈ range 3, rate f k := sum_nonneg (fun k _ => hr k)
    linarith only [he,hnn]
  let u (i : ℕ) := raw b i / A
  have hu (i : ℕ) : 0 ≤ u i ∧ u i ≤ 1 := by
    obtain ⟨h0,h1⟩ := raw_bounds hsb hb i
    exact ⟨div_nonneg h0 hA.le, (div_le_one hA).mpr (h1.trans hsum)⟩
  refine ⟨encode u hu,1/(128*A), by positivity, ?_⟩
  intro a n hn
  by_cases hsmall : n < 4
  · have hf4 := hs.le_tsum 2 (fun j _ => hr j)
    norm_num [rate] at hf4
    change f 4 / 16 ≤ ∑' k, rate f k at hf4
    have hfn := hmono (show n ≤ 4 by omega)
    have hlo : (1:ℝ) ≤ score (encode u hu) a n := by
      exact_mod_cast (show 1 ≤ score (encode u hu) a n from hn.trans_le (score_ge_length ..))
    apply le_trans _ hlo
    rw [one_div, inv_mul_le_iff₀ (by positivity)]
    unfold A
    linarith [show 0 ≤ ∑' k, rate f k from tsum_nonneg hr]
  · let j := Nat.log 2 (n / 4)
    have hlow : 2^j ≤ n / 4 := Nat.pow_log_le_self 2 (by omega)
    have hhigh : n/4 < 2^(j+1) := Nat.lt_pow_succ_log_self (by decide : 1 < 2) (n/4)
    rw [pow_succ] at hhigh
    have hle : n ≤ 2^(j+3) := by rw [pow_add]; omega
    apply le_trans _ (blocks hA hsb hb hu (fun _ => rfl) (a:=a) (j:=j) (by omega : 4*2^j ≤ n))
    calc
      _ ≤ 1 / (128*A) * f (2^(j+3)) := mul_le_mul_of_nonneg_left (hmono hle) (by positivity)
      _ = _ := by
        unfold b rate
        rw [pow_add (2:ℝ)]
        field_simp
        ring

end
end BinarySaturation

namespace BinarySaturation

theorem exact_criterion : ExactCriterion :=
  fun _ hm hf => ⟨necessary hf, sufficient hf hm⟩

theorem no_quadratic : ¬ Attains (fun n => (n:ℝ)^2) := by
  intro ha
  have h := necessary (fun n => sq_nonneg (n:ℝ)) ha
  have he : rate (fun n => (n:ℝ)^2) = (fun _ => (1:ℝ)) := by
    funext k
    dsimp only [rate]
    rw [Nat.cast_pow, Nat.cast_ofNat]
    exact div_self (by positivity)
  rw [he] at h
  have h' := h.tendsto_atTop_zero
  exact one_ne_zero (tendsto_nhds_unique tendsto_const_nhds h')

end BinarySaturation
#print axioms BinarySaturation.exact_criterion
#print axioms BinarySaturation.no_quadratic
