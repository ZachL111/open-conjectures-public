import Nodes

noncomputable section
namespace Nodes1131
open Finset
variable {ι Z : Type*} [Fintype ι] [Fintype Z]
variable {x : ι → ℝ} {z : Z → ℝ} {l r : ι} {lam : Z → ℝ} {nu : ℝ}

/-- The normalized four-moment hypothesis. There is no condition when j is
the last critical point in the direction from i to j. -/
def CriticalMoment (x : ι → ℝ) (z : Z → ℝ) (l r : ι) : Prop :=
  ∀ i j : Z, i ≠ j → (∃ k, 1 < (z k - z i) / (z j - z i)) →
    let d := z j - z i
    let b := if z i < z j then x r else x l
    let γ := d / (b - z j)
    let η := γ / (1 + γ)
    let v := fun k => d * vel x (z i) k
    let N := ∑ k, v k ^ 2
    let p := (∑ k, v k ^ 3) / N
    let L := N - (∑ k, v k ^ 4) / N
    0 < (2 - η) * L + (1 - η) * p ^ 2 - (2 + η) * p - 1 - 2 * η

end Nodes1131
end
