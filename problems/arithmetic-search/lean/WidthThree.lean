import Std

/-!
# A183304

R. H. Hardin's width-three grid sequence and its empirical recurrence
(https://oeis.org/A183304, Formula, viewed 2026-12-15).
This proof counts literal rows. No transfer matrix data are imported.
-/

namespace WidthThree

abbrev Row := Bool × Bool × Bool
abbrev Grid := List Row

/-- Column order is left, center, right. -/
def rows : List Row :=
  [(false,false,false), (false,false,true), (false,true,false), (false,true,true),
   (true,false,false), (true,false,true), (true,true,false), (true,true,true)]

theorem all_rows (r : Row) : r ∈ rows := by
  obtain ⟨x,y,z⟩ := r
  cases x <;> cases y <;> cases z <;> decide

def grids : Nat → List Grid
  | 0 => [[]]
  | n+1 => rows.flatMap fun r => (grids n).map (r :: ·)

theorem mem_grids (n : Nat) (g : Grid) : g ∈ grids n ↔ g.length = n := by
  induction n generalizing g with
  | zero => simp [grids]
  | succ n ih =>
    cases g with
    | nil => simp [grids]
    | cons r rs => simp [grids, all_rows, ih]

private theorem disjoint_blocks (rs : List Row) (gs : List Grid)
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

theorem nodup_grids (n : Nat) : (grids n).Nodup := by
  induction n with
  | zero => simp [grids]
  | succ n ih => exact disjoint_blocks rows (grids n) (by decide) ih

/-- A cell may agree with at most half of its existing neighbors. -/
def okCell (x : Bool) (neighbors : List Bool) : Bool :=
  decide (2 * neighbors.count x ≤ neighbors.length)

/-- Top and bottom boundaries omit the missing vertical neighbor. -/
def okRow (above : Option Row) (r : Row) (below : Option Row) : Bool :=
  let vertical := above.toList ++ below.toList
  okCell r.1 (r.2.1 :: vertical.map (·.1)) &&
  okCell r.2.1 (r.1 :: r.2.2 :: vertical.map (·.2.1)) &&
  okCell r.2.2 (r.2.1 :: vertical.map (·.2.2))

/-- Test every row, remembering its actual upper neighbor. -/
def valid (above : Option Row) : Grid → Bool
  | [] => true
  | r :: rs => okRow above r rs.head? && valid (some r) rs

def solutions (n : Nat) : List Grid := (grids n).filter (valid none)

theorem mem_solutions (n : Nat) (g : Grid) :
    g ∈ solutions n ↔ g.length = n ∧ valid none g = true := by
  rw [solutions, List.mem_filter, mem_grids]

theorem nodup_solutions (n : Nat) : (solutions n).Nodup :=
  List.Pairwise.filter _ (nodup_grids n)

/-- The sequence starts at height one. -/
def a (n : Nat) : Nat := (solutions n).length / 2

/-- Count completions with a prescribed current row and n further rows. -/
def tails : Nat → Option Row → Row → Nat
  | 0, t, r => if okRow t r none then 1 else 0
  | n+1, t, r =>
    (rows.map (fun s => if okRow t r (some s) then tails n (some r) s else 0)).sum

private theorem tails_count (n : Nat) (t : Option Row) (r : Row) :
    ((grids n).filter (fun g => valid t (r :: g))).length = tails n t r := by
  induction n generalizing t r with
  | zero =>
    cases h : okRow t r none <;> simp [grids, tails, valid, h]
  | succ n ih =>
    rw [grids, List.filter_flatMap, List.length_flatMap, tails]
    apply congrArg List.sum
    apply List.map_congr_left
    intro s _
    rw [List.filter_map, List.length_map]
    cases h : okRow t r (some s) <;> simp [Function.comp_def, valid, h]
    simpa only [valid] using ih (some r) s

theorem count (n : Nat) :
    (solutions (n+1)).length = (rows.map (tails n none)).sum := by
  rw [solutions, grids, List.filter_flatMap, List.length_flatMap]
  apply congrArg List.sum
  apply List.map_congr_left
  intro r _
  rw [List.filter_map, List.length_map]
  exact tails_count n none r


/-- The finite check at the bottom of the induction, including top boundaries. -/
def tops : List (Option Row) := none :: rows.map some

theorem all_tops (t : Option Row) : t ∈ tops := by
  cases t <;> simp [tops, all_rows]

set_option maxHeartbeats 4000000 in
private theorem base_table :
    tops.all (fun t => rows.all (fun r =>
      decide (tails 4 t r = 2 * tails 3 t r + tails 1 t r))) = true := by
  decide +kernel

private theorem head_table :
    rows.all (fun r => decide (tails 3 none r = 2 * tails 2 none r + tails 0 none r)) = true := by
  decide +kernel

private theorem combine (rs : List Row) (f g h : Row → Nat)
    (each : ∀ r, f r = 2 * g r + h r) :
    (rs.map f).sum = 2 * (rs.map g).sum + (rs.map h).sum := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    simp only [List.map_cons, List.sum_cons, each, ih]
    omega

private theorem tails_step (n : Nat) (t : Option Row) (r : Row) :
    tails (n+4) t r = 2 * tails (n+3) t r + tails (n+1) t r := by
  induction n generalizing t r with
  | zero =>
    have a1 := List.all_eq_true.mp base_table t (all_tops t)
    exact of_decide_eq_true (List.all_eq_true.mp a1 r (all_rows r))
  | succ n ih =>
    rw [tails, tails, tails]
    apply combine
    intro s
    cases okRow t r (some s) <;> simp only [Bool.false_eq_true, ↓reduceIte]
    exact ih (some r) s

theorem solutions_step (n : Nat) :
    (solutions (n+4)).length = 2 * (solutions (n+3)).length + (solutions (n+1)).length := by
  rw [count, count, count]
  apply combine
  intro r
  cases n with
  | zero => exact of_decide_eq_true (List.all_eq_true.mp head_table r (all_rows r))
  | succ n => exact tails_step n none r

private theorem initial :
    (solutions 1).length = 2 ∧ (solutions 2).length = 8 ∧ (solutions 3).length = 18 := by
  rw [count 0, count 1, count 2]
  decide +kernel

/-- No rounding is lost on division by two at any positive height. -/
theorem twice (n : Nat) : (solutions (n+1)).length = 2 * a (n+1) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    match n with
    | 0 => change (solutions 1).length = 2 * ((solutions 1).length / 2); rw [initial.1]
    | 1 => change (solutions 2).length = 2 * ((solutions 2).length / 2); rw [initial.2.1]
    | 2 => change (solutions 3).length = 2 * ((solutions 3).length / 2); rw [initial.2.2]
    | m+3 =>
      have h := solutions_step m
      have h1 := ih (m+2) (by omega)
      have h2 := ih m (by omega)
      change (solutions (m+4)).length = 2 * ((solutions (m+4)).length / 2)
      change (solutions (m+3)).length = 2 * a (m+3) at h1
      rw [h, h1, h2]
      omega

theorem A183304 (n : Nat) : a (n+4) = 2 * a (n+3) + a (n+1) := by
  have h := solutions_step n
  have h1 : (solutions (n+4)).length = 2 * a (n+4) := twice (n+3)
  have h2 : (solutions (n+3)).length = 2 * a (n+3) := twice (n+2)
  have h3 := twice n
  rw [h1, h2, h3] at h
  omega

theorem A183304_initial : a 1 = 1 ∧ a 2 = 4 ∧ a 3 = 9 := by
  unfold a
  have := initial
  omega

#print axioms A183304
#print axioms A183304_initial
#print axioms mem_solutions
#print axioms nodup_solutions

end WidthThree
