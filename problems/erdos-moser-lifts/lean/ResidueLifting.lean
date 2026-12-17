import Std

/-! The finite lifting argument in the Erdős–Moser local criterion.
The single hypothesis is the divisibility version of the scaled isometry
proved in the manuscript. Here f is the signed unit sum as a function of
x = k/N and s is the local exponent e_p + δ_p. -/
namespace ResidueLifting

private theorem onto {n : Nat} (φ : Fin n → Fin n)
    (inj : ∀ i j, φ i = φ j → i = j) (y : Fin n) : ∃ i, φ i = y := by
  let ys := (List.finRange n).map φ
  by_cases h : y ∈ ys
  · obtain ⟨x,_,hx⟩ := List.mem_map.mp h
    exact ⟨x,hx⟩
  have hn : ys.Nodup := by
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp (fun {i j} hij he => hij (inj i j he)) (List.nodup_finRange n)
  have hc : (y::ys).Nodup := List.nodup_cons.mpr ⟨h,hn⟩
  have le := hc.length_le_of_subset (l₂ := List.finRange n)
    (fun {a} _ => List.mem_finRange a)
  simp [ys] at le
  omega

/-- The exact p-adic increase in the order of each difference is s. -/
def Scaled (p s : Nat) (f : Nat → Int) : Prop :=
  ∀ n x y : Nat, (p:Int)^(s+n) ∣ f x - f y ↔ x % p^n = y % p^n

private theorem all_dvd {p s : Nat} {f : Nat → Int} (hf : Scaled p s f)
    (h : (p:Int)^s ∣ f 0) (x : Nat) : (p:Int)^s ∣ f x := by
  have he := (hf 0 x 0).mpr (by simp; omega)
  have := Int.dvd_add he h
  simpa using this

private theorem lift {p s : Nat} {f : Nat → Int} (hp : 0 < p)
    (hf : Scaled p s f) (h : (p:Int)^s ∣ f 0) (n : Nat) :
    ∃ a : Nat, a < p^n ∧ (p:Int)^(s+n) ∣ f a := by
  have hp' : (0:Int) < p := by omega
  have hn : (0:Int) < ↑(p^n) := by rw [Int.natCast_pow]; exact Int.pow_pos hp'
  let g (x : Nat) := f x / (p:Int)^s
  have hg (x : Nat) : (p:Int)^s * g x = f x :=
    Int.mul_ediv_cancel' (all_dvd hf h x)
  let φ : Fin (p^n) → Fin (p^n) := fun i =>
    ⟨(g i.val % ↑(p^n)).toNat, by
      have := Int.emod_lt_of_pos (g i.val) hn
      omega⟩
  have hφ (i : Fin (p^n)) : ((φ i).val : Int) = g i.val % ↑(p^n) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have inj (i j : Fin (p^n)) (eq : φ i = φ j) : i = j := by
    have hmod : g i.val % ↑(p^n) = g j.val % ↑(p^n) := by rw [← hφ,← hφ,eq]
    have hd : (p:Int)^n ∣ g i.val - g j.val := by
      rw [← Int.natCast_pow, Int.dvd_iff_emod_eq_zero]
      exact Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hmod
    have he : (p:Int)^(s+n) ∣ f i.val - f j.val := by
      rw [Int.pow_add, ← hg, ← hg j.val, ← Int.mul_sub]
      exact Int.mul_dvd_mul ⟨1, by simp⟩ hd
    have ht := (hf n i.val j.val).mp he
    rw [Nat.mod_eq_of_lt i.isLt, Nat.mod_eq_of_lt j.isLt] at ht
    exact Fin.ext ht
  obtain ⟨i,hi⟩ := onto φ inj ⟨0,Nat.pow_pos hp⟩
  have hd : (p:Int)^n ∣ g i.val := by
    rw [← Int.natCast_pow,Int.dvd_iff_emod_eq_zero,← hφ,hi]
    rfl
  refine ⟨i.val,i.isLt,?_⟩
  rw [Int.pow_add,← hg]
  exact Int.mul_dvd_mul ⟨1,by simp⟩ hd

private theorem lower {p i j : Nat} (h : i ≤ j) : (p:Int)^i ∣ (p:Int)^j := by
  exact ⟨(p:Int)^(j-i), by rw [← Int.pow_add,Nat.add_sub_of_le h]⟩

/-- At every precision h the solution set is either empty or one residue class.
The minimum valuation test determines which case holds. -/
theorem criterion {p s : Nat} {f : Nat → Int} (hp : 0 < p)
    (hf : Scaled p s f) (h : Nat) :
    (p:Int)^(min h s) ∣ f 0 ↔
    ∃ a : Nat, a < p^(h-s) ∧ ∀ x, ((p:Int)^h ∣ f x ↔ x % p^(h-s) = a) := by
  constructor
  · intro h0
    by_cases hs : h ≤ s
    · rw [Nat.min_eq_left hs] at h0
      rw [Nat.sub_eq_zero_of_le hs, Nat.pow_zero]
      refine ⟨0,by decide,fun x => ?_⟩
      have hd := (hf 0 x 0).mpr (by simp; omega)
      have hall := Int.dvd_add (Int.dvd_trans (lower hs) hd) h0
      rw [Int.sub_add_cancel] at hall
      exact ⟨fun _ => by omega,fun _ => hall⟩
    · have sh : s ≤ h := by omega
      rw [Nat.min_eq_right sh] at h0
      obtain ⟨a,ha,hd⟩ := lift hp hf h0 (h-s)
      rw [Nat.add_sub_of_le sh] at hd
      refine ⟨a,ha,fun x => ?_⟩
      have hx := hf (h-s) x a
      rw [Nat.add_sub_of_le sh,Nat.mod_eq_of_lt ha] at hx
      refine ⟨fun hh => hx.mp (Int.dvd_sub hh hd), fun hh => ?_⟩
      have := Int.dvd_add (hx.mpr hh) hd
      simpa using this
  · rintro ⟨a,ha,hall⟩
    have hd := (hall a).mpr (Nat.mod_eq_of_lt ha)
    have he := (hf 0 a 0).mpr (by simp; omega)
    have := Int.dvd_sub (Int.dvd_trans (lower (Nat.min_le_left h s)) hd)
      (Int.dvd_trans (lower (Nat.min_le_right h s)) he)
    rw [show f a - (f a - f 0) = f 0 by omega] at this
    exact this

/-- A solution at the local threshold s gives solutions at every precision. -/
theorem arbitrary_precision {p s : Nat} {f : Nat → Int} (hp : 0 < p)
    (hf : Scaled p s f) (x : Nat) (hx : (p:Int)^s ∣ f x) :
    ∀ h : Nat, ∃ y : Nat, (p:Int)^h ∣ f y := by
  have he := (hf 0 x 0).mpr (by simp; omega)
  have hz := Int.dvd_sub hx he
  rw [show f x - (f x - f 0) = f 0 by omega] at hz
  intro h
  obtain ⟨a,ha,hall⟩ := (criterion hp hf h).mp
    (Int.dvd_trans (lower (Nat.min_le_right h s)) hz)
  exact ⟨a,(hall a).mpr (Nat.mod_eq_of_lt ha)⟩

#print axioms criterion
#print axioms arbitrary_precision
end ResidueLifting
