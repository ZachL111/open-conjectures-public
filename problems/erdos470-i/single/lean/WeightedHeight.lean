module
public import CyclicLocal

/-!
A rational specialization of the cyclic height inequality.

The theorem is an implication from the precise upstream predicate.
No assumption is made about any repunit equation.
-/
@[expose] public section
noncomputable section
set_option autoImplicit false
namespace OAI.NumberTheory.Beal.Cyclic.Height
open Real Shape

def L (z : ℤ) := primeSum (large z)
def D (z : ℤ) := primeSum (tax z)
def H (X Y : ℤ) : ℝ :=
  max 9 (log ((X.natAbs : ℝ)^((2:ℝ)/3) + (Y.natAbs : ℝ)^((2:ℝ)/3)))

theorem gain_sum (X Y : ℤ) :
    HasPrimeSum (gain X Y) ((1463/2000)*L (X-Y) - D (X*Y) - log 3/2) := by
  have hL (z : ℤ) : HasPrimeSum (large z) (L z) := by
    refine ⟨?_, rfl⟩
    exact (HasPrimeSum.factorization z.natAbs).fin.comp
      (g:=fun x : ℝ => if 29 ≤ x then x else 0) (by norm_num)
  have hD (z : ℤ) : HasPrimeSum (tax z) (D z) := by
    refine ⟨?_, rfl⟩
    exact (HasPrimeSum.factorization z.natAbs).fin.comp
      (g:=fun x : ℝ => if x = 0 then 0 else max 0 (1-x/3)) (by simp)
  exact (((hL (X-Y)).const_mul (1463/2000)).sub
    (hD (X*Y))).sub (HasPrimeSum.three.div_const 2)

variable {X Y : ℤ}

private theorem ratio_set (hX : X ≠ 0) (hY : Y ≠ 0) (hne : X.natAbs ≠ Y.natAbs)
    (w : Qbar) :
    ∃ R : Finset Qbar, R.card = 2 ∧ inverseStable w R ∧
     (∀ z ∈ R, z ≠ 0 ∧ z ≠ 1 ∧ z ≠ -1) ∧ (X : Qbar) / (Y : Qbar) ∈ R := by
  classical
  let z := (X : Qbar)/(Y : Qbar)
  have hy : (Y : Qbar) ≠ 0 := by exact_mod_cast hY
  have hx : (X : Qbar) ≠ 0 := by exact_mod_cast hX
  have h0 : z ≠ 0 := div_ne_zero hx hy
  have h1 : z ≠ 1 := by
    intro eq
    have e : (X : Qbar) = (Y : Qbar) := by simpa using (div_eq_iff hy).mp eq
    exact hne (congrArg Int.natAbs (Int.cast_injective e))
  have hm : z ≠ -1 := by
    intro eq
    have e : (X : Qbar) = ((-Y : ℤ) : Qbar) := by simpa using (div_eq_iff hy).mp eq
    have ab := congrArg Int.natAbs (Int.cast_injective e)
    exact hne (by simpa using ab)
  have hi : z ≠ z⁻¹ := by
    intro eq
    have hs : z^2 = 1 := by rw [sq, ← inv_mul_cancel₀ h0, ← eq]
    exact (sq_eq_one_iff.mp hs).elim h1 hm
  refine ⟨{z,z⁻¹}, Finset.card_pair hi, ?_, ?_, ?_⟩
  · intro t ht σ
    have eq : σ z = z := by simp [z]
    simp only [Finset.mem_insert, Finset.mem_singleton] at ht ⊢
    rcases ht with rfl|rfl <;> simp [eq]
  · intro t ht
    simp only [Finset.mem_insert, Finset.mem_singleton] at ht
    rcases ht with rfl|rfl
    · exact ⟨h0,h1,hm⟩
    · simp [h0,h1,hm,inv_eq_iff_eq_inv]
  · exact Finset.mem_insert_self ..

theorem weighted_height (height : Global Shape.Local)
    (hX : X ≠ 0) (hY : Y ≠ 0) (hne : X.natAbs ≠ Y.natAbs)
    (hc : X.natAbs.Coprime Y.natAbs) :
    (1463/2000)*L (X-Y) ≤ H X Y + D (X*Y) + 1.586 := by
  have hd : X-Y ≠ 0 := sub_ne_zero.mpr fun h => hne (congrArg Int.natAbs h)
  obtain ⟨w, hw⟩ := Shape.hex.exists_root Qbar
  obtain ⟨R, card, stable, regular, mem⟩ := ratio_set hX hY hne w
  have sum := gain_sum X Y
  have bd : primeSum (gain X Y) ≤ H X Y + Shape.hex.delta +
      max 0 (log ((Shape.hex.n : ℝ) * R.card / 2) + budget (15/8)) := by
    refine height .hex w R (fun _ : Unit => (X : Qbar)) (fun _ => (Y : Qbar))
      (15/8) (H X Y) (gain X Y) (fun _ => 0) hw stable regular (fun _ => mem)
      (by norm_num) sum.fin HasPrimeSum.zero.fin ?_ ?_ ?_
    · intro i σ
      have norm (a : ℤ) : ‖σ a‖ = a.natAbs := by simp
      rw [norm, norm, Shape.n, Nat.cast_ofNat]
      exact le_max_right _ _
    · intro P σ
      have zmin : Shape.hex.padMin (X : PadicAlgCl P.val) Y = 0 := by
        rw [Shape.padMin, (ord_eq P hX).padVal, (ord_eq P hY).padVal, ord_min P hX hY hc,
          mul_zero]
      refine ⟨fun _ => gain X Y P, ?_, ?_⟩
      · intro i
        rw [map_intCast, map_intCast]
        exact ⟨local_gain P hX hY hd hc, zmin.le⟩
      · simp [zmin]
    · rw [HasPrimeSum.zero.eq, add_zero]
      exact le_max_left _ _
  rw [sum.eq, card, show ((Shape.hex.n : ℝ) * ((2:ℕ):ℝ) / 2) = 3 by norm_num [Shape.n]] at bd
  linarith only [bd, expense]

#print axioms weighted_height
end OAI.NumberTheory.Beal.Cyclic.Height
