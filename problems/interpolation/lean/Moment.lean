import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/-!
# The two-point reciprocal moment criterion

The final theorem is `Moment.criterion`. It takes as input the signed
reciprocals normalized by the distance between a pair of critical points,
the two zero-sum identities and the two cardinal-square bounds. It needs
one node beyond the second critical point besides the endpoint. No
differentiation, interval checker or external certificate is used below.

The ten Bernstein expansions are direct polynomial identities. The
logarithmic estimates use exact rational powers and the established
bounds for exp 1.
-/

namespace Moment
noncomputable section

def f (x : ℝ) := -x - Real.log (1-x)
def A (w : ℝ) := (9+13*w)/20
def H (y : ℝ) := 299/100-7*y/3
def M (x y : ℝ) := 1+x^2+2*y^2
def N (x y : ℝ) := x^3-1-2*y^3
def F (x y : ℝ) := 2*(x^2+2*(1+x^2)*y^2+y^4)
def L (x y : ℝ) := F x y / M x y
def P (x y : ℝ) := N x y / M x y
def C (a t l p : ℝ) := (2-t/a)*l+(1-t/a)*p^2-(2*a+t)*p-a^2-2*a*t

/- B, U and k contain factors of a, aM, or both to clear denominators. -/
def B (x y a : ℝ) := (2*a-y)*F x y-a^2*(a+2*y)*M x y
def U (x y a : ℝ) := B x y a-(a-y)*M x y
def k (y a : ℝ) := a*(2*a+y)-2*(a-y)

theorem M_pos (x y : ℝ) : 0 < M x y := by unfold M; positivity
theorem L_nonneg (x y : ℝ) : 0 ≤ L x y := by unfold L F M; positivity
theorem H_gt {y : ℝ} (hy : y ≤ 7/10) : 1 < H y := by unfold H; linarith
theorem A_ge {w : ℝ} (hw : w ≤ 1) : w ≤ A w := by unfold A; linarith

end
end Moment

namespace Moment

theorem diagLow {y : ℝ} (hlo : 0 < y) (hhi : y ≤ 5/12) :
    0 < B (5/12) y y := by
  have he : B (5/12) y y =
      (288/25) * y^1 * (5/12-y)^4 +
      (1152/25) * y^2 * (5/12-y)^3 +
      (1897/25) * y^3 * (5/12-y)^2 +
      (298/5) * y^4 * (5/12-y)^1 +
      (357/25) * y^5 := by
    unfold B F M
    ring
  rw [he]
  have yh := sub_nonneg.mpr hhi
  positivity

theorem diagMid {y : ℝ} (hlo : 5/12 < y) (hhi : y ≤ 7/10) :
    0 < B y y y := by
  have he : B y y y =
      (8203125/83521) * (7/10-y)^5 +
      (55406250/83521) * (y-5/12)^1 * (7/10-y)^4 +
      (145395000/83521) * (y-5/12)^2 * (7/10-y)^3 +
      (183481200/83521) * (y-5/12)^3 * (7/10-y)^2 +
      (109544400/83521) * (y-5/12)^4 * (7/10-y)^1 +
      (24004512/83521) * (y-5/12)^5 := by
    unfold B F M
    ring
  rw [he]
  have yl := sub_pos.mpr hlo
  have yh := sub_nonneg.mpr hhi
  positivity

theorem diagOne {y : ℝ} (hlo : 0 < y) (hhi : y ≤ 7/10) :
    0 < U 1 y y := by
  have he : U 1 y y =
      (20000/2401) * y^1 * (7/10-y)^4 +
      (80000/2401) * y^2 * (7/10-y)^3 +
      (129800/2401) * y^3 * (7/10-y)^2 +
      (99600/2401) * y^4 * (7/10-y)^1 +
      (20196/2401) * y^5 := by
    unfold U B F M
    ring
  rw [he]
  have yh := sub_nonneg.mpr hhi
  positivity

theorem diagLeft {y : ℝ} (hlo : 0 < y) (hhi : y ≤ 3/7) :
    0 < U (H y) y y - k y y * N (H y) y := by
  have he : U (H y) y y - k y y * N (H y) y =
      (214651801/405000) * y^1 * (3/7-y)^4 +
      (21191398529/27000000) * y^2 * (3/7-y)^3 +
      (25120275761/81000000) * y^3 * (3/7-y)^2 +
      (303945187/27000000) * y^4 * (3/7-y)^1 +
      (125395187/81000000) * y^5 := by
    unfold U B F M H k N
    ring
  rw [he]
  have yh := sub_nonneg.mpr hhi
  positivity

theorem diagRight {y : ℝ} (hlo : 3/7 < y) (hhi : y ≤ 7/10) :
    0 < U (H y) y y - k y y * N (H y) y := by
  have he : U (H y) y y - k y y * N (H y) y =
      (376185561/24760990) * (7/10-y)^5 +
      (3349236289/61902475) * (y-3/7)^1 * (7/10-y)^4 +
      (8683482360427/7428297000) * (y-3/7)^2 * (7/10-y)^3 +
      (79494629108783/22284891000) * (y-3/7)^3 * (7/10-y)^2 +
      (78808326205483/22284891000) * (y-3/7)^4 * (7/10-y)^1 +
      (25512186708841/22284891000) * (y-3/7)^5 := by
    unfold U B F M H k N
    ring
  rw [he]
  have yl := sub_pos.mpr hlo
  have yh := sub_nonneg.mpr hhi
  positivity

theorem gapLow {y : ℝ} (hlo : 0 < y) (hhi : y ≤ 5/12) :
    0 < B (5/12) y (A y) := by
  have he : B (5/12) y (A y) =
      (6393573/390625) * (5/12-y)^5 +
      (16921413/312500) * y^1 * (5/12-y)^4 +
      (100712187/1250000) * y^2 * (5/12-y)^3 +
      (71822363/1000000) * y^3 * (5/12-y)^2 +
      (81645073/2500000) * y^4 * (5/12-y)^1 +
      (49629777/25000000) * y^5 := by
    unfold B F M A
    ring
  rw [he]
  have yh := sub_nonneg.mpr hhi
  positivity

theorem gapMid {y : ℝ} (hlo : 5/12 < y) (hhi : y ≤ 7/10) :
    0 < B y y (A y) := by
  have he : B y y (A y) =
      (1240744425/90870848) * (7/10-y)^5 +
      (9752960655/45435424) * (y-5/12)^1 * (7/10-y)^4 +
      (8349778845/11358856) * (y-5/12)^2 * (7/10-y)^3 +
      (28467018027/28397140) * (y-5/12)^3 * (7/10-y)^2 +
      (82234319877/141985700) * (y-5/12)^4 * (7/10-y)^1 +
      (38776971159/354964250) * (y-5/12)^5 := by
    unfold B F M A
    ring
  rw [he]
  have yl := sub_pos.mpr hlo
  have yh := sub_nonneg.mpr hhi
  positivity

theorem gapOne {y : ℝ} (hlo : 0 < y) (hhi : y ≤ 7/10) :
    0 < U 1 y (A y) := by
  have he : U 1 y (A y) =
      (71775/16807) * (7/10-y)^5 +
      (675785/33614) * y^1 * (7/10-y)^4 +
      (763033/16807) * y^2 * (7/10-y)^3 +
      (9541463/168070) * y^3 * (7/10-y)^2 +
      (228613517/6722800) * y^4 * (7/10-y)^1 +
      (347008471/67228000) * y^5 := by
    unfold U B F M A
    ring
  rw [he]
  have yh := sub_nonneg.mpr hhi
  positivity

theorem gapLeft {y : ℝ} (hlo : 0 < y) (hhi : y ≤ 1/2) :
    0 < U (H y) y (A y) - k y (A y) * N (H y) y := by
  have he : U (H y) y (A y) - k y (A y) * N (H y) y =
      (9380055357/12500000) * (1/2-y)^5 +
      (50862002703/25000000) * y^1 * (1/2-y)^4 +
      (278747925181/150000000) * y^2 * (1/2-y)^3 +
      (119360049757/180000000) * y^3 * (1/2-y)^2 +
      (49957333643/675000000) * y^4 * (1/2-y)^1 +
      (1777104907/300000000) * y^5 := by
    unfold U B F M A H k N
    ring
  rw [he]
  have yh := sub_nonneg.mpr hhi
  positivity

theorem gapRight {y : ℝ} (hlo : 1/2 < y) (hhi : y ≤ 7/10) :
    0 < U (H y) y (A y) - k y (A y) * N (H y) y := by
  have he : U (H y) y (A y) - k y (A y) * N (H y) y =
      (1777104907/3072000) * (7/10-y)^5 +
      (160129376561/138240000) * (y-1/2)^1 * (7/10-y)^4 +
      (1904096444629/345600000) * (y-1/2)^2 * (7/10-y)^3 +
      (1587118040617/115200000) * (y-1/2)^3 * (7/10-y)^2 +
      (1778919743791/138240000) * (y-1/2)^4 * (7/10-y)^1 +
      (2793648487381/691200000) * (y-1/2)^5 := by
    unfold U B F M A H k N
    ring
  rw [he]
  have yl := sub_pos.mpr hlo
  have yh := sub_nonneg.mpr hhi
  positivity

end Moment

namespace Moment

theorem L_mono {x X : ℝ} (hx : 0 ≤ x) (hX : x ≤ X) (y : ℝ) :
    L x y ≤ L X y := by
  unfold L
  rw [div_le_div_iff₀ (M_pos _ _) (M_pos _ _)]
  have hh := sub_nonneg.mpr (show x^2 ≤ X^2 by gcongr)
  have hp : 0 ≤ (X^2-x^2)*(2+4*y^2+6*y^4) := by positivity
  unfold F M
  linarith only [hp]

theorem L_low {x y : ℝ} (hx : 5/12 ≤ x) : 50/169 ≤ L x y := by
  apply le_trans _ (L_mono (by norm_num) hx y)
  unfold L
  rw [le_div_iff₀ (M_pos _ _)]
  unfold F M
  linarith [sq_nonneg y, sq_nonneg (y^2)]

theorem L_mid {x y : ℝ} (hy : 0 ≤ y) (hy1 : y ≤ 1) (hx : y ≤ x) :
    3*y^2 ≤ L x y := by
  apply le_trans _ (L_mono hy hx y)
  unfold L
  rw [le_div_iff₀ (M_pos _ _)]
  unfold F M
  nlinarith only [mul_nonneg (sq_nonneg y)
    (sub_nonneg.mpr (show y^2 ≤ 1 by nlinarith))]

def EndChecks (y a : ℝ) : Prop :=
  (y ≤ 5/12 → 0 < B (5/12) y a) ∧
  (5/12 < y → 0 < B y y a) ∧
  0 < U 1 y a ∧
  0 < U (H y) y a - k y a * N (H y) y

theorem check_diag {y : ℝ} (hy : 0 < y) (hy1 : y ≤ 7/10) :
    EndChecks y y := by
  refine ⟨diagLow hy, fun h => diagMid h hy1, diagOne hy hy1, ?_⟩
  rcases le_or_gt y (3/7) with h|h
  · exact diagLeft hy h
  · exact diagRight h hy1

theorem check_gap {y : ℝ} (hy : 0 < y) (hy1 : y ≤ 7/10) :
    EndChecks y (A y) := by
  refine ⟨gapLow hy, fun h => gapMid h hy1, gapOne hy hy1, ?_⟩
  rcases le_or_gt y (1/2) with h|h
  · exact gapLeft hy h
  · exact gapRight h hy1

private theorem U_mono {x X y a : ℝ} (hy : 0 < y) (ha : y ≤ a)
    (hx : 0 ≤ x) (hX : x ≤ X) : U x y a / M x y ≤ U X y a / M X y := by
  have ha' : 0 ≤ 2*a-y := by linarith
  have h := mul_le_mul_of_nonneg_left (L_mono hx hX y) ha'
  unfold U B
  unfold L at h
  have hm := M_pos x y
  have hm' := M_pos X y
  field_simp at h ⊢
  linarith only [h]

private theorem B_mono {x X y a : ℝ} (hy : 0 < y) (ha : y ≤ a)
    (hx : 0 ≤ x) (hX : x ≤ X) (h : 0 < B x y a) : 0 < B X y a := by
  have hz := U_mono hy ha hx hX
  rw [div_le_div_iff₀ (M_pos _ _) (M_pos _ _)] at hz
  unfold U at hz
  exact pos_of_mul_pos_left
    (show 0 < B X y a * M x y by linarith only [hz, mul_pos h (M_pos X y)])
    (M_pos _ _).le

/-- The cubic in x is concave when viewed as a function of x². -/
private theorem cubic {x y a : ℝ} (hy : 0 < y) (hy1 : y ≤ 7/10)
    (hx : 1 ≤ x) (hX : x ≤ H y) (h : EndChecks y a) (hk : 0 < k y a) :
    0 < U x y a - k y a * N x y := by
  let Z := fun z => U z y a - k y a * N z y
  have h1 : 0 < Z 1 := by
    have hN : N 1 y < 0 := by unfold N; nlinarith [show 0 < y^3 by positivity]
    exact sub_pos.mpr ((mul_neg_of_pos_of_neg hk hN).trans h.2.2.1)
  have h2 : 0 < Z (H y) := h.2.2.2
  have hH := H_gt hy1
  have hH0 := lt_trans (by norm_num : (0:ℝ)<1) hH
  have hx0 := lt_of_lt_of_le (by norm_num : (0:ℝ)<1) hx
  have h3 : 0 ≤ H y^2-x^2 := sub_nonneg.mpr (by gcongr)
  have h4 : 0 ≤ x^2-1 := by nlinarith
  have h5 : 0 < H y^2-1 := by nlinarith
  have h6 : 0 < (H y^2-x^2)*Z 1+(x^2-1)*Z (H y) := by
    rcases hx.eq_or_lt with he|he
    · rw [← he]; nlinarith only [mul_pos h5 h1]
    · have h4' : 0 < x^2-1 := by nlinarith
      exact add_pos_of_nonneg_of_pos (mul_nonneg h3 h1.le) (mul_pos h4' h2)
  have h7 : 0 ≤ k y a*(H y-1)*(x-1)*(H y-x)*(H y*x+H y+x) := by
    have := sub_nonneg.mpr hX
    have := sub_nonneg.mpr hx
    have := sub_pos.mpr hH
    positivity
  have he : (H y^2-1)*Z x =
      (H y^2-x^2)*Z 1+(x^2-1)*Z (H y)+
        k y a*(H y-1)*(x-1)*(H y-x)*(H y*x+H y+x) := by
    unfold Z U B M F N
    ring
  exact pos_of_mul_pos_right (he.symm ▸ add_pos_of_pos_of_nonneg h6 h7) h5.le

theorem last {x y a s : ℝ} (hy : 0 < y) (hy1 : y ≤ 7/10)
    (hx : 5/12 ≤ x) (hyx : y ≤ x) (hX : x ≤ H y)
    (ha : y ≤ a) (hs : 0 ≤ s) (hs1 : s ≤ max 0 (P x y))
    (h : EndChecks y a) : 0 < C a y (L x y) s := by
  have ha0 := hy.trans_le ha
  have hm := M_pos x y
  have hx0 := hy.trans_le hyx
  have he : a * M x y * C a y (L x y) s =
      B x y a + ((a-y)*s^2-a*(2*a+y)*s)*M x y := by
    unfold C L B
    field_simp
    ring
  apply pos_of_mul_pos_right _ (mul_pos ha0 hm).le
  rw [he]
  rcases le_total x 1 with hx' | hx'
  · have hp : P x y ≤ 0 := by
      unfold P
      apply div_nonpos_of_nonpos_of_nonneg _ hm.le
      unfold N
      linarith only [show x^3 ≤ (1:ℝ)^3 by gcongr, show 0 < y^3 by positivity]
    have hs0 := le_antisymm (hs1.trans (max_le le_rfl hp)) hs
    rw [hs0]
    have hB : 0 < B x y a := by
      rcases le_or_gt y (5/12) with hz|hz
      · exact B_mono hy ha (by norm_num) hx (h.1 hz)
      · exact B_mono hy ha hy.le hyx (h.2.1 hz)
    simpa using hB
  · have hu : 0 < U x y a := by
      have hU := U_mono hy ha (by norm_num) hx'
      exact pos_of_mul_pos_left
        (show 0 < U x y a * M 1 y by
          rw [div_le_div_iff₀ (M_pos _ _) (M_pos _ _)] at hU
          exact (mul_pos h.2.2.1 hm).trans_le hU) (M_pos _ _).le
    have hl : 0 < U x y a - k y a*s*M x y := by
      rcases le_or_gt (k y a) 0 with hk|hk
      · exact sub_pos.mpr ((mul_nonpos_of_nonpos_of_nonneg
          (mul_nonpos_of_nonpos_of_nonneg hk hs) hm.le).trans_lt hu)
      rcases le_or_gt (P x y) 0 with hp|hp
      · have hs0 := le_antisymm (hs1.trans (max_le le_rfl hp)) hs
        simpa [hs0] using hu
      rw [max_eq_right hp.le] at hs1
      have hsM := (le_div_iff₀ hm).mp hs1
      linarith only [cubic hy hy1 hx' hX h hk, mul_le_mul_of_nonneg_left hsM hk.le]
    unfold U k at hl
    linarith only [hl, mul_nonneg (mul_nonneg (sub_nonneg.mpr ha)
      (sq_nonneg (s-1))) hm.le]

end Moment

namespace Moment

/- A secant calculation replaces differentiation along W ↦ (A(W),2Y-W). -/
private theorem advance {w t y l s : ℝ} (hy : 0 < y) (ht : 0 < t)
    (hw : y ≤ w) (hw1 : w ≤ 1) (hyt : w + t = 2*y)
    (hl : 50/169 ≤ l) (hl' : 3*y^2 ≤ l) :
    C (A y) y l s ≤ C (A w) t l s := by
  let u := A y
  let v := A w
  have hu : 0 < u := hy.trans_le (A_ge (hw.trans hw1))
  have hv : 0 < v := (hy.trans_le hw).trans_le (A_ge hw1)
  have huv : u ≤ v := by unfold u v A; linarith
  have hu' : u ≤ 11/10 := by unfold u A; linarith
  have hbase :
      0 ≤ l+s^2 - 3/10*u*s + 7/10*u^2 - 13/10*u*y := by
    have hu2 : u^2 ≤ (11/10:ℝ)^2 := by gcongr
    linarith only [hl, hl', hu2, sq_nonneg (s-3*u/20), sq_nonneg (u-13*y/14)]
  have ht' : t ≤ y := by linarith
  have hl0 : 0 ≤ l := by linarith
  have hrest :
      0 ≤ (l+s^2)*(1+(13/20)*t/v) - 3/10*u*s +
          7/20*u*(v+u) - 13/20*u*(t+y) := by
    have hp : 0 ≤ (l+s^2)*((13/20)*t/v) := by positivity
    linarith only [hbase, hp, mul_nonneg hu.le (sub_nonneg.mpr huv),
      mul_nonneg hu.le (sub_nonneg.mpr ht')]
  have he :
      u * (C v t l s - C u y l s) = (w-y) *
        ((l+s^2)*(1+(13/20)*t/v) - 3/10*u*s +
          7/20*u*(v+u) - 13/20*u*(t+y)) := by
    have he' : t = 2*y-w := by linarith
    rw [he']
    unfold C
    field_simp
    unfold u v A
    ring
  have hh : 0 ≤ u * (C v t l s - C u y l s) := by
    rw [he]
    exact mul_nonneg (sub_nonneg.mpr hw) hrest
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right hh hu)

/-- Explicit positive remainder in interpolation between the two endpoints. -/
private theorem concave_C {t a u l s : ℝ} (ht : 0 < t) (hta : t ≤ a)
    (hau : a ≤ u) (hl : 0 ≤ l)
    (hleft : 0 < C t t l s) (hright : 0 < C u t l s) :
    0 < C a t l s := by
  rcases hta.eq_or_lt with h|h
  · exact h ▸ hleft
  have ha := ht.trans h
  have hu := ha.trans_le hau
  have htu := h.trans_le hau
  have he :
      (u-t)*C a t l s =
      (u-a)*C t t l s + (a-t)*C u t l s +
      (u-a)*(a-t)*(u-t)*(1+(l+s^2)/(a*u)) := by
    unfold C
    field_simp
    ring
  have h3 := sub_nonneg.mpr hau
  have h4 := sub_pos.mpr h
  have h5 := sub_pos.mpr htu
  have h6 : 0 < (u-t)*C a t l s := by
    rw [he]
    positivity
  exact pos_of_mul_pos_right h6 h5.le

theorem four_entries {x y w t a s : ℝ} (ht : 0 < t) (htw : t ≤ w)
    (hw1 : w ≤ 1) (hyt : w+t=2*y) (hy1 : y ≤ 7/10)
    (hx : 5/12 ≤ x) (hyx : y ≤ x) (hX : x ≤ H y)
    (hta : t ≤ a) (haw : a ≤ A w)
    (hs : 0 ≤ s) (hs1 : s ≤ max 0 (P x y)) :
    0 < C a t (L x y) s := by
  have hty : t ≤ y := by linarith
  have hy := ht.trans_le hty
  have hyw : y ≤ w := by linarith
  have hA := A_ge (hyw.trans hw1)
  apply concave_C ht hta haw (L_nonneg x y)
  · have hn := last hy hy1 hx hyx hX (le_refl y) hs hs1 (check_diag hy hy1)
    unfold C at hn ⊢
    rw [div_self ht.ne']
    rw [div_self hy.ne'] at hn
    linarith only [hn, mul_le_mul_of_nonneg_right hty hs, show t^2 ≤ y^2 by gcongr]
  · have hn := last hy hy1 hx hyx hX hA hs hs1 (check_gap hy hy1)
    exact hn.trans_le (advance hy ht hyw hw1 hyt (L_low hx)
      (L_mid hy.le (hyw.trans hw1) hyx))

end Moment

namespace Moment
noncomputable section
def m4 (x w t : ℝ) := 1+x^2+w^2+t^2
def l4 (x w t : ℝ) := m4 x w t - (1+x^4+w^4+t^4)/m4 x w t

theorem m4_pos (x w t : ℝ) : 0 < m4 x w t := by unfold m4; positivity

private theorem l4_save {x : ℝ} (hx : 0 ≤ x) (w t : ℝ) :
    l4 x w t + 3*x ≤ 2*m4 x w t := by
  have hm := m4_pos x w t
  have h1 : 0 ≤ (x-1)^2*(2*x^2+x+2) := by positivity
  have h2 : 0 ≤ 2*(1+x^2)-3*x := by nlinarith [sq_nonneg (x-3/4)]
  have h3 : 0 ≤ (w^2+t^2)*(2*(1+x^2)-3*x) := by positivity
  have h4 : 0 ≤ (w^2+t^2)^2+w^4+t^4 := by positivity
  unfold l4
  field_simp
  unfold m4
  linarith only [h1,h3,h4]

private theorem l4_merge {x w t y : ℝ} (hy : 0 ≤ y) (hy1 : y ≤ 7/10)
    (hxy : y ≤ x) (hyt : w+t = 2*y) :
    L x y ≤ l4 x w t := by
  let d := (w-y)^2
  have hd : 0 ≤ d := sq_nonneg _
  have h0 : y^4 ≤ (7/10:ℝ)^4 := by gcongr
  have h1 : 0 ≤ (1+x^2)*(x^2-y^2) :=
    mul_nonneg (by positivity) (sub_nonneg.mpr (by gcongr))
  have h2 : 0 ≤ 1+x^2+x^4-(1+x^2)*y^2-3*y^4 := by linarith only [h0,h1]
  have h3 := mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 4) hd) h2
  have h4 : 0 ≤ 2*d^2*M x y := mul_nonneg (by positivity) (M_pos _ _).le
  have ht : t = 2*y-w := by linarith
  rw [ht]
  have hm := M_pos x y
  have hm' := m4_pos x w (2*y-w)
  unfold L l4
  field_simp
  unfold F m4 M
  unfold d at h3 h4
  unfold M at h4
  linarith only [h3,h4]

private theorem lower_tail {x w t b y l : ℝ}
    (hy : 0 ≤ y) (hy1 : y ≤ 7/10) (hxy : y ≤ x)
    (hb : 0 ≤ b) (hyt : w+t = 2*y)
    (hl : (m4 x w t+b-l)*(m4 x w t+b) ≤ 1+x^4+w^4+t^4+b^2) :
    L x y + 3 * (x*b/(m4 x w t+b)) ≤ l := by
  have hx := hy.trans hxy
  have hm := m4_pos x w t
  have hmb := add_pos_of_pos_of_nonneg hm hb
  have hs := mul_le_mul_of_nonneg_right (l4_save hx w t) hb
  have he : l4 x w t * m4 x w t =
      m4 x w t ^ 2 - (1+x^4+w^4+t^4) := by
    unfold l4
    field_simp
  apply le_trans (add_le_add (l4_merge hy hy1 hxy hyt) (le_refl _))
  field_simp
  linarith only [he,hl,hs]

private theorem upper_tail {x w t b y p : ℝ} (hy : 0 ≤ y)
    (hb : 0 ≤ b) (hyt : w+t = 2*y)
    (hp : p*(m4 x w t+b) ≤ x^3-1-w^3-t^3+x*b) :
    p ≤ max 0 (P x y) + x*b/(m4 x w t+b) := by
  have hm := M_pos x y
  have hmb := add_pos_of_pos_of_nonneg (m4_pos x w t) hb
  have ht : t = 2*y-w := by linarith
  have hc : 2*y^3 ≤ w^3+t^3 := by
    rw [ht]
    nlinarith only [mul_nonneg hy (sq_nonneg (w-y))]
  have hd : M x y ≤ m4 x w t+b := by
    rw [ht]
    unfold M m4
    nlinarith only [hb, sq_nonneg (w-y)]
  have hN : N x y ≤ max 0 (P x y) * (m4 x w t+b) := by
    calc
      _ ≤ max 0 (P x y) * M x y := (div_le_iff₀ hm).mp (le_max_right 0 (P x y))
      _ ≤ _ := mul_le_mul_of_nonneg_left hd (le_max_left _ _)
  unfold N at hN
  field_simp
  linarith only [hp,hc,hN]

private theorem clip {a t L l s p d : ℝ}
    (ht : 0 < t) (hta : t ≤ a) (ha : a ≤ 1)
    (hd : 0 ≤ d) (h1 : L+3*d ≤ l) (h2 : p-s ≤ d) (h3 : s^2 ≤ p^2) :
    C a t L s ≤ C a t l p := by
  have ha0 := ht.trans_le hta
  have hn := sub_nonneg.mpr ((div_le_one ha0).mpr hta)
  have hl := show L ≤ l by linarith
  have h4 := mul_nonneg hn (sub_nonneg.mpr hl)
  have h5 := mul_nonneg hn (sub_nonneg.mpr h3)
  have h6 := mul_le_mul_of_nonneg_left h2 (show 0 ≤ 2*a+t by linarith)
  have h7 := mul_le_mul_of_nonneg_right (show 2*a+t ≤ 3 by linarith) hd
  unfold C
  linarith only [h1,h4,h5,h6,h7]

theorem affine_criterion {x w t y a b l p : ℝ}
    (ht : 0 < t) (htw : t ≤ w) (hw1 : w ≤ 1) (hb : 0 ≤ b)
    (hyt : w+t=2*y) (hy1 : y ≤ 7/10)
    (hx : 5/12 ≤ x) (hyx : y ≤ x) (hX : x ≤ H y)
    (hta : t ≤ a) (haw : a ≤ A w) (ha : a ≤ 1)
    (hl : (m4 x w t+b-l)*(m4 x w t+b) ≤ 1+x^4+w^4+t^4+b^2)
    (hp : p*(m4 x w t+b) ≤ x^3-1-w^3-t^3+x*b) :
    0 < C a t l p := by
  have hy : 0 ≤ y := by linarith
  have hx0 := hy.trans hyx
  have hm := m4_pos x w t
  let d := x*b/(m4 x w t+b)
  let s := min (max 0 p) (max 0 (P x y))
  have hd : 0 ≤ d := by unfold d; positivity
  have hs : 0 ≤ s := le_min (le_max_left _ _) (le_max_left _ _)
  have hs' : s ≤ max 0 (P x y) := min_le_right _ _
  have h2 : p-s ≤ d := by
    have h := upper_tail hy hb hyt hp
    have hle : p-d ≤ s := le_min ((sub_le_self p hd).trans (le_max_right _ _))
      (sub_le_iff_le_add.mpr h)
    linarith only [hle]
  have h3 : s^2 ≤ p^2 := by
    have h0 : s ≤ max 0 p := min_le_left _ _
    rcases le_total p 0 with h|h
    · rw [max_eq_left h] at h0
      rw [le_antisymm h0 hs]; simpa using sq_nonneg p
    · rw [max_eq_right h] at h0
      gcongr
  exact (four_entries ht htw hw1 hyt hy1 hx hyx hX hta haw hs hs').trans_le
    (clip ht hta ha hd (lower_tail hy hy1 hyx hb hyt hl) h2 h3)

end
end Moment

namespace Moment
open Real

private theorem log_upper {x : ℝ} (a b : ℕ) (hx : 0 < x)
    (h : x^b < (271828/100000:ℝ)^a) :
    (b:ℝ)*log x < a := by
  have he : (271828:ℝ)/100000 < exp 1 := by linarith [exp_one_gt_d9]
  have h1 : x^b < exp 1 ^ a := h.trans_le (by gcongr)
  have hh := log_lt_log (by positivity) h1
  rw [log_pow, log_pow, log_exp, mul_one] at hh
  exact hh

private theorem log_negative {x : ℝ} (a b : ℕ) (hx : 0 < x)
    (h : x^b * (271829/100000:ℝ)^a < 1) :
    (b:ℝ)*log x < -(a:ℝ) := by
  have he : exp 1 < (271829:ℝ)/100000 := by linarith [exp_one_lt_d9]
  have h1 : x^b * exp 1 ^ a < 1 := lt_of_le_of_lt (by gcongr) h
  have hh := log_lt_log (by positivity) h1
  rw [log_mul (by positivity) (by positivity), log_pow, log_pow, log_exp, log_one] at hh
  linarith

theorem cardinal_small {x y : ℝ} (hy : 0 ≤ y)
    (h : exp (2*x-2)+exp (2*y-2) ≤ 3/2) : x < 289/250 := by
  have eh : 135/1000 < exp (-2) := by
    have h1 : exp 2 = exp 1 ^ 2 := by
      rw [show (2:ℝ) = 1+1 by norm_num, exp_add, sq]
    rw [exp_neg, h1]
    have hh : exp 1 < (2719:ℝ)/1000 := by linarith [exp_one_lt_d9]
    rw [lt_inv_comm₀ (by norm_num) (by positivity)]
    have h2 : exp 1^2 ≤ (2719/1000:ℝ)^2 := by gcongr
    linarith
  have hu : (273:ℝ)/200 < exp (39/125) := by
    have hl := log_upper (x:=273/200) 39 125 (by norm_num) (by norm_num)
    norm_num at hl
    rw [← log_lt_log_iff (by norm_num) (exp_pos _), log_exp]
    linarith
  by_contra! h'
  have h1 := hu.trans_le (exp_le_exp.mpr (show (39:ℝ)/125 ≤ 2*x-2 by linarith))
  have h2 := eh.trans_le (exp_le_exp.mpr (show (-2:ℝ) ≤ 2*y-2 by linarith))
  linarith

theorem support {x : ℝ} (hx : x < 1) (u : ℝ) (hu : 0 < u) :
    1 - x - log u - (1-x)/u ≤ f x := by
  have h1 := sub_pos.mpr hx
  have h := log_le_sub_one_of_pos (div_pos h1 hu)
  rw [log_div h1.ne' hu.ne'] at h
  unfold f
  linarith

theorem f_pos {x : ℝ} (hx : x < 1) : 0 ≤ f x := by
  unfold f
  linarith [log_le_sub_one_of_pos (sub_pos.mpr hx)]

theorem ratio_small {x : ℝ} (hx : 0 < x) (h : f (-x) < 289/250) : x < 12/5 := by
  have hr := log_upper (x:=17/5) 16 13 (by norm_num) (by norm_num)
  norm_num at hr
  linarith only [h, hr, support (show -x < 1 by linarith) (17/5) (by norm_num)]

private theorem leftLog :
    log (212/125) + 2 * log (38/125) < -463/250 := by
  have h := log_negative (x:=(212/125)*(38/125)^2) 63 34
    (by norm_num) (by norm_num)
  rw [log_mul (by norm_num) (by norm_num), log_pow] at h
  norm_num at h
  linarith

private theorem rightLog :
    log (212/87) + 2 * log 2 < 41/18 := by
  have h := log_upper (x:=(212/87)*2^2) 41 18
    (by norm_num) (by norm_num)
  rw [log_mul (by norm_num) (by norm_num), log_pow] at h
  norm_num at h
  linarith

private theorem tangentLog : log 3 + 2*log (9/16) < -519/10000 := by
  have h := log_negative (x:=3*(9/16)^2) 4 77
    (by norm_num) (by norm_num)
  rw [log_mul (by norm_num) (by norm_num), log_pow] at h
  norm_num at h
  linarith

theorem ratio_bounds {x w t y : ℝ} (hx : 0 < x) (hw : 0 < w) (ht : 0 < t)
    (hw1 : w < 1) (ht1 : t < 1) (hyt : w+t=2*y)
    (hA : f (-x)+f w+f t < 289/250)
    (hE : f (-1/x)+f (-w/x)+f (-t/x) < 289/250) :
    5/12 ≤ x ∧ y ≤ 7/10 ∧ y ≤ x ∧ x ≤ H y := by
  have h1 : -1/x < 1 := by rw [div_lt_iff₀ hx]; linarith
  have hwx : -w/x < 1 := by rw [div_lt_iff₀ hx]; linarith
  have htx : -t/x < 1 := by rw [div_lt_iff₀ hx]; linarith
  have hnx : -x < 1 := by linarith
  have hr : 5/12 ≤ x := by
    have hh : f (-(1/x)) < 289/250 := by
      rw [← neg_div]
      linarith only [hE, f_pos hwx, f_pos htx]
    have h' := (div_lt_iff₀ hx).mp (ratio_small (by positivity) hh)
    linarith
  have hu : x ≤ H y := by
    unfold H
    linarith only [hyt,hA,tangentLog,support hnx 3 (by norm_num),
      support hw1 (9/16) (by norm_num),support ht1 (9/16) (by norm_num)]
  refine ⟨hr, ?_, ?_, hu⟩
  all_goals
    rcases le_total (87/125) x with h|h
    · have h' : y < 87/125 := by
        linarith only [h,hyt,hA,leftLog,support hnx (212/125) (by norm_num),
          support hw1 (38/125) (by norm_num),support ht1 (38/125) (by norm_num)]
      linarith only [h,h']
    · have h' : y < x := by
        by_contra! he
        have hu' : -w/x + -t/x ≤ -2 := by
          rw [← add_div, div_le_iff₀ hx]; linarith only [hyt,he]
        have hv : -1/x ≤ -125/87 := by rw [div_le_iff₀ hx]; linarith only [h]
        linarith only [hE,hu',hv,rightLog,support h1 (212/87) (by norm_num),
          support hwx 2 (by norm_num),support htx 2 (by norm_num)]
      linarith only [h,h']

theorem affine_gap {w a : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) (ha : a < 1)
    (hg : w < a → (a/w-1)/(1-a) ≤ 12/5) : a ≤ A w := by
  rcases le_or_gt a w with h|h
  · exact h.trans (A_ge hw1)
  have h1 := (div_le_iff₀ (sub_pos.mpr ha)).mp (hg h)
  have h2 : a ≤ 17*w/(5+12*w) := by
    rw [le_div_iff₀ (by positivity)]
    field_simp at h1
    linarith
  apply h2.trans
  rw [div_le_iff₀ (by positivity)]
  unfold A
  nlinarith [sq_nonneg (312*w-167)]

end Moment

namespace Moment
open Real

/-- Four-variable endgame, now with the elementary affine estimate. The
cardinal assumptions only retain the contributions of the distinguished four
coordinates. The tail has arbitrary size and is controlled by the last two
moment comparisons. -/
theorem elementary (x w t b a l p : ℝ)
    (hx : 0 < x) (ht : 0 < t) (htw : t ≤ w) (hw : w < 1) (hb : 0 ≤ b)
    (hta : t ≤ a) (ha : a < 1)
    (hgap : w < a → (a/w-1)/(1-a) ≤ 12/5)
    (hcard : exp (2*(f (-x)+f w+f t)-2) + exp (2*(f (-1/x)+f (-w/x)+f (-t/x))-2) ≤ 3/2)
    (hl : (m4 x w t+b-l)*(m4 x w t+b) ≤ 1+x^4+w^4+t^4+b^2)
    (hp : p*(m4 x w t+b) ≤ x^3-1-w^3-t^3+x*b) :
    0 < C a t l p := by
  have hw0 := ht.trans_le htw
  have ht1 := htw.trans_lt hw
  have h1 : -1/x < 1 := by rw [div_lt_iff₀ hx]; linarith
  have hwx : -w/x < 1 := by rw [div_lt_iff₀ hx]; linarith
  have htx : -t/x < 1 := by rw [div_lt_iff₀ hx]; linarith
  have hA := cardinal_small
    (add_nonneg (add_nonneg (f_pos h1) (f_pos hwx)) (f_pos htx)) hcard
  rw [add_comm] at hcard
  have hE := cardinal_small
    (add_nonneg (add_nonneg (f_pos (show -x < 1 by linarith)) (f_pos hw)) (f_pos ht1)) hcard
  have hyt : w+t = 2*((w+t)/2) := by ring
  obtain ⟨h0,hy,hyx,hX⟩ := ratio_bounds hx hw0 ht hw ht1 hyt hA hE
  exact affine_criterion ht htw hw.le hb hyt hy h0 hyx hX hta
    (affine_gap hw0 hw.le ha hgap) ha.le hl hp

end Moment

namespace Moment

open Real Finset
variable {ι : Type*} [DecidableEq ι]

/-- Cardinal coordinate at the stationary location, expressed in reciprocal
distances scaled by an arbitrary common positive factor. -/
noncomputable def cardAt (s : Finset ι) (u : ι → ℝ) (i : ι) :=
  (∏ j ∈ s.erase i, (1-u j/u i))⁻¹

noncomputable def cost (s : Finset ι) (u : ι → ℝ) (i : ι) :=
  ∑ j ∈ s.erase i, f (u j/u i)

theorem card_identity {s : Finset ι} {u : ι → ℝ} {i : ι}
    (h0 : ∑ j ∈ s, u j = 0) (hi : i ∈ s) (hu : u i ≠ 0)
    (hm : ∀ j ∈ s.erase i, u j/u i < 1) :
    cardAt s u i ^ 2 = exp (2*cost s u i-2) := by
  have hp : ∀ j ∈ s.erase i, 0 < 1-u j/u i := fun j hj => sub_pos.mpr (hm j hj)
  have hq : 0 < cardAt s u i := inv_pos.mpr (prod_pos hp)
  have hr : ∑ j ∈ s.erase i, u j = -u i := by
    linarith only [s.sum_erase_add u hi,h0]
  have hs : ∑ j ∈ s.erase i, u j/u i = -1 := by
    simp only [div_eq_mul_inv, ← sum_mul, hr, neg_mul, mul_inv_cancel₀ hu]
  apply Real.log_injOn_pos (show cardAt s u i^2 ∈ Set.Ioi 0 from pow_pos hq _)
    (show exp (2*cost s u i-2) ∈ Set.Ioi 0 from exp_pos _)
  rw [log_exp, log_pow]
  unfold cardAt cost f
  rw [log_inv, log_prod (fun j hj => (hp j hj).ne'), sum_sub_distrib,
    sum_neg_distrib, hs]
  norm_num
  ring

theorem cost_nonneg {s : Finset ι} {u : ι → ℝ} {i : ι}
    (hm : ∀ j ∈ s.erase i, u j/u i < 1) :
    0 ≤ cost s u i := sum_nonneg fun j hj => f_pos (hm j hj)

theorem two_cardinals {s : Finset ι} {u : ι → ℝ} {i j : ι}
    (h0 : ∑ z ∈ s, u z = 0)
    (hi : i ∈ s) (hj : j ∈ s.erase i)
    (hu : u i ≠ 0) (hv : u j ≠ 0)
    (h1 : ∀ z ∈ s.erase i, u z/u i < 1)
    (h2 : ∀ z ∈ s.erase j, u z/u j < 1)
    (hc : ∑ z ∈ s, cardAt s u z ^ 2 ≤ 3/2) :
    exp (2*cost s u i-2)+exp (2*cost s u j-2) ≤ 3/2 := by
  rw [← card_identity h0 hi hu h1,
    ← card_identity h0 (mem_of_mem_erase hj) hv h2]
  have hh := single_le_sum (f:=fun z => cardAt s u z ^ 2) (fun z _ => sq_nonneg _) hj
  linarith only [hh, s.sum_erase_add (fun z => cardAt s u z ^ 2) hi, hc]

/-- The ratio of the two closest distances on opposite sides is below 12/5. -/
theorem ratio_of_cardinals {s : Finset ι} {u : ι → ℝ} {i j : ι}
    (h0 : ∑ z ∈ s, u z = 0)
    (hi : i ∈ s) (hj : j ∈ s.erase i)
    (hu : 0 < u i) (hv : u j < 0)
    (h1 : ∀ z ∈ s.erase i, u z < u i)
    (h2 : ∀ z ∈ s.erase j, u j < u z)
    (hc : ∑ z ∈ s, cardAt s u z ^ 2 ≤ 3/2) :
    u i/(-u j) < 12/5 := by
  have hi' : i ∈ s.erase j := mem_erase.mpr ⟨(ne_of_mem_erase hj).symm,hi⟩
  have h1' : ∀ z ∈ s.erase i, u z/u i < 1 := by
    intro z hz
    rw [div_lt_iff₀ hu]; simpa using h1 z hz
  have h2' : ∀ z ∈ s.erase j, u z/u j < 1 := by
    intro z hz
    rw [div_lt_iff_of_neg hv]; simpa using h2 z hz
  have h := two_cardinals h0 hi hj hu.ne' hv.ne h1' h2' hc
  rw [add_comm] at h
  have h' := cardinal_small (cost_nonneg h1') h
  apply ratio_small (div_pos hu (neg_pos.mpr hv))
  rw [div_neg, neg_neg]
  exact lt_of_le_of_lt
    (single_le_sum (f:=fun z => f (u z/u j)) (fun z hz => f_pos (h2' z hz)) hi') h'

private theorem three_le {s : Finset ι} {g : ι → ℝ} {i j k : ι}
    (hg : ∀ z ∈ s, 0 ≤ g z)
    (hi : i ∈ s) (hj : j ∈ s.erase i) (hk : k ∈ (s.erase i).erase j) :
    g i + g j + g k ≤ ∑ z ∈ s, g z := by
  have h := single_le_sum (f:=g)
    (fun z hz => hg z (mem_of_mem_erase (mem_of_mem_erase hz))) hk
  linarith only [h,s.sum_erase_add g hi,(s.erase i).sum_erase_add g hj]

theorem four_cardinals {s : Finset ι} {u : ι → ℝ} {i j k l : ι}
    (h0 : ∑ z ∈ s, u z = 0)
    (hi : i ∈ s) (hj : j ∈ s.erase i)
    (hk : k ∈ (s.erase i).erase j) (hl : l ∈ ((s.erase i).erase j).erase k)
    (hu : 0 < u i) (hv : u j = -1)
    (h1 : ∀ z ∈ s.erase i, u z < u i)
    (h2 : ∀ z ∈ s.erase j, -1 < u z)
    (hc : ∑ z ∈ s, cardAt s u z ^ 2 ≤ 3/2) :
    exp (2*(f (-(u i))+f (-(u k))+f (-(u l)))-2) +
    exp (2*(f (-1/u i)+f (-(-(u k))/u i)+f (-(-(u l))/u i))-2) ≤ 3/2 := by
  have hi' : i ∈ s.erase j := mem_erase.mpr ⟨(ne_of_mem_erase hj).symm,hi⟩
  have h1' : ∀ z ∈ s.erase i, u z/u i < 1 := by
    intro z hz
    rw [div_lt_iff₀ hu]; simpa using h1 z hz
  have h2' : ∀ z ∈ s.erase j, u z/u j < 1 := by
    intro z hz
    rw [hv, div_lt_iff_of_neg (by norm_num : (-1:ℝ)<0)]
    simpa using h2 z hz
  have h := two_cardinals h0 hi hj hu.ne' (by rw [hv]; norm_num) h1' h2' hc
  have hp : f (-1/u i)+f (u k/u i)+f (u l/u i) ≤ cost s u i := by
    have hz := three_le (g:=fun z => f (u z/u i))
      (fun z hz => f_pos (h1' z hz)) hj hk hl
    rw [hv] at hz
    exact hz
  rw [erase_right_comm (s:=s)] at hk hl
  have hn : f (-(u i))+f (-(u k))+f (-(u l)) ≤ cost s u j := by
    have hz := three_le (g:=fun z => f (u z/u j))
      (fun z hz => f_pos (h2' z hz)) hi' hk hl
    simpa [hv,cost,div_neg] using hz
  rw [add_comm] at h
  rw [neg_neg,neg_neg]
  exact le_trans (by gcongr) h

end Moment

namespace Moment
open Finset
variable {ι : Type*} [DecidableEq ι]

noncomputable def sqMass (s : Finset ι) (u : ι → ℝ) := ∑ z ∈ s, u z ^ 2
noncomputable def momentL (s : Finset ι) (u : ι → ℝ) :=
  sqMass s u - (∑ z ∈ s, u z ^ 4) / sqMass s u
noncomputable def momentP (s : Finset ι) (u : ι → ℝ) :=
  (∑ z ∈ s, u z ^ 3) / sqMass s u

omit [DecidableEq ι] in
theorem fourth_le (s : Finset ι) (u : ι → ℝ) :
    (∑ z ∈ s, u z ^ 4) ≤ sqMass s u ^ 2 := by
  rw [sq]
  unfold sqMass
  rw [sum_mul]
  apply sum_le_sum
  intro z hz
  have h := single_le_sum (s:=s) (f:=fun i => u i^2) (fun i _ => sq_nonneg _) hz
  linarith only [mul_le_mul_of_nonneg_left h (sq_nonneg (u z))]

omit [DecidableEq ι] in
theorem third_le (s : Finset ι) (u : ι → ℝ) (x : ℝ)
    (h : ∀ z ∈ s, u z ≤ x) : (∑ z ∈ s, u z ^ 3) ≤ x * sqMass s u := by
  unfold sqMass
  rw [mul_sum]
  apply sum_le_sum
  intro z hz
  linarith only [mul_le_mul_of_nonneg_right (h z hz) (sq_nonneg (u z))]

theorem sum_split {s : Finset ι} {i j k l : ι}
    (hi : i ∈ s) (hj : j ∈ s.erase i)
    (hk : k ∈ (s.erase i).erase j) (hl : l ∈ ((s.erase i).erase j).erase k)
    (g : ι → ℝ) :
    ∑ z ∈ s, g z = g i + g j + g k + g l +
       ∑ z ∈ (((s.erase i).erase j).erase k).erase l, g z := by
  linarith only [s.sum_erase_add g hi,(s.erase i).sum_erase_add g hj,
    ((s.erase i).erase j).sum_erase_add g hk,(((s.erase i).erase j).erase k).sum_erase_add g hl]

theorem vector_criterion {s : Finset ι} {u : ι → ℝ} {i j k l : ι} {a : ℝ}
    (h0 : ∑ z ∈ s, u z = 0)
    (hi : i ∈ s) (hj : j ∈ s.erase i)
    (hk : k ∈ (s.erase i).erase j) (hl : l ∈ ((s.erase i).erase j).erase k)
    (hu : 0 < u i) (hv : u j = -1)
    (h1 : ∀ z ∈ s.erase i, u z < u i)
    (h2 : ∀ z ∈ s.erase j, -1 < u z)
    (ht : u l < 0) (htw : u k ≤ u l)
    (hc : ∑ z ∈ s, cardAt s u z ^ 2 ≤ 3/2)
    (hta : -u l ≤ a) (ha : a < 1)
    (hgap : -u k < a → (a/(-u k)-1)/(1-a) ≤ 12/5) :
    0 < C a (-u l) (momentL s u) (momentP s u) := by
  let S := (((s.erase i).erase j).erase k).erase l
  have hhw : -u k < 1 := by
    have hkj : k ∈ s.erase j :=
      mem_erase.mpr ⟨ne_of_mem_erase hk,mem_of_mem_erase (mem_of_mem_erase hk)⟩
    linarith only [h2 k hkj]
  have hb : 0 ≤ sqMass S u := sum_nonneg fun z _ => sq_nonneg _
  have hm : m4 (u i) (-u k) (-u l)+sqMass S u = sqMass s u := by
    unfold sqMass
    rw [sum_split hi hj hk hl]
    unfold m4 S
    rw [hv]
    ring
  have hm0 : 0 < sqMass s u := hm ▸ add_pos_of_pos_of_nonneg (m4_pos _ _ _) hb
  apply elementary (u i) (-u k) (-u l) (sqMass S u) _ _ _ hu
    (neg_pos.mpr ht) (neg_le_neg htw) hhw hb hta ha hgap
    (four_cardinals h0 hi hj hk hl hu hv h1 h2 hc)
  · rw [hm]
    unfold momentL
    rw [sub_sub_cancel, div_mul_cancel₀ _ hm0.ne']
    rw [sum_split hi hj hk hl (fun z => u z ^ 4)]
    rw [hv]
    have hh := fourth_le S u
    unfold S at hh ⊢
    linarith only [hh]
  · rw [hm]
    unfold momentP
    rw [div_mul_cancel₀ _ hm0.ne', sum_split hi hj hk hl (fun z => u z ^ 3)]
    rw [hv]
    have hh := third_le S u (u i) (fun z hz =>
      (h1 z (mem_of_mem_erase (mem_of_mem_erase (mem_of_mem_erase hz)))).le)
    unfold S at hh ⊢
    linarith only [hh]

end Moment

namespace Moment
open Finset
variable {ι : Type*} [Fintype ι]

theorem scale_power (v : ι → ℝ) (a : ℝ) (m : ℕ) :
    (∑ z, (a * v z)^m) = a^m * ∑ z, v z ^ m := by
  simp only [mul_pow,mul_sum]

theorem scale_C {v : ι → ℝ} {a : ℝ} (r : ι) (ha : 0 < a)
    (hm : 0 < sqMass univ v) :
    C a (-(a*v r)) (momentL univ (fun z => a*v z)) (momentP univ (fun z => a*v z)) =
    a^2 * ((2-(-v r))*momentL univ v + (1-(-v r))*momentP univ v ^ 2 -
          (2+(-v r))*momentP univ v - 1 - 2*(-v r)) := by
  have he : sqMass univ (fun z => a*v z) = a^2 * sqMass univ v := scale_power v a 2
  unfold C momentL momentP
  rw [he, scale_power v a 3,scale_power v a 4]
  field_simp

variable [DecidableEq ι]

theorem scale_cardAt {a : ℝ} (ha : a ≠ 0) (v : ι → ℝ) (i : ι) :
    cardAt univ (fun z => a*v z) i = cardAt univ v i := by
  simp only [cardAt,mul_div_mul_left _ _ ha]

/-- The leftmost two negative reciprocals at the first critical point
become the nearest pair bracketing the next point if no other node intervenes. -/
theorem transformed_gap {v : ι → ℝ} {a : ℝ} {j k : ι}
    (ha : 0 < a) (ha1 : a < 1) (hj : a * v j = -1)
    (hkj : k ≠ j) (hk : v k < 0) (hmin : ∀ i, i ≠ j → i ≠ k → v k < v i)
    (hz : ∑ z, v z / (1+v z) = 0)
    (hc : ∑ z, cardAt univ (fun i => v i/(1+v i)) z ^ 2 ≤ 3/2)
    (h : -(a*v k) < a) : (a/(-(a*v k))-1)/(1-a) ≤ 12/5 := by
  have hj' : 1+v j < 0 := by
    apply neg_of_mul_neg_right _ ha.le
    linarith only [ha1,hj]
  have hk' : 0 < 1+v k := by
    apply pos_of_mul_pos_right _ ha.le
    linarith only [h]
  let w : ι → ℝ := fun z => v z / (1+v z)
  have hp : 1 < w j := by
    unfold w
    rw [lt_div_iff_of_neg hj']
    linarith
  have hn : w k < 0 := div_neg_of_neg_of_pos hk hk'
  have h1 : ∀ z ∈ univ.erase j, w z < w j := by
    intro z hz'
    have hz1 : 0 < 1+v z := by
      rcases eq_or_ne z k with e|e
      · simpa [e] using hk'
      · linarith only [hk', hmin z (ne_of_mem_erase hz') e]
    apply lt_trans _ hp
    unfold w
    rw [div_lt_iff₀ hz1]
    linarith
  have h2 : ∀ z ∈ univ.erase k, w k < w z := by
    intro z hz'
    rcases eq_or_ne z j with e|e
    · rw [e]; linarith
    have hzz := hmin z e (ne_of_mem_erase hz')
    have hz1 : 0 < 1+v z := by linarith
    unfold w
    rw [div_lt_div_iff₀ hk' hz1]
    linarith
  have hrat := ratio_of_cardinals (u:=w) hz (mem_univ j)
    (mem_erase.mpr ⟨hkj,mem_univ k⟩) (lt_trans (by norm_num) hp) hn h1 h2 hc
  have he : (a/(-(a*v k))-1)/(1-a) = w j / (-w k) := by
    unfold w
    have he : v j = -1/a := (eq_div_iff ha.ne').mpr (by linarith only [hj])
    have h1' := sub_pos.mpr ha1
    field_simp [hj'.ne,hk.ne]
    rw [he]
    field_simp
    ring
  exact he.trans_le hrat.le

end Moment

namespace Moment
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The unscaled moment inequality. Entries of v are the reciprocals of
the signed distances from the first critical point after the two critical
points have been normalized to distance one. The second point has
reciprocals v/(1+v). The right endpoint is indexed by r. -/
theorem criterion (v : ι → ℝ) (r : ι) (hinj : Function.Injective v)
    (hz : ∑ i, v i = 0) (hz' : ∑ i, v i/(1+v i) = 0)
    (hc : ∑ i, cardAt univ v i ^ 2 ≤ 3/2)
    (hc' : ∑ i, cardAt univ (fun z => v z/(1+v z)) i ^ 2 ≤ 3/2)
    (hr : -1 < v r ∧ v r < 0) (hr' : ∀ i, v i < 0 → v i ≤ v r)
    (hpos : ∃ i, 0 < v i) (hneg : ∃ i, v i < -1)
    (hextra : ∃ i, i ≠ r ∧ -1 < v i ∧ v i < 0) :
    0 < (2-(-v r))*momentL univ v + (1-(-v r))*momentP univ v ^ 2 -
          (2+(-v r))*momentP univ v - 1 - 2*(-v r) := by
  obtain ⟨q,hq⟩ := hpos
  obtain ⟨g,hg⟩ := hneg
  obtain ⟨e,her,he,he'⟩ := hextra
  have hne : (univ : Finset ι).Nonempty := ⟨q,mem_univ _⟩
  obtain ⟨i,hi,himax⟩ := univ.exists_max_image v hne
  obtain ⟨j,hj,hjmin⟩ := univ.exists_min_image v hne
  have hi0 := hq.trans_le (himax q (mem_univ _))
  have hj0 := (hjmin g (mem_univ _)).trans_lt hg
  have hej : e ≠ j := fun h => by rw [h] at he; linarith
  have hej' : e ∈ univ.erase j := mem_erase.mpr ⟨hej,mem_univ _⟩
  obtain ⟨k,hk,hkmin⟩ := (univ.erase j).exists_min_image v ⟨e,hej'⟩
  have hk0 := (hkmin e hej').trans_lt he'
  have hkr := (hkmin e hej').trans_lt (lt_of_le_of_ne (hr' e he') (hinj.ne her))
  have hmin : ∀ z, z ≠ j → z ≠ k → v k < v z := by
    intro z hz1 hz2
    exact lt_of_le_of_ne (hkmin z (mem_erase.mpr ⟨hz1,mem_univ _⟩)) (hinj.ne hz2.symm)
  have hji : j ≠ i := fun h => by rw [h] at hj0; linarith
  have hki : k ≠ i := fun h => by rw [h] at hk0; linarith
  have hri : r ≠ i := fun h => by rw [h] at hr; linarith
  have hrj : r ≠ j := fun h => by rw [h] at hr; linarith
  have hrk : r ≠ k := fun h => by rw [h] at hkr; linarith
  have hm : 0 < sqMass univ v :=
    (sq_pos_of_pos hi0).trans_le (single_le_sum (f:=fun z => v z^2)
      (fun z _ => sq_nonneg (v z)) hi)
  let a := 1/(-v j)
  have hj' : 0 < -v j := by linarith
  have ha : 0 < a := div_pos one_pos hj'
  have ha1 : a < 1 := (div_lt_iff₀ hj').mpr (by linarith)
  have haj : a * v j = -1 := by
    unfold a
    linarith only [div_mul_cancel₀ (1:ℝ) hj'.ne']
  have hgap := transformed_gap ha ha1 haj (ne_of_mem_erase hk) hk0 hmin hz' hc'
  let u := fun z => a * v z
  have h0 : ∑ z, u z = 0 := by simp only [u, ← mul_sum, hz, mul_zero]
  have h1 : ∀ z ∈ univ.erase i, u z < u i := by
    intro z hz1
    exact mul_lt_mul_of_pos_left
      (lt_of_le_of_ne (himax z (mem_univ _)) (hinj.ne (ne_of_mem_erase hz1))) ha
  have h2 : ∀ z ∈ univ.erase j, -1 < u z := by
    intro z hz1
    rw [← haj]
    exact mul_lt_mul_of_pos_left
      (lt_of_le_of_ne (hjmin z (mem_univ _)) (hinj.ne (ne_of_mem_erase hz1).symm)) ha
  have ht : u r < 0 := mul_neg_of_pos_of_neg ha hr.2
  have htw : u k ≤ u r := mul_le_mul_of_nonneg_left hkr.le ha.le
  have hta : -u r ≤ a := by
    unfold u
    linarith only [mul_lt_mul_of_pos_left hr.1 ha]
  have hcu : ∑ z, cardAt univ u z ^ 2 ≤ 3/2 := by
    simpa only [u,scale_cardAt ha.ne'] using hc
  have h := vector_criterion h0 hi (mem_erase.mpr ⟨hji,hj⟩)
    (mem_erase.mpr ⟨ne_of_mem_erase hk,mem_erase.mpr ⟨hki,mem_univ _⟩⟩)
    (mem_erase.mpr ⟨hrk,mem_erase.mpr ⟨hrj,mem_erase.mpr ⟨hri,mem_univ _⟩⟩⟩)
    (mul_pos ha hi0) haj h1 h2 ht htw hcu hta ha1 hgap
  unfold u at h
  rw [scale_C r ha hm] at h
  exact pos_of_mul_pos_right h (sq_nonneg a)

#print axioms criterion
end Moment
