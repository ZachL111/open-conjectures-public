import Boolean.QFactorial

/-!
# The Boolean factorial ratio of Chen and Wang

Question following equation (8), §6.1 of X. Chen and J. Wang (Minnesota, 2012).
The main theorem is `CWBoolean.chen_wang`. The intermediate result on general
products is the sufficient direction of Landau's criterion at reciprocal integers.
-/

namespace CWBoolean
open Finset

variable {α β : Type*}

private lemma valuations (A : Finset α) (f : α → ℕ) {p b : ℕ}
    (hp : p.Prime) (hb : (∑ i ∈ A, Nat.log p (f i)) < b) :
    (∏ i ∈ A, (f i).factorial).factorization p =
      ∑ k ∈ Ico 1 b, ∑ i ∈ A, f i / p ^ k := by
  rw [Nat.factorization_prod_apply (fun i _ => Nat.factorial_ne_zero (f i)), sum_comm]
  apply sum_congr rfl
  intro i hi
  have h := single_le_sum (f := fun i => Nat.log p (f i)) (fun j _ => Nat.zero_le _) hi
  exact Nat.factorization_factorial hp (h.trans_lt hb)

lemma factorial_products (A : Finset α) (B : Finset β) (f : α → ℕ) (g : β → ℕ)
    (hf : ∀ d : ℕ, 0 < d → (∑ i ∈ A, f i / d) ≤ ∑ j ∈ B, g j / d) :
    (∏ i ∈ A, (f i).factorial) ∣ ∏ j ∈ B, (g j).factorial := by
  apply (Nat.factorization_le_iff_dvd
    (prod_ne_zero_iff.mpr fun _ _ => Nat.factorial_ne_zero _)
    (prod_ne_zero_iff.mpr fun _ _ => Nat.factorial_ne_zero _)).mp
  intro p
  by_cases hp : Nat.Prime p
  · let b := (∑ i ∈ A, Nat.log p (f i)) + (∑ j ∈ B, Nat.log p (g j)) + 1
    rw [valuations A f hp (b := b) (by unfold b; omega),
        valuations B g hp (b := b) (by unfold b; omega)]
    exact sum_le_sum fun k _ => hf (p ^ k) (pow_pos hp.pos _)
  · rw [Nat.factorization_eq_zero_of_not_prime _ hp]
    exact Nat.zero_le _

theorem subsets_dvd [DecidableEq α] (I : Finset α) (hI : I.Nonempty) (a : α → ℕ) :
    (∏ S ∈ I.powerset, (∑ i ∈ S, a i).factorial) ∣
      ∏ i ∈ I, (2 ^ (I.card - 1) * a i).factorial :=
  factorial_products I.powerset I (fun S => ∑ i ∈ S, a i)
    (fun i => 2 ^ (I.card - 1) * a i) fun _ hb => nat_floor_bound hI hb a

/-- The exact divisibility with the empty subset excluded. -/
theorem chen_wang (n : ℕ) (hn : 0 < n) (a : Fin n → ℕ) :
    (∏ S ∈ (univ : Finset (Fin n)).powerset.erase ∅, (∑ i ∈ S, a i).factorial) ∣
      ∏ i : Fin n, (2 ^ (n - 1) * a i).factorial := by
  let I : Finset (Fin n) := univ
  have hI : I.Nonempty := ⟨⟨0, hn⟩, mem_univ _⟩
  have h := subsets_dvd I hI a
  rw [← mul_prod_erase I.powerset (fun S => (∑ i ∈ S, a i).factorial)
    (show ∅ ∈ I.powerset by simp)] at h
  simpa only [I, sum_empty, Nat.factorial_zero, one_mul, card_univ, Fintype.card_fin] using h

end CWBoolean

#check CWBoolean.nat_floor_bound
#check CWBoolean.chen_wang
#print axioms CWBoolean.chen_wang
#check CWBoolean.chen_wang_q
#print axioms CWBoolean.chen_wang_q
