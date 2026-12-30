import CubeForm
/-!
An explicit change to symplectic coordinates. The strictly triangular
part splits the alternating matrix of ones off the diagonal.
-/

namespace Eventown
variable {d : ℕ}

def tri (x : Cube d) : Cube d := fun i => ∑ j, if j < i then x j else 0

lemma tri_term (x y : Cube d) :
    dot (tri x) y + dot x (tri y) + dot x y = par x * par y := by
  have h1 : dot (tri x) y = ∑ i, ∑ j, if i < j then x i * y j else 0 := by
    unfold dot tri
    rw [Finset.sum_comm]
    simp [Finset.sum_mul,ite_mul]
  have h2 : dot x (tri y) = ∑ i, ∑ j, if j < i then x i * y j else 0 := by
    simp [dot,tri,Finset.mul_sum,mul_ite]
  have h3 : dot x y = ∑ i, ∑ j, if i = j then x i * y j else 0 := by simp [dot]
  rw [h1,h2,h3,par,par,Finset.sum_mul]
  simp only [Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rcases lt_trichotomy i j with h|h|h
  · simp [h,not_lt_of_ge h.le,h.ne]
  · simp [h]
  · simp [h,not_lt_of_ge h.le,h.ne']

def plane (x y : Cube d) : Cube (d+d) :=
  Fin.append (x + tri y) (x + tri y + y)

lemma plane_inj {x y u v : Cube d} (h : plane x y = plane u v) : x = u ∧ y = v := by
  have he := (Fin.appendEquiv (α := Bit) d d).injective
    (a₁ := (x + tri y,x + tri y + y)) (a₂ := (u + tri v,u + tri v + v)) h
  obtain ⟨h₁,h₂⟩ := Prod.mk.inj he
  rw [h₁] at h₂
  have hv := add_left_cancel h₂
  rw [hv] at h₁
  exact ⟨add_right_cancel h₁,hv⟩

lemma plane_par (x y : Cube d) : par (plane x y) = par y := by
  have h (a b : Cube d) : par (Fin.append a b) = par a + par b := by
    unfold par
    rw [Fin.sum_univ_add]
    simp only [Fin.append_left,Fin.append_right]
  rw [plane,h,par_add (x + tri y),← add_assoc,bit_add_self,zero_add]

lemma plane_alt (x y u v : Cube d) :
    alt (plane x y) (plane u v) = dot x v + dot u y := by
  have h (a b : Cube d) :
      dot (Fin.append a (a + y)) (Fin.append b (b + v)) =
        dot a v + dot b y + dot y v := by
    have he : dot (Fin.append a (a + y)) (Fin.append b (b + v)) =
        dot a b + dot (a+y) (b+v) := by
      unfold dot
      rw [Fin.sum_univ_add]
      simp only [Fin.append_left,Fin.append_right]
    rw [he,dot_add,dot_add_right,dot_add_right,dot_comm y b,
      ← add_assoc,← add_assoc,← add_assoc,bit_add_self,zero_add]
  rw [alt,plane_par,plane_par,plane,plane,h,dot_add,dot_add,dot_comm (tri v) y]
  calc
    _ = dot x v + dot u y + ((dot (tri y) v + dot y (tri v) + dot y v) + par y * par v) := by
      ring
    _ = _ := by rw [tri_term,bit_add_self,add_zero]

@[simp] lemma plane_zero : plane (0 : Cube d) 0 = 0 := by
  have ht : tri (0 : Cube d) = 0 := by ext; simp [tri]
  rw [plane,ht,zero_add,zero_add]
  ext i
  exact Fin.addCases (motive := fun j : Fin (d+d) =>
    Fin.append (0 : Cube d) 0 j = 0) (fun k => Fin.append_left ..)
      (fun k => Fin.append_right ..) i

end Eventown
