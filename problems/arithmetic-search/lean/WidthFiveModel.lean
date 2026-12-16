import Machine

/-!
The order-29 empirical recurrence in R. H. Hardin's OEIS A183306,
https://oeis.org/A183306, Formula, consulted 2026-12-15.
-/

namespace WidthFive

open Strip

abbrev Row := Bool × Bool × Bool × Bool × Bool

def rows : List Row :=
  [false,true].flatMap fun x => [false,true].flatMap fun y =>
    [false,true].flatMap fun z => [false,true].flatMap fun t =>
    [false,true].map fun u => (x,y,z,t,u)

def okRow (above : Option Row) (r : Row) (below : Option Row) : Bool :=
  let vertical := above.toList ++ below.toList
  okCell r.1 (r.2.1 :: vertical.map (·.1)) &&
  okCell r.2.1 (r.1 :: r.2.2.1 :: vertical.map (·.2.1)) &&
  okCell r.2.2.1 (r.2.1 :: r.2.2.2.1 :: vertical.map (·.2.2.1)) &&
  okCell r.2.2.2.1 (r.2.2.1 :: r.2.2.2.2 :: vertical.map (·.2.2.2.1)) &&
  okCell r.2.2.2.2 (r.2.2.2.1 :: vertical.map (·.2.2.2.2))

def M : Model Row where
  rows := rows
  complete := by
    rintro ⟨x,y,z,t,u⟩
    cases x <;> cases y <;> cases z <;> cases t <;> cases u <;> decide +kernel
  unique := by decide +kernel
  ok := okRow

end WidthFive
