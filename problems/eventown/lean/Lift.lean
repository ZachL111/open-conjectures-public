import Cut

/-! The integral lifting lemma for the Walsh matrix. -/
namespace Eventown
variable {n : ℕ} {r m : ℤ}

lemma center (x : ℤ) (hm : 0 < m) :
    ∃ z : ℤ, 2*|x-m*z| ≤ m ∧ (x-m*z)^2 ≤ x^2 ∧
      (m < 2*|x| → (x-m*z)^2 < x^2) := by
  by_cases hx : 2*|x| ≤ m
  · exact ⟨0,by simpa,by simp,fun h => (not_lt_of_ge hx h).elim⟩
  have hr : ∃ z, 2*|x-m*z| ≤ m := by
    have h1 := Int.emod_nonneg x hm.ne'
    have h2 := Int.emod_lt_of_pos x hm
    have h3 := Int.emod_add_mul_ediv x m
    by_cases hp : 2*(x % m) ≤ m
    · refine ⟨x/m,?_⟩
      rw [show x - m*(x/m) = x % m by linarith, abs_of_nonneg h1]
      exact hp
    · refine ⟨x/m+1,?_⟩
      rw [show x - m*(x/m+1) = x % m - m by linarith, abs_of_neg (by linarith)]
      linarith
  obtain ⟨z,hz⟩ := hr
  have hh : (x-m*z)^2 < x^2 := by
    rw [← sq_abs, ← sq_abs x]
    exact pow_lt_pow_left₀ (by omega) (abs_nonneg _) (by decide)
  exact ⟨z,hz,hh.le,fun _ => hh⟩

lemma improve (k : Vec n) (hm : 0 < m) (hn : ¬ Bounded m k) :
    ∃ k' v : Vec n, Bounded m k' ∧ en k' < en k ∧ k = fun x => k' x + m * v x := by
  choose v hv hv' hv'' using fun x => center (k x) hm
  refine ⟨fun x => k x - m*v x,v,hv,?_,?_⟩
  · apply Finset.sum_lt_sum (fun i _ => hv' i)
    unfold Bounded at hn
    obtain ⟨i,hi⟩ := not_forall.mp hn
    exact ⟨i,Finset.mem_univ _,hv'' i (lt_of_not_ge hi)⟩
  · ext i
    ring

lemma dual_data (hr : 0 < r) (heq : r * m = 2^n) (h : Vec n)
    (hh : Residue r h) :
    ∃ k : Vec n, Residue m k ∧ (∀ x, W k x = m * h x) ∧
      (∀ x, W h x = r * k x) ∧ r * en k = m * en h := by
  obtain ⟨f,z,rfl⟩ := hh
  let k : Vec n := fun x => W z x + m * f x
  have he : ∀ x, W (fun y => W f y + r * z y) x = r * k x := by
    intro x
    rw [W_lin,W_inv,← heq]
    unfold k
    ring
  refine ⟨k,⟨z,f,rfl⟩,?_,he,?_⟩
  · intro x
    unfold k
    rw [W_lin,W_inv,← heq]
    ring
  · have hs := en_W (fun y => W f y + r * z y)
    rw [funext he,en_scale,← heq] at hs
    apply mul_left_cancel₀ hr.ne'
    linarith

lemma lower_forcing (hr : 0 < r) (heq : r * m = 2^n) (h u v : Vec n)
    (hh : h = fun y => W v y + r * u y) (hb : Bounded r h) (hs : Small r h)
    (hu : Small m (W u)) : Exact h := by
  have ha : 2 * en u < m := by
    unfold Small at hu
    rw [en_W] at hu
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ (2:ℤ)^n by positivity)
    linarith
  have hi : m*r > 2 * m * en v + 2 * r * en u + 4 * ip u (W v) := by
    unfold Small at hs
    rw [hh,en_lin,en_W,← heq] at hs
    apply lt_of_mul_lt_mul_left _ hr.le
    linarith
  have hj := neg_le_of_abs_le (ip_bound u v)
  have hv : 2 * en v < r := by
    by_contra! hn
    have hp := mul_nonneg (sub_nonneg.mpr ha.le) (sub_nonneg.mpr hn)
    linarith
  refine ⟨v,?_⟩
  ext x
  have hx := hb x
  rw [hh] at hx
  have hvx := abs_W v x
  have hz : u x = 0 := by
    apply zero_short_multiple hr
    have ht := abs_sub (W v x + r*u x) (W v x)
    rw [add_sub_cancel_left] at ht
    linarith
  simp only [hh,hz,mul_zero,add_zero]

lemma lift_via_reduced (hr : 0 < r) (hm : 0 < m) (heq : r * m = 2^n)
    (h k k' v : Vec n) (hb : Bounded r h) (hs : Small r h)
    (he : ∀ x, W k x = m * h x) (hk : k = fun x => k' x + m * v x)
    (hks : Small m k') (hl : Exact k') : Exact h := by
  obtain ⟨u,rfl⟩ := hl
  apply lower_forcing hr heq h u v _ hb hs hks
  ext x
  specialize he x
  rw [hk,W_lin,W_inv,← heq] at he
  apply mul_left_cancel₀ hm.ne'
  linarith

lemma lift_if_unit (hr : 0 < r) (hm : 0 < m) (heq : r * m = 2^n) (h : Vec n)
    (hh : Residue r h) (hb : Bounded r h) (hu : r ≤ 1 ∨ m ≤ 1) : Exact h := by
  rcases hu with hu|hu
  · have hz : h = fun _ => 0 := by
      ext x
      have hx := hb x
      exact abs_eq_zero.mp (by have := abs_nonneg (h x); omega)
    rw [hz]
    exact exact_zero
  · obtain ⟨k,_,he,_⟩ := dual_data hr heq h hh
    have hm1 : m = 1 := by omega
    exact ⟨k,funext (fun x => by rw [he,hm1,one_mul])⟩

theorem walsh_lifting (n : ℕ) : Lifts n := by
  induction n with
  | zero =>
    intro r m hr hm heq h hh hb _
    apply lift_if_unit hr hm heq h hh hb
    simp only [pow_zero] at heq
    by_contra! hne
    nlinarith [hne.1,hne.2]
  | succ n ih =>
    intro r m hr hm heq h hh hb hs
    generalize hw : (m * en h).toNat = D
    induction D using Nat.strong_induction_on generalizing r m h with
    | h D smaller =>
      by_cases hu : r ≤ 1 ∨ m ≤ 1
      · exact lift_if_unit hr hm heq h hh hb hu
      push Not at hu
      obtain ⟨k,hk,he,he',hk'⟩ := dual_data hr heq h hh
      have hks : Small m k := by
        unfold Small at hs ⊢
        apply lt_of_mul_lt_mul_left _ hr.le
        linarith [mul_lt_mul_of_pos_left hs hm]
      by_cases hkb : Bounded m k
      · exact lift_bounded_pair ih hu.1 hu.2 heq h k hh hb hs hk hkb hks he he'
      obtain ⟨k',v,hb',himp,hv⟩ := improve k hm hkb
      have hks' : Small m k' := by unfold Small at *; linarith
      have hlt : (r * en k').toNat < D := by
        rw [← hw,← hk']
        have hl := mul_lt_mul_of_pos_left himp hr
        have hn := mul_nonneg hr.le (en_nn k')
        omega
      have hk'₀ : Residue m k' := by
        obtain ⟨g,z,hg⟩ := hk
        refine ⟨g,fun x => z x - v x,?_⟩
        ext x
        have h1 := congrFun hv x
        have h2 := congrFun hg x
        dsimp only at h1 h2 ⊢
        linarith
      have hl := smaller _ hlt hm hr ((mul_comm ..).trans heq) k' hk'₀ hb' hks' rfl
      exact lift_via_reduced hr hm heq h k k' v hb hs he hv hks' hl

#print axioms walsh_lifting
end Eventown
