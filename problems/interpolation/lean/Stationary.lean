import Spectral1131

noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

def slope (x u : ι → ℝ) (i j : ι) : ℝ := (u i - u j) / (x i - x j)

def varRow (x b u : ι → ℝ) (i : ι) : ℝ :=
  ∑ j, medge x b i j * slope x u i j

def variation (x b u : ι → ℝ) : ℝ :=
  ∑ i, nodeQ x i * varRow x b u i

def Stationary (x b : ι → ℝ) (l r : ι) : Prop :=
  ∀ u, u l = 0 → u r = 0 → variation x b u = 0

theorem omitNe (f : Function.Injective x) (i : ι) :
    omitP x i (x i) ≠ 0 := by
  refine Finset.prod_ne_zero_iff.mpr ?_
  intro j hj
  exact sub_ne_zero.mpr (f.ne (Finset.mem_erase.mp hj).1.symm)

theorem nodeQ_pos (f : Function.Injective x) (i : ι) : 0 < nodeQ x i := by
  exact one_div_pos.mpr (sq_pos_of_ne_zero (omitNe f i))

omit [DecidableEq ι] in
theorem adjusted (hx : Function.Injective x) (b u : ι → ℝ) (l : ι) (c : ℝ) (i : ι) :
    varRow x b (fun a => u a - u l - c * (x a - x l)) i =
    varRow x b u i - c * mu x b i := by
  unfold varRow mu
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  by_cases h : i = j
  · simp [h, medge]
  unfold slope
  have hg := sub_ne_zero.mpr (hx.ne h)
  field_simp
  ring

theorem Stationary.value {b : ι → ℝ} (hs : Stationary x b l r)
    (hx : Function.Injective x) (hl : x l < x r) (u : ι → ℝ) :
    variation x b u =
    ((∑ i, nodeQ x i * mu x b i)/(x r - x l)) * (u r - u l) := by
  let c := (u r - u l) / (x r - x l)
  have he := hs (fun a => u a - u l - c * (x a - x l)) (by simp)
    (by simp [c, (sub_pos.mpr hl).ne'])
  unfold variation at he
  simp_rw [adjusted hx b u l c, mul_sub, mul_left_comm (nodeQ x _) c] at he
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum] at he
  unfold variation
  rw [sub_eq_zero.mp he]
  dsimp [c]
  ring

omit [DecidableEq ι] in
theorem Frame.varRow (f : Frame x z l r) (b : ι → ℝ) (j : Z) (i : ι) :
    Nodes1131.varRow x b (vel x (z j)) i =
      (mu x b i - ell x b (z j)) * vel x (z j) i ^ 2 := by
  have e := f.lapM b i j
  rw [lap] at e
  have g := congrArg (fun y => y * vel x (z j) i) e
  rw [Finset.sum_mul, mul_assoc, ← sq] at g
  rw [sub_mul, ← g, mu, Finset.sum_mul, ← Finset.sum_sub_distrib, Nodes1131.varRow]
  refine Finset.sum_congr rfl ?_
  intro k _
  by_cases hk : i = k
  · simp [hk,medge]
  have h : slope x (vel x (z j)) i k = vel x (z j) i * vel x (z j) k := by
    unfold slope
    rw [f.veldiff]
    have hd := sub_ne_zero.mpr (f.nodes.ne hk)
    field_simp
  rw [h]
  ring


theorem Frame.first (f : Frame x z l r) {b : ι → ℝ} (hs : Stationary x b l r) :
    First x z l r b ((∑ i, nodeQ x i * mu x b i)/(x r - x l)) := by
  intro j
  have h := hs.value f.nodes ((f.inside j).1.trans (f.inside j).2) (vel x (z j))
  have hh : variation x b (vel x (z j)) =
      (∑ i, nodeQ x i * mu x b i * vel x (z j) i ^ 2) -
       ell x b (z j) * gramQ x (z j) (z j) := by
    unfold variation gramQ
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl ?_
    intro i _
    rw [f.varRow]
    ring
  rw [hh] at h
  unfold endD
  rw [show 1/(z j-x l) = vel x (z j) l from rfl, show 1/(z j-x r) = vel x (z j) r from rfl]
  linear_combination -h

theorem Frame.mu_eq (f : Frame x z l r) (b : ι → ℝ) (i : ι) :
    mu x b i = ∑ j, ell x b (z j) * (mass x (z j) * vel x (z j) i^2) := by
  have h := f.spectral b i i
  rw [if_pos rfl] at h
  rw [h]
  exact Finset.sum_congr rfl fun j _ => by ring


omit [DecidableEq ι] in
theorem Frame.dpos (f : Frame x z l r) (j : Z) : 0 < endD (x l) (x r) (z j) := by
  have h := f.inside j
  exact sub_pos.mpr (lt_trans (one_div_neg.mpr (sub_neg.mpr h.2))
    (one_div_pos.mpr (sub_pos.mpr h.1)))

theorem Frame.ellpos (f : Frame x z l r) {b : ι → ℝ} {κ : ℝ}
    (h : First x z l r b κ) (hk : 0 < κ) (hb : ∀ i, 0 < mu x b i) (j : Z) :
    0 < ell x b (z j) := by
  have s : 0 < ell x b (z j) * gramQ x (z j) (z j) := by
    rw [h]
    refine add_pos_of_nonneg_of_pos (Finset.sum_nonneg ?_) (mul_pos hk (f.dpos j))
    intro i _
    exact mul_nonneg (mul_pos (nodeQ_pos f.nodes i) (hb i)).le (sq_nonneg _)
  have hq : 0 ≤ gramQ x (z j) (z j) := by
    exact Finset.sum_nonneg fun i _ => by
      rw [mul_assoc, ← sq]
      exact mul_nonneg (nodeQ_pos f.nodes i).le (sq_nonneg _)
  exact pos_of_mul_pos_left s hq

omit [DecidableEq ι] in
theorem Frame.nupos (f : Frame x z l r) [Nonempty Z] {lam : Z → ℝ} {nu : ℝ}
    (sec : Second x z l r lam nu) (hl : ∀ j, 0 < lam j) : 0 < nu := by
  obtain ⟨j, _, hm⟩ :=
    Finset.exists_max_image Finset.univ (fun j => invR x (z j)) Finset.univ_nonempty
  have hp : 0 < invR x (z j) := by
    apply one_div_pos.mpr
    apply sq_pos_of_ne_zero
    exact Finset.prod_ne_zero_iff.mpr fun i _ => sub_ne_zero.mpr (f.sep j i)
  apply pos_of_mul_pos_left (b := endD (x l) (x r) (z j)) _ (f.dpos j).le
  rw [← sec j]
  have hn : 0 < (Fintype.card ι : ℝ) := by rw [f.card]; positivity
  apply add_pos_of_pos_of_nonneg (div_pos (mul_pos (hl j) hp) hn)
  refine Finset.sum_nonneg fun k hk => mul_nonneg (mul_nonneg ?_ (add_pos (hl j) (hl k)).le)
    (sub_nonneg.mpr (hm k hk))
  exact div_nonneg (one_div_pos.mpr (f.pos k)).le (sq_nonneg _)
