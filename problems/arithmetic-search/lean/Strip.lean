import Std

/-!
A direct proof scheme for finite-row local tests. A strip is a list of rows.
The validity condition of a row may depend on the rows immediately above and
below it. No claim about these tests or about any recurrence is assumed.
-/

namespace Strip

structure Model (R : Type) where
  rows : List R
  complete : ∀ r, r ∈ rows
  unique : rows.Nodup
  ok : Option R → R → Option R → Bool

/-- Every cell may agree with at most half its neighbor list. -/
def okCell (x : Bool) (neighbors : List Bool) : Bool :=
  decide (2 * neighbors.count x ≤ neighbors.length)

namespace Model

variable {R : Type} (M : Model R)

def grids : Nat → List (List R)
  | 0 => [[]]
  | n+1 => M.rows.flatMap fun r => (grids n).map (r :: ·)

theorem mem_grids (n : Nat) (g : List R) : g ∈ M.grids n ↔ g.length = n := by
  induction n generalizing g with
  | zero => simp [grids]
  | succ n ih =>
    cases g with
    | nil => simp [grids]
    | cons r rs => simp [grids, M.complete, ih]

private theorem disjoint_blocks (rs : List R) (gs : List (List R))
    (hr : rs.Nodup) (hg : gs.Nodup) :
    (rs.flatMap fun r => gs.map (r :: ·)).Nodup := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    obtain ⟨hr, hrs⟩ := List.nodup_cons.mp hr
    rw [List.flatMap_cons, List.nodup_append]
    refine ⟨?_, ih hrs, ?_⟩
    · apply List.pairwise_map.mpr
      exact List.Pairwise.imp (fun ne eq => ne (List.cons.inj eq).2) hg
    · intro a ha b hb eq
      obtain ⟨x, _, rfl⟩ := List.mem_map.mp ha
      obtain ⟨y, hy, h⟩ := List.mem_flatMap.mp hb
      obtain ⟨z, _, rfl⟩ := List.mem_map.mp h
      exact hr ((List.cons.inj eq).1.symm ▸ hy)

theorem nodup_grids (n : Nat) : (M.grids n).Nodup := by
  induction n with
  | zero => simp [grids]
  | succ n ih => exact disjoint_blocks M.rows (M.grids n) M.unique ih

def valid (above : Option R) : List R → Bool
  | [] => true
  | r :: rs => M.ok above r rs.head? && valid (some r) rs

def solutions (n : Nat) : List (List R) := (M.grids n).filter (M.valid none)

theorem mem_solutions (n : Nat) (g : List R) :
    g ∈ M.solutions n ↔ g.length = n ∧ M.valid none g = true := by
  rw [solutions, List.mem_filter, mem_grids]

theorem nodup_solutions (n : Nat) : (M.solutions n).Nodup :=
  List.Pairwise.filter _ (M.nodup_grids n)

def a (n : Nat) : Nat := (M.solutions n).length / 2

def nextRows (t : Option R) (r : R) :=
  M.rows.filter (fun s => M.ok t r (some s))

def sm (f : R → Nat) : List R → Nat
  | [] => 0
  | s :: ss => f s + sm f ss

theorem sm_sum (f : R → Nat) (rs : List R) : sm f rs = (rs.map f).sum := by
  induction rs <;> simp_all [sm]

private theorem sm_filter (f : R → Nat) (p : R → Bool) (rs : List R) :
    sm f (rs.filter p) = (rs.map fun x => if p x then f x else 0).sum := by
  induction rs with
  | nil => rfl
  | cons x xs ih =>
    cases h : p x <;> simp [h, sm, ih]

def tails : Nat → Option R → R → Nat
  | 0, t, r => if M.ok t r none then 1 else 0
  | n+1, t, r =>
    sm (tails n (some r)) (M.nextRows t r)

private theorem tails_count (n : Nat) (t : Option R) (r : R) :
    ((M.grids n).filter (fun g => M.valid t (r :: g))).length = M.tails n t r := by
  induction n generalizing t r with
  | zero =>
    cases h : M.ok t r none <;> simp [grids, tails, valid, h]
  | succ n ih =>
    rw [grids, List.filter_flatMap, List.length_flatMap, tails, nextRows, sm_filter]
    apply congrArg List.sum
    apply List.map_congr_left
    intro s _
    rw [List.filter_map, List.length_map]
    cases h : M.ok t r (some s) <;> simp [Function.comp_def, valid, h]
    simpa only [valid] using ih (some r) s

/-- Index zero corresponds to one row. -/
def total (n : Nat) := (M.rows.map (M.tails n none)).sum

theorem count (n : Nat) : (M.solutions (n+1)).length = M.total n := by
  rw [solutions, grids, List.filter_flatMap, List.length_flatMap]
  apply congrArg List.sum
  apply List.map_congr_left
  intro r _
  rw [List.filter_map, List.length_map]
  exact M.tails_count n none r

def tops := none :: M.rows.map some

theorem all_tops (t : Option R) : t ∈ M.tops := by
  cases t <;> simp [tops, M.complete]

end Model

/-- A list of (coefficient, shift) pairs, all nonnegative.
Negative coefficients move to the left of the equality. -/
abbrev Terms := List (Nat × Nat)

def linear (ts : Terms) (f : Nat → Nat) : Nat :=
  (ts.map (fun p => p.1 * f p.2)).sum

theorem linear_add (ts : Terms) (f g : Nat → Nat) :
    linear ts (fun j => f j + g j) = linear ts f + linear ts g := by
  induction ts with
  | nil => simp [linear]
  | cons p ps ih =>
    unfold linear at *
    simp only [List.map_cons, List.sum_cons, ih]
    rw [Nat.mul_add]
    omega

theorem linear_zero (ts : Terms) : linear ts (fun _ => 0) = 0 := by
  induction ts with
  | nil => rfl
  | cons p ps ih =>
    unfold linear at *
    simp only [List.map_cons, List.sum_cons, ih]
    simp

theorem linear_scale (ts : Terms) (f : Nat → Nat) (k : Nat) :
    linear ts (fun j => k * f j) = k * linear ts f := by
  induction ts with
  | nil => simp [linear]
  | cons p ps ih =>
    unfold linear at *
    simp only [List.map_cons, List.sum_cons, ih, Nat.mul_add]
    rw [Nat.mul_left_comm p.1 k]

theorem linear_congr (ts : Terms) (f g : Nat → Nat)
    (h : ∀ p ∈ ts, f p.2 = g p.2) : linear ts f = linear ts g := by
  unfold linear
  apply congrArg List.sum
  apply List.map_congr_left
  intro p hp
  rw [h p hp]

/-- Any common linear identity on sequences persists when they are added. -/
theorem linear_rows {R : Type} (rs : List R) (F : Nat → R → Nat) (L U : Terms)
    (each : ∀ r, linear L (fun j => F j r) = linear U (fun j => F j r)) :
    linear L (fun j => Model.sm (F j) rs) = linear U (fun j => Model.sm (F j) rs) := by
  induction rs with
  | nil => simp [Model.sm, linear_zero]
  | cons r rs ih =>
    simp only [Model.sm]
    rw [linear_add, linear_add, each r, ih]

namespace Model

variable {R : Type} (M : Model R)

def checkState (L U : Terms) (b : Nat) : Bool :=
  M.tops.all fun t => M.rows.all fun r =>
    decide (linear L (fun j => M.tails (b+j) t r) = linear U (fun j => M.tails (b+j) t r))

theorem state (L U : Terms) (b : Nat) (h : M.checkState L U b = true)
    (n : Nat) (hn : b ≤ n) (t : Option R) (r : R) :
    linear L (fun j => M.tails (n+j) t r) = linear U (fun j => M.tails (n+j) t r) := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hn
  clear hn
  induction k generalizing t r with
  | zero =>
    have ht := List.all_eq_true.mp h t (M.all_tops t)
    exact of_decide_eq_true (List.all_eq_true.mp ht r (M.complete r))
  | succ k ih =>
    simp only [Nat.add_succ, Nat.succ_add, tails]
    exact linear_rows (M.nextRows t r) (fun j => M.tails (b+k+j) (some r)) L U (ih (some r))

theorem totals (L U : Terms) (b : Nat) (h : M.checkState L U b = true)
    (n : Nat) (hn : b ≤ n) :
    linear L (fun j => M.total (n+j)) = linear U (fun j => M.total (n+j)) := by
  simp only [total, ← sm_sum]
  exact linear_rows M.rows (fun j => M.tails (n+j) none) L U (M.state L U b h n hn none)

/-- d is the order, a0 the smallest shift n where the scalar recurrence
holds, b the first shift used by the state-level induction. -/
structure Certificate (d a0 b : Nat) (L U : Terms) : Prop where
  left : ∀ p ∈ L, p.2 < d
  right : ∀ p ∈ U, p.2 < d
  base : M.checkState ((1,d)::L) U b = true
  small : (List.range b).all (fun n =>
    decide (a0 ≤ n → M.total (n+d) + linear L (fun j => M.total (n+j)) =
            linear U (fun j => M.total (n+j)))) = true
  even : (List.range (a0+d)).all (fun j => decide (M.total j % 2 = 0)) = true

namespace Certificate
variable {M : Model R} {d a0 b : Nat} {L U : Terms}

theorem scalar (c : M.Certificate d a0 b L U) (n : Nat) (hn : a0 ≤ n) :
    M.total (n+d) + linear L (fun j => M.total (n+j)) =
    linear U (fun j => M.total (n+j)) := by
  by_cases h : b ≤ n
  · have hh := M.totals _ _ b c.base n h
    simpa only [linear, List.map_cons, List.sum_cons, Nat.one_mul] using hh
  · have hh := List.all_eq_true.mp c.small n (List.mem_range.mpr (by omega))
    exact of_decide_eq_true hh hn

theorem parity (c : M.Certificate d a0 b L U) (n : Nat) :
    M.total n = 2 * M.a (n+1) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    have ha : M.a (n+1) = M.total n / 2 := by rw [a, count]
    rw [ha]
    by_cases h : n < a0+d
    · have h0 : M.total n % 2 = 0 := of_decide_eq_true
        (List.all_eq_true.mp c.even n (List.mem_range.mpr h))
      omega
    · let k := n-d
      have ek : k+d=n := by unfold k; omega
      have scale (ts : Terms) (bound : ∀ p ∈ ts, p.2 < d) :
          linear ts (fun j => M.total (k+j)) = 2 * linear ts (fun j => M.a (k+j+1)) := by
        rw [← linear_scale]
        apply linear_congr
        intro p hp
        exact ih (k+p.2) (by have := bound p hp; omega)
      have h0 := c.scalar k (by omega)
      rw [ek, scale L c.left, scale U c.right] at h0
      omega

theorem recurrence (c : M.Certificate d a0 b L U) (n : Nat) (hn : a0 ≤ n) :
    M.a (n+d+1) + linear L (fun j => M.a (n+j+1)) =
    linear U (fun j => M.a (n+j+1)) := by
  have h := c.scalar n hn
  simp only [c.parity, linear_scale] at h
  omega

end Certificate
end Model
end Strip
