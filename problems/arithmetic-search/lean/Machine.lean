import Strip

/-!
Small certificates for classes of ordered row pairs. No soundness is required
of the program proposing the classes. The kernel checks the terminal flag
and every legal transition including multiplicity for every pair of rows.
-/

namespace Strip

structure Machine (R : Type) where
  size : Nat
  label : Option R → R → Nat
  next : Nat → List Nat
  final : Nat → Nat

namespace Machine

open Model
variable {R : Type} (T : Machine R) (M : Model R)

-- Structural recursion keeps the permutation check kernel-computable.
def place (i : Nat) : List Nat → List Nat
  | [] => [i]
  | j::l => if i ≤ j then i::j::l else j::place i l

def arrange : List Nat → List Nat
  | [] => []
  | i::l => place i (arrange l)

private theorem place_perm (i : Nat) (xs : List Nat) : (place i xs).Perm (i::xs) := by
  induction xs with
  | nil => exact .refl _
  | cons j l ih =>
    rw [place]
    split
    · exact .refl _
    · exact .trans (.cons j ih) (.swap i j l)

private theorem arrange_perm (xs : List Nat) : (arrange xs).Perm xs := by
  induction xs with
  | nil => exact .refl _
  | cons i l ih => exact .trans (place_perm i (arrange l)) (.cons i ih)

def test (t : Option R) : Bool :=
  M.rows.all fun r =>
    let i := T.label t r
    decide (i < T.size) &&
    decide (T.final i = if M.ok t r none then 1 else 0) &&
    decide (T.next i = arrange ((M.nextRows t r).map (T.label (some r))))

def Sound := ∀ t, T.test M t = true

def count : Nat → Nat → Nat
  | 0, i => T.final i
  | n+1, i => sm (count n) (T.next i)

def total (n : Nat) : Nat := sm (fun r => T.count n (T.label none r)) M.rows

private theorem perm_sum (f : Nat → Nat) {xs ys : List Nat} (h : xs.Perm ys) :
    sm f xs = sm f ys := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [sm, ih]
  | swap _ _ _ => simp only [sm]; omega
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

variable {T : Machine R} {M : Model R}

theorem data (h : T.Sound M) (t : Option R) (r : R) :
    T.label t r < T.size ∧
    T.final (T.label t r) = (if M.ok t r none then 1 else 0) ∧
    T.next (T.label t r) = arrange ((M.nextRows t r).map (T.label (some r))) := by
  have hw := List.all_eq_true.mp (h t) r (M.complete r)
  simpa only [Bool.and_eq_true, decide_eq_true_eq, and_assoc] using hw

theorem counts (h : T.Sound M) (n : Nat) (t : Option R) (r : R) :
    M.tails n t r = T.count n (T.label t r) := by
  induction n generalizing t r with
  | zero => exact (data h t r).2.1.symm
  | succ n ih =>
    rw [tails, count, (data h t r).2.2, perm_sum _ (arrange_perm _),
      sm_sum, sm_sum, List.map_map]
    apply congrArg List.sum
    apply List.map_congr_left
    exact fun s _ => ih (some r) s

theorem totals (h : T.Sound M) (n : Nat) : M.total n = T.total M n := by
  rw [Model.total, total, sm_sum]
  apply congrArg List.sum
  apply List.map_congr_left
  exact fun r _ => counts h n none r

def identity (T : Machine R) (L U : Terms) (b : Nat) : Bool :=
  (List.range T.size).all fun i =>
    decide (linear L (fun j => T.count (b+j) i) = linear U (fun j => T.count (b+j) i))

theorem transfer (h : T.Sound M) {L U : Terms} {b : Nat} (e : T.identity L U b = true) :
    M.checkState L U b = true := by
  apply List.all_eq_true.mpr
  intro t _
  apply List.all_eq_true.mpr
  intro r _
  simp only [counts h]
  exact List.all_eq_true.mp e (T.label t r) (List.mem_range.mpr (data h t r).1)

end Machine
end Strip
