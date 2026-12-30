import Critical
import SecondVariation

/-! The free variables in the open ordered chamber. -/
noncomputable section
namespace Nodes1131
variable {n : ℕ}

@[simp] theorem tangent_left (v : Fin n → ℝ) : tangent v 0 = 0 := by simp [tangent]

@[simp] theorem tangent_right (v : Fin n → ℝ) : tangent v (Fin.last (n+1)) = 0 := by
  rw [← Fin.succ_last]
  simp only [tangent, Fin.cons_succ, Fin.snoc_last]

@[simp] theorem tangent_mid (v : Fin n → ℝ) (i : Fin n) :
    tangent v i.castSucc.succ = v i := by
  simp only [tangent, Fin.cons_succ, Fin.snoc_castSucc]

theorem exists_tangent {u : Fin (n+2) → ℝ} (hl : u 0 = 0) (hr : u (Fin.last (n+1)) = 0) :
    ∃ v, tangent v = u := by
  refine ⟨fun i => u i.castSucc.succ, ?_⟩
  funext i
  refine Fin.cases (by simp [hl]) (fun j => ?_) i
  refine Fin.lastCases (by rw [Fin.succ_last, tangent_right, hr]) (fun k => ?_) j
  rw [tangent_mid]

theorem tangent_ne {v : Fin n → ℝ} (hv : v ≠ 0) : tangent v ≠ 0 := by
  intro h
  apply hv
  funext i
  simpa only [tangent_mid, Pi.zero_apply] using congrFun h i.castSucc.succ

theorem extend_line (x v : Fin n → ℝ) (t : ℝ) :
    extend (x + t • v) = line (extend x) (tangent v) t := by
  funext i
  unfold line
  refine Fin.cases (by simp) (fun j => ?_) i
  refine Fin.lastCases (by simp [Fin.succ_last]) (fun k => ?_) j
  simp only [extend_mid, tangent_mid, Pi.add_apply, Pi.smul_apply, smul_eq_mul]

theorem smooth_extend (n : ℕ) : ContDiff ℝ 2 (@extend n) := by
  apply contDiff_pi.mpr
  intro i
  refine Fin.cases (by simp only [extend_left]; exact contDiff_const) (fun j => ?_) i
  refine Fin.lastCases (by simp only [Fin.succ_last, extend_right]; exact contDiff_const)
    (fun k => ?_) j
  simp only [extend_mid]
  exact contDiff_apply ℝ ℝ k

def free (x : Fin n → ℝ) : ℝ := objective (extend x)

theorem free_smooth (n : ℕ) : ContDiffOn ℝ 2 free (chamber n) := by
  intro x hx
  have he : StrictMono (extend x) := hx
  exact ((objective_smooth he.injective).comp x (smooth_extend n).contDiffAt).contDiffWithinAt

theorem free_derivative {x : Fin n → ℝ} (hx : x ∈ chamber n) (v : Fin n → ℝ) :
    fderiv ℝ free x v = 2 * variation (extend x) (momentB (extend x)) (tangent v) := by
  have he : StrictMono (extend x) := hx
  have h := hasDerivAt_restrict_line (x := x) (v := v) (t := 0) (chamber_open n)
    ((free_smooth n).of_le (by norm_num)) (by simpa using hx)
  simp only [zero_smul, add_zero, free, extend_line] at h
  exact h.unique (objective_deriv he.injective (extend_left x) (extend_right x) (tangent v)
    (tangent_left v) (tangent_right v))


theorem stationary_iff {x : Fin n → ℝ} (hx : x ∈ chamber n) :
    Stationary (extend x) (momentB (extend x)) 0 (Fin.last (n+1)) ↔
    fderiv ℝ free x = 0 := by
  constructor
  · intro h
    ext v
    rw [free_derivative hx, h _ (tangent_left v) (tangent_right v), mul_zero]
    rfl
  · intro h u hul hur
    obtain ⟨v, rfl⟩ := exists_tangent hul hur
    have e := free_derivative hx v
    rw [h, zero_apply] at e
    linarith

theorem free_second_pos (x : Fin n → ℝ) (hx : x ∈ chamber n) (h : fderiv ℝ free x = 0)
    (v : Fin n → ℝ) (hv : v ≠ 0) :
    0 < deriv (deriv (fun t : ℝ => free (x + t • v))) 0 := by
  simp only [free, extend_line]
  exact critical_pos hx (extend_left x) (extend_right x) ((stationary_iff hx).mpr h)
    _ (tangent_left v) (tangent_right v) (tangent_ne hv)

theorem free_unique (n : ℕ) : ∃! x, x ∈ chamber n ∧ ∀ y ∈ chamber n, free x ≤ free y :=
  unique_minimum_of_second_variation_pos (chamber_open n) (chamber_convex n) (chamber_nonempty n)
    (free_smooth n) (chamber_sublevel n) free_second_pos

theorem critical_unique (n : ℕ) :
    {x | x ∈ chamber n ∧ fderiv ℝ free x = 0}.Subsingleton :=
  stationary_subsingleton (chamber_open n) (chamber_convex n)
    ((free_smooth n).of_le (by norm_num)) (chamber_sublevel n)
    fun x hx h0 => strict_minimum_of_second_variation_pos (chamber_open n) (free_smooth n)
      hx h0 (free_second_pos x hx h0)

theorem free_min_iff {x : Fin n → ℝ} (hx : x ∈ chamber n) :
    (∀ y ∈ chamber n, free x ≤ free y) ↔ fderiv ℝ free x = 0 := by
  have aux {w} (hw : w ∈ chamber n) (hm : ∀ y ∈ chamber n, free w ≤ free y) :
      fderiv ℝ free w = 0 :=
    ((show IsMinOn free (chamber n) w from fun _ hy => hm _ hy).isLocalMin
      ((chamber_open n).mem_nhds hw)).fderiv_eq_zero
  refine ⟨aux hx, fun he => ?_⟩
  obtain ⟨w, ⟨hw, hm⟩, _⟩ := free_unique n
  have ew : x = w := critical_unique n ⟨hx, he⟩ ⟨hw, aux hw hm⟩
  exact ew.symm ▸ hm

end Nodes1131
