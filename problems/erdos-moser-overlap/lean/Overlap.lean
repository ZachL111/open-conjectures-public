import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Ring

/-! The two modular lifts. The hypothesis with E records the exact integer
Taylor remainder of the polynomial on replacing a by c + g L. -/
namespace MoserOverlap

-- In the pair case C = c² R and N = c R L.
theorem pair_lift {g C N J K M V E : ℤ}
    (hg : 0 < g)
    (heq : C*(J+g*V-J) =
       g*(C*K-(J+g*V)^2-N*(J+g*V))+g^2*C*M+g^3*E) :
    ∃ T : ℤ, C*V - (C*K-J^2-N*J) = g*T ∧
      g ∣ C*T - (C^2*M-(2*J+N)*(C*K-J^2-N*J)) := by
  let T := C*M - (2*J+N)*V + g*(E-V^2)
  have ht : C*V - (C*K-J^2-N*J) = g*T := by
    apply mul_left_cancel₀ (ne_of_gt hg)
    calc
      _ = C*(J+g*V-J) - g*(C*K-J^2-N*J) := by ring
      _ = _ := by rw [heq]; unfold T; ring
  refine ⟨T,ht,C*(E-V^2)-(2*J+N)*T,?_⟩
  calc
    _ = g*C*(E-V^2) - (2*J+N)*(C*V-(C*K-J^2-N*J)) := by unfold T; ring
    _ = _ := by rw [ht]; ring

theorem triple_lift {g y c D R B W L h E A : ℤ}
    (hg : 0 < g) (hfirst : c*R*y=D*B)
    (heq : R*y*(g*y+A)*(D*(c+g*L)+g*y*(g*y+A)) =
       A*D^2*(B+g*W*L*h+g^2*E)) :
    g ∣ R*y*(A*D*L+(D*c+A^2)*y)-A*D^2*W*h*L := by
  refine ⟨A*D^2*E-R*y*(D*L*y+2*A*y^2+g*y^3), ?_⟩
  apply mul_left_cancel₀ (ne_of_gt hg)
  calc
    _ = R*y*(g*y+A)*(D*(c+g*L)+g*y*(g*y+A))
      - A*D^2*(B+g*W*L*h+g^2*E) - A*D*(c*R*y-D*B)
      + g^2*(A*D^2*E-R*y*(D*L*y+2*A*y^2+g*y^3)) := by ring
    _ = _ := by rw [heq,hfirst]; ring

#print axioms pair_lift
#print axioms triple_lift
end MoserOverlap
