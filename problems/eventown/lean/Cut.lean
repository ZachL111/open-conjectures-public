import Walsh

/-! Coordinate decomposition of a small-energy Walsh congruence. -/

namespace Eventown

variable {n : ℕ} {r m : ℤ}

def Bounded (r : ℤ) (h : Vec n) : Prop := ∀ x, 2 * |h x| ≤ r
def Small (r : ℤ) (h : Vec n) : Prop := 2 * en h < 2^n * r
def Residue (r : ℤ) (h : Vec n) : Prop :=
  ∃ f z : Vec n, h = fun x => W f x + r * z x
def Exact (h : Vec n) : Prop := ∃ f : Vec n, h = W f

def Lifts (n : ℕ) : Prop :=
  ∀ {r m : ℤ}, 0 < r → 0 < m → r * m = 2^n →
    ∀ (h : Vec n), Residue r h → Bounded r h → Small r h → Exact h

lemma exact_zero : Exact (n := n) (fun _ => 0) := by
  refine ⟨fun _ => 0, ?_⟩
  ext
  simp [W]

lemma residue_cut (i : Fin (n+1)) (a : Bit) (h : Vec (n+1)) (hh : Residue r h) :
    Residue r (cut i a h) := by
  obtain ⟨f,z,rfl⟩ := hh
  refine ⟨mix i a f,cut i a z,?_⟩
  rw [← cut_W]
  rfl

lemma half_divisor (hm : 1 < m) (heq : r*m = 2^(n+1)) :
    ∃ b : ℤ, 0 < b ∧ r*b = 2^n := by
  have hd : m.natAbs ∣ 2^(n+1) := by
    have h : m ∣ (2:ℤ)^(n+1) := by rw [← heq, mul_comm]; exact dvd_mul_right ..
    simpa only [Int.natAbs_pow, show (2:ℤ).natAbs = 2 from rfl] using
      Int.natAbs_dvd_natAbs.mpr h
  obtain ⟨k,_,he⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hd
  have hm2 : (2:ℤ) ∣ m := by
    cases k with
    | zero => simp at he; omega
    | succ k =>
      apply Int.natAbs_dvd_natAbs.mp
      rw [he]
      exact dvd_pow_self _ (Nat.succ_ne_zero _)
  obtain ⟨b,rfl⟩ := hm2
  refine ⟨b,by omega,?_⟩
  rw [pow_succ] at heq
  linarith

lemma small_cut (i : Fin (n+1)) (h : Vec (n+1)) (hs : Small r h) :
    ∃ a, Small r (cut i a h) := by
  unfold Small at *
  rw [en_cut i, pow_succ] at hs
  by_cases hp : 2 * en (cut i 0 h) < 2^n * r
  · exact ⟨0,hp⟩
  · exact ⟨1,by linarith⟩

lemma good_cut (ih : Lifts n) (hr : 0 < r) (hm : 1 < m) (heq : r*m = 2^(n+1))
    (i : Fin (n+1)) (h : Vec (n+1)) (hh : Residue r h) (hb : Bounded r h)
    (hs : Small r h) :
    ∃ a, Exact (cut i a h) ∧ ∀ x, 2 * |cut i a h x| < r := by
  obtain ⟨b,hb₁,hb₂⟩ := half_divisor hm heq
  obtain ⟨a,ha⟩ := small_cut i h hs
  have hex := ih hr hb₁ hb₂ _ (residue_cut i a h hh) (fun x => hb _) ha
  refine ⟨a,hex,?_⟩
  obtain ⟨u,hu⟩ := hex
  unfold Small at ha
  rw [hu,en_W] at ha
  have ha' : 2 * en u < r := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ (2:ℤ)^n by positivity)
    linarith
  intro x
  rw [hu]
  linarith [abs_W u x]

lemma zero_short_multiple {a : ℤ} (hr : 0 < r) (h : |r * a| < r) : a = 0 := by
  rw [abs_mul,abs_of_pos hr] at h
  by_contra hne
  have ha : 1 ≤ |a| := by have := abs_pos.mpr hne; omega
  nlinarith

lemma mix_strict (k : Vec (n+1)) (hk : Bounded m k)
    (i : Fin (n+1)) (hs : ∃ b, ∀ x, 2 * |cut i b k x| < m)
    (a : Bit) (x : Cube n) : |mix i a k x| < m := by
  obtain ⟨b,hb⟩ := hs
  have hh : |cut i 0 k x| + |cut i 1 k x| < m := by
    have h0 : 2 * |cut i 0 k x| ≤ m := hk _
    have h1 : 2 * |cut i 1 k x| ≤ m := hk _
    rcases bit_cases b with rfl|rfl <;> linarith [hb x]
  refine lt_of_le_of_lt (abs_add_le _ _) ?_
  rwa [abs_mul,abs_eps,one_mul]

lemma exact_cut_zero (hm : 0 < m) (i : Fin (n+1)) (a : Bit)
    (h k : Vec (n+1)) (he : ∀ x, W k x = m * h x)
    (hh : Exact (cut i a h)) (hk : ∀ x, |mix i a k x| < m) :
    ∀ x, cut i a h x = 0 := by
  obtain ⟨u,hu⟩ := hh
  have ht : W (mix i a k) = W (fun x => m * u x) := by
    rw [← cut_W]
    ext x
    rw [W_scale,← hu]
    exact he _
  have hz : u = fun _ => 0 := by
    ext x
    have hx : mix i a k x = m * u x := by
      apply mul_left_cancel₀ (show (2:ℤ)^n ≠ 0 by positivity)
      rw [← W_inv (mix i a k),ht,W_inv]
    exact zero_short_multiple hm (by rw [← hx]; exact hk x)
  rw [hu,hz]
  simp [W]

lemma singleton_support (h : Vec (n+1))
    (hcut : ∀ i : Fin (n+1), ∃ a, ∀ x, cut i a h x = 0)
    (x y : Cube (n+1)) (hx : h x ≠ 0) (hy : h y ≠ 0) : x = y := by
  ext i
  obtain ⟨a,ha⟩ := hcut i
  have he : ∀ v : Cube (n+1), h v ≠ 0 → v i ≠ a := by
    intro v hv hv'
    apply hv
    have hh := ha (i.removeNth v)
    unfold cut at hh
    rw [← hv',ins_drop] at hh
    exact hh
  have h1 := he x hx
  have h2 := he y hy
  rcases bit_cases (x i) with b|b <;> rcases bit_cases (y i) with g|g <;>
    rcases bit_cases a with f|f <;> simp_all

lemma lift_bounded_pair (ih : Lifts n) (hr : 1 < r) (hm : 1 < m)
    (heq : r*m = 2^(n+1)) (h k : Vec (n+1))
    (hh : Residue r h) (hb : Bounded r h) (hs : Small r h)
    (hk : Residue m k) (hkb : Bounded m k) (hks : Small m k)
    (he : ∀ x, W k x = m * h x) (he' : ∀ x, W h x = r * k x) :
    Exact h := by
  have hr₀ : 0 < r := by omega
  have hm₀ : 0 < m := by omega
  have hcut : ∀ i : Fin (n+1), ∃ a, ∀ x, cut i a h x = 0 := by
    intro i
    obtain ⟨a,ha,_⟩ := good_cut ih hr₀ hm heq i h hh hb hs
    obtain ⟨b,_,hb'⟩ := good_cut ih hm₀ hr ((mul_comm ..).trans heq) i k hk hkb hks
    exact ⟨a,exact_cut_zero hm₀ i a h k he ha (mix_strict k hkb i ⟨b,hb'⟩ a)⟩
  have hz : h = fun _ => 0 := by
    ext x
    by_contra hn
    have hw := he' 0
    unfold W at hw
    rw [Fintype.sum_eq_single x] at hw
    · have hh' : entry 0 x = 1 := by simp [entry,dot]
      rw [hh',one_mul] at hw
      have hkz : k 0 = 0 := zero_short_multiple hr₀ (by rw [← hw]; have := hb x; omega)
      apply hn
      rw [hw,hkz,mul_zero]
    · intro y hy
      have : h y = 0 := by
        by_contra hny
        exact hy (singleton_support h hcut y x hny hn)
      rw [this,mul_zero]
  rw [hz]
  exact exact_zero

end Eventown
