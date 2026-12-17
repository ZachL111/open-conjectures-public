import Std

/-!
Two path reductions from "Three consecutive degrees in edge reconstruction".

The vertices are the labels of one fixed component. A state describes a
realization on these labels, with an edge relation, the base vertices,
and a count of neighbors outside the remaining graph. The graph-theoretic
derivation of the two operations (move and transfer) from equal decks is
outside this file.
-/

namespace EdgePaths

variable {V S : Type}

/-- A path of length n in the allowed vertices. Each step removes
its source from the vertices allowed on the rest of the path. -/
inductive Path (edge : V → V → Prop) : (V → Prop) → V → V → Nat → Prop where
  | stop {P : V → Prop} {x : V} (allow : P x) : Path edge P x x 0
  | step {P : V → Prop} {x y z : V} {n : Nat}
      (allow : P x) (adj : edge x y)
      (tail : Path edge (fun v => P v ∧ v ≠ x) y z n) :
      Path edge P x z (n+1)

theorem Path.start {edge : V → V → Prop} {P : V → Prop} {x z : V} {n : Nat}
    (h : Path edge P x z n) : P x := by
  cases h with
  | stop h => exact h
  | step h _ _ => exact h

theorem Path.transport {edge newEdge : V → V → Prop} {P : V → Prop}
    {x z : V} {n : Nat} (h : Path edge P x z n)
    (preserved : ∀ u v, P u → P v → edge u v → newEdge u v) :
    Path newEdge P x z n := by
  induction h with
  | stop h => exact .stop h
  | step h adj tail ih =>
    exact .step h (preserved _ _ h tail.start.1 adj)
      (ih (fun u v hu hv => preserved u v hu.1 hv.1))

/-- The assumptions used after proving all edge replacements internal
to the component. A vertex is active if its count is positive. -/
structure System (S V : Type) where
  edge : S → V → V → Prop
  base : S → V → Prop
  count : S → V → Nat
  connected : ∀ s x y, ∃ n, Path (edge s) (fun _ => True) x y n
  hasBase : ∀ s, ∃ x, base s x
  hasActive : ∀ s, ∃ x, 0 < count s x
  neighbor : ∀ s x, ∃ y, edge s x y
  independent : ∀ s x y, base s x → edge s x y → ¬ base s y
  /-- Replacing the first edge of a path from a base vertex. The
  recipient z has the old count of the vertex u that becomes a base. -/
  move : ∀ s b u, base s b → edge s b u → ∃ t z,
    z ≠ b ∧ base s z ∧ count s z = count s u ∧
    base t u ∧ (∀ x, count t x = count s x) ∧
    (∀ x, base s x → x ≠ z → base t x) ∧
    (∀ x y, x ≠ b → y ≠ b → edge s x y → edge t x y)
  /-- Move just one attachment away from a non-base vertex u.
  A base vertex has different remaining degree, so its count stays put. -/
  transfer : ∀ s u, ¬ base s u → 0 < count s u → ∃ t,
    (∀ x y, edge s x y → edge t x y) ∧ (∀ x, base t x ↔ base s x) ∧
    (∀ a, base s a → count t a = count s a) ∧ count t u + 1 = count s u

namespace System

variable (w : System S V)

/-- Repeatedly transfer one attachment to clear u while keeping a active. -/
theorem clear (s : S) (a u : V) (ha : w.base s a)
    (pos : 0 < w.count s a) (nonbase : ¬ w.base s u) :
    ∃ t, (∀ x y, w.edge s x y → w.edge t x y) ∧
    (∀ x, w.base s x → w.base t x) ∧ 0 < w.count t a ∧ w.count t u = 0 := by
  generalize h : w.count s u = n
  induction n generalizing s with
  | zero => exact ⟨s, fun _ _ h => h, fun _ h => h, pos, h⟩
  | succ n ih =>
    obtain ⟨r, keep, same, fixed, smaller⟩ := w.transfer s u nonbase (by omega)
    obtain ⟨t, keep', same', pos', zero⟩ :=
      ih r ((same a).mpr ha) (by rw [fixed a ha]; exact pos)
        (fun hu => nonbase ((same u).mp hu)) (by omega)
    exact ⟨t, fun x y hxy => keep' x y (keep x y hxy),
      fun x hx => same' x ((same x).mpr hx), pos', zero⟩

/-- Transport the first base vertex along a path to an active vertex. -/
theorem reach_active {n : Nat} {s : S} {P : V → Prop} {b a : V}
    (path : Path (w.edge s) P b a n) (hb : w.base s b)
    (ha : 0 < w.count s a) :
    ∃ t, w.base t a ∧ 0 < w.count t a := by
  induction n generalizing s P b with
  | zero =>
    cases path
    exact ⟨s, hb, ha⟩
  | succ n ih =>
    cases path with
    | @step _ _ u _ _ _ adj tail =>
      obtain ⟨t, z, _, _, _, hu, eq, _, keep⟩ := w.move s b u hb adj
      exact ih (tail.transport (fun x y hx hy => keep x y hx.2 hy.2))
        hu (by rw [eq]; exact ha)

/-- Clear the first neighbor before moving, so the active base a
cannot receive the replacement edge. The tail is strictly shorter. -/
theorem no_second_base {n : Nat} {s : S} {P : V → Prop} {b a : V}
    (path : Path (w.edge s) P b a n) (hb : w.base s b)
    (ha : w.base s a) (active : 0 < w.count s a) (diff : b ≠ a) :
    False := by
  induction n generalizing s P b with
  | zero =>
    cases path
    exact diff rfl
  | succ n ih =>
    cases path with
    | @step _ _ u _ _ _ adj tail =>
      have nonbase := w.independent s b u hb adj
      have ua : u ≠ a := by
        intro eq
        exact nonbase (eq.symm ▸ ha)
      obtain ⟨r, keep₁, same, pos, zero⟩ := w.clear s a u ha active nonbase
      obtain ⟨t, z, _, _, ez, hu, eq, survives, keep₂⟩ :=
        w.move r b u (same b hb) (keep₁ b u adj)
      have az : a ≠ z := by
        intro e
        rw [← e, zero] at ez
        omega
      have path' : Path (w.edge t) (fun v => P v ∧ v ≠ b) u a n :=
        tail.transport (fun x y hx hy h => keep₂ x y hx.2 hy.2 (keep₁ x y h))
      exact ih path' hu (survives a (same a ha) az) (by rw [eq]; exact pos) ua

/-- No nonempty state space can satisfy all of the path move rules. -/
theorem impossible (w : System S V) (s : S) : False := by
  obtain ⟨b, hb⟩ := w.hasBase s
  obtain ⟨a, active⟩ := w.hasActive s
  obtain ⟨n, path⟩ := w.connected s b a
  obtain ⟨t, ha, pos⟩ := w.reach_active path hb active
  obtain ⟨u, adj⟩ := w.neighbor t a
  obtain ⟨_, z, za, hz, _⟩ := w.move t a u ha adj
  obtain ⟨m, other⟩ := w.connected t z a
  exact w.no_second_base other hz ha pos za

end System

end EdgePaths

#print axioms EdgePaths.System.clear
#print axioms EdgePaths.System.reach_active
#print axioms EdgePaths.System.no_second_base
#print axioms EdgePaths.System.impossible
