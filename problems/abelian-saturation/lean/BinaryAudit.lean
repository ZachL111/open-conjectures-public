import BinarySolution
import Mathlib.Data.Finset.Sigma
open Finset BinarySaturation

namespace BinaryAudit

def vector (w : ℕ → Fin 2) (s d : ℕ) : ℕ × ℕ :=
  (((range d).filter fun i => w (s+i) = 0).card,
   ((range d).filter fun i => w (s+i) = 1).card)

def factors (w : ℕ → Fin 2) (a n : ℕ) : Finset (ℕ × ℕ) :=
  (((range n ×ˢ Icc 1 n).filter fun p => p.1+p.2 ≤ n).image
    fun p => vector w (a+p.1) p.2)

theorem vector_eq (w : Word) (s d : ℕ) :
    vector w s d = (d - ones w s d, ones w s d) := by
  have h₁ : ((range d).filter fun i => w (s+i) = 1).card = ones w s d := by
    rw [card_filter, ones]
    apply sum_congr rfl
    intro i _
    exact (show ∀ x : Fin 2, (if x = 1 then 1 else 0) = x.val by decide) _
  have h₂ : ((range d).filter fun i => w (s+i) = 0).card + ones w s d = d := by
    rw [card_filter, ones, ← sum_add_distrib]
    convert (show (∑ _ ∈ range d, (1 : ℕ)) = d by simp) using 1
    apply sum_congr rfl
    intro i _
    exact (show ∀ x : Fin 2, (if x = 0 then 1 else 0) + x.val = 1 by decide) _
  rw [vector, h₁, show ((range d).filter fun i => w (s+i) = 0).card = d - ones w s d by omega]

theorem score_is_count (w : Word) (a n : ℕ) :
    score w a n = (factors w a n).card := by
  let choices : ℕ → Finset ℕ := fun t => values w a n (t+1)
  have valid (t v : ℕ) (hv : v ∈ choices t) : v ≤ t+1 := by
    obtain ⟨i,_,rfl⟩ := (values_iff ..).mp hv
    exact ones_le ..
  change (∑ t ∈ range n, (choices t).card) = _
  rw [← card_sigma (σ:= fun _ => ℕ)]
  apply card_bij (fun p _ => (p.1+1-p.2,p.2))
  · rintro ⟨t,v⟩ hp
    obtain ⟨ht,hv⟩ := mem_sigma.mp hp
    change v ∈ values w a n (t+1) at hv
    obtain ⟨i,hi,rfl⟩ := (values_iff ..).mp hv
    refine mem_image.mpr ⟨(i,t+1),?_,vector_eq w (a+i) (t+1)⟩
    simp only [mem_filter, mem_product, mem_range, mem_Icc]
    omega
  · rintro ⟨t,u⟩ ht ⟨r,v⟩ hr he
    have hu := valid t u (mem_sigma.mp ht).2
    have hv := valid r v (mem_sigma.mp hr).2
    simp only [Prod.mk.injEq] at he
    have e₁ : t = r := by omega
    have e₂ : u = v := by omega
    subst r v
    rfl
  · intro b hb
    obtain ⟨⟨i,d⟩,hp,rfl⟩ := mem_image.mp hb
    simp only [mem_filter, mem_product, mem_range, mem_Icc] at hp
    refine ⟨⟨d-1,ones w (a+i) d⟩,?_,?_⟩
    · apply mem_sigma.mpr
      refine ⟨mem_range.mpr (by dsimp; omega),?_⟩
      change ones w (a+i) d ∈ values w a n (d-1+1)
      rw [show d-1+1=d by omega]
      exact (values_iff ..).mpr ⟨i,by omega,rfl⟩
    · dsimp
      rw [vector_eq, show d-1+1=d by omega]

theorem explicit_criterion (f : ℕ → ℝ) (hm : Monotone f) (hf : ∀ n, 0 ≤ f n) :
    (∃ w : ℕ → Fin 2, ∃ c : ℝ, 0 < c ∧ ∀ a n : ℕ, 0 < n →
       c * f n ≤ ((factors w a n).card : ℝ)) ↔
    Summable (fun k : ℕ => f (2^k) / ((2:ℝ)^k)^2) := by
  simp_rw [← score_is_count]
  exact exact_criterion f hm hf

end BinaryAudit
#print axioms BinaryAudit.explicit_criterion
