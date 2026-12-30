import Hessian
import Energy
import Second1131
import MomentLink
import PairComparison
import FrameExists
import ChamberCompact

/-! Strict positivity of the Hessian on all free coordinates at any critical point. -/
noncomputable section
namespace Nodes1131
variable {ι Z : Type*} [Fintype ι] [DecidableEq ι] [Fintype Z]
    {x : ι → ℝ} {z : Z → ℝ} {l r : ι}

theorem Frame.critical_pos [Nonempty Z] (f : Frame x z l r) (hl : x l = -1) (hr : x r = 1)
    (hs : Stationary x (momentB x) l r)
    (u : ι → ℝ) (hul : u l = 0) (hur : u r = 0) (hu : u ≠ 0) :
    0 < deriv (deriv (fun t => objective (line x u t))) 0 := by
  have hm (i) : 0 < mu x (momentB x) i := by
    have h := momentC_pos x i
    rw [momentC_mu f.nodes hl hr i] at h
    linarith
  have hk : 0 < (∑ i, nodeQ x i * mu x (momentB x) i) / (x r - x l) := by
    have : Nonempty ι := ⟨l⟩
    exact div_pos (Finset.sum_pos (fun i _ => mul_pos (nodeQ_pos f.nodes i) (hm i))
      Finset.univ_nonempty) (by rw [hl, hr]; norm_num)
  have h₁ := f.first hs
  have h₂ := f.second h₁ (momentC_endpoint f.nodes hl hr)
  have hp := f.ellpos h₁ hk hm
  have hv := f.nupos h₂ hp
  have hq := f.criticalMoment (cardinalUpper f f.expansions h₂ hp hv)
  rw [hessian_eq f.nodes hl hr u hul hur]
  exact f.energy_pos _ u hul hur hu hp fun _ _ hij =>
    orderedPair f f.expansions h₂ hp hv hq hij

theorem critical_pos {n : ℕ} {y : Fin (n+2) → ℝ} (hy : StrictMono y)
    (hl : y 0 = -1) (hr : y (Fin.last (n+1)) = 1)
    (hs : Stationary y (momentB y) 0 (Fin.last (n+1)))
    (u : Fin (n+2) → ℝ) (hul : u 0 = 0) (hur : u (Fin.last (n+1)) = 0) (hu : u ≠ 0) :
    0 < deriv (deriv (fun t => objective (line y u t))) 0 := by
  obtain ⟨_, f⟩ := exists_frame hy
  exact f.critical_pos hl hr hs u hul hur hu

end Nodes1131
