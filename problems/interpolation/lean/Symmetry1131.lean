import Objective
import Mathlib.Data.Finset.Sort

noncomputable section
namespace Nodes1131
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem permCard (x : ι → ℝ) (σ : Equiv.Perm ι) (i : ι) (t : ℝ) :
    cardPoly (x ∘ σ) i t = cardPoly x (σ i) t := by
  have hm : (univ.erase i).map σ.toEmbedding = univ.erase (σ i) := by
    rw [map_erase, Equiv.toEmbedding_apply, map_univ_equiv]
  unfold cardPoly omitP
  rw [← hm, prod_map, prod_map]
  rfl

theorem integralSum_perm (x : ι → ℝ) (σ : Equiv.Perm ι) :
    integralSum (x ∘ σ) = integralSum x := by
  apply intervalIntegral.integral_congr
  intro t _
  simpa only [permCard] using Equiv.sum_comp σ (fun k => cardPoly x k t ^ 2)

private theorem negCard (x : ι → ℝ) (i : ι) (t : ℝ) :
    cardPoly (-x) i t = cardPoly x i (-t) := by
  unfold cardPoly omitP
  rw [← prod_div_distrib, ← prod_div_distrib]
  apply prod_congr rfl
  intro j _
  simp only [Pi.neg_apply]
  rw [show t - -x j = -(-t - x j) by ring, show -x i - -x j = -(x i - x j) by ring,
    neg_div_neg_eq]

theorem integralSum_neg (x : ι → ℝ) : integralSum (-x) = integralSum x := by
  unfold integralSum
  simp_rw [negCard]
  simpa only [neg_neg] using
    intervalIntegral.integral_comp_neg (a := (-1 : ℝ)) (b := 1)
      (fun t => ∑ i, cardPoly x i t ^ 2)

variable {n : ℕ}

/-- Every injective tuple admits an increasing ordering. -/
theorem sortedPerm {x : Fin n → ℝ} (hx : Function.Injective x) :
    ∃ σ : Equiv.Perm (Fin n), StrictMono (x ∘ σ) := by
  let s := univ.image x
  have hs : s.card = n := (card_image_of_injective univ hx).trans (by simp)
  let y := s.orderEmbOfFin hs
  have hxy : ∀ i, ∃ j, x j = y i := by
    intro i
    obtain ⟨j,_,hj⟩ := mem_image.mp (s.orderEmbOfFin_mem hs i)
    exact ⟨j,hj⟩
  choose g hg using hxy
  have hg' : Function.Injective g := by
    intro i j hij
    exact y.injective (by rw [← hg, ← hg, hij])
  let σ := Equiv.ofBijective g ((Fintype.bijective_iff_injective_and_card g).mpr ⟨hg', rfl⟩)
  refine ⟨σ, ?_⟩
  have he : x ∘ σ = y := funext hg
  rw [he]
  exact y.strictMono

/-- Reflection about zero followed by reversal preserves strict order,
the admissible interval, and the integral. -/
theorem orderedSymmetry {x : Fin n → ℝ} (hx : StrictMono x)
    (hI : ∀ i, x i ∈ Set.Icc (-1) 1)
    (unique : ∀ y : Fin n → ℝ, StrictMono y → (∀ i, y i ∈ Set.Icc (-1) 1) →
      integralSum y = integralSum x → y = x) :
    ∀ i, x i = -x i.rev := by
  let y := -(x ∘ Fin.revPerm)
  have hmono : StrictMono y := by
    intro i j hij
    exact neg_lt_neg (hx (Fin.rev_lt_rev.mpr hij))
  have hI' : ∀ i, y i ∈ Set.Icc (-1) 1 := by
    intro i
    have h := hI i.rev
    change -1 ≤ -x i.rev ∧ -x i.rev ≤ 1
    constructor <;> linarith [h.1, h.2]
  have he : integralSum y = integralSum x := (integralSum_neg _).trans (integralSum_perm _ _)
  exact fun i => congrFun (unique y hmono hI' he).symm i

/-- An ordered minimizer unique among ordered configurations gives all
unordered minimizers, with equality exactly on its permutation orbit. -/
theorem unorderedMinimum {x : Fin n → ℝ}
    (minimum : ∀ y : Fin n → ℝ, StrictMono y → (∀ i, y i ∈ Set.Icc (-1) 1) →
      integralSum x ≤ integralSum y)
    (unique : ∀ y : Fin n → ℝ, StrictMono y → (∀ i, y i ∈ Set.Icc (-1) 1) →
      integralSum y = integralSum x → y = x)
    (y : Fin n → ℝ) (hy : Function.Injective y) (hI : ∀ i, y i ∈ Set.Icc (-1) 1) :
    integralSum x ≤ integralSum y ∧
      (integralSum y = integralSum x ↔ ∃ σ : Equiv.Perm (Fin n), y = x ∘ σ) := by
  obtain ⟨σ,hs⟩ := sortedPerm hy
  have hI' : ∀ i, (y ∘ σ) i ∈ Set.Icc (-1) 1 := fun i => hI (σ i)
  have hp := integralSum_perm y σ
  refine ⟨(minimum _ hs hI').trans_eq hp, ?_, ?_⟩
  · intro he
    have hx := unique _ hs hI' (hp.trans he)
    refine ⟨σ.symm, ?_⟩
    funext i
    simpa using congrFun hx (σ.symm i)
  · rintro ⟨τ,rfl⟩
    exact integralSum_perm x τ

theorem unorderedEmbedding {x : Fin n → ℝ}
    (minimum : ∀ y : Fin n → ℝ, StrictMono y → (∀ i, y i ∈ Set.Icc (-1) 1) →
      integralSum x ≤ integralSum y)
    (unique : ∀ y : Fin n → ℝ, StrictMono y → (∀ i, y i ∈ Set.Icc (-1) 1) →
      integralSum y = integralSum x → y = x)
    (y : Fin n ↪ ℝ) (hI : ∀ i, y i ∈ Set.Icc (-1) 1) :
    integralSum x ≤ integralSum y ∧
      (integralSum y = integralSum x ↔ ∃ σ : Equiv.Perm (Fin n), (y : Fin n → ℝ) = x ∘ σ) :=
  unorderedMinimum minimum unique y y.injective hI

#print axioms orderedSymmetry
#print axioms unorderedMinimum
end Nodes1131
end
