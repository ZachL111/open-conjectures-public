import Strip

/-!
The order-14 empirical recurrence in R. H. Hardin's OEIS A183305,
https://oeis.org/A183305, Formula, consulted 2026-12-15.
-/

namespace WidthFour

open Strip

abbrev Row := Bool × Bool × Bool × Bool

def rows : List Row :=
  [false,true].flatMap fun x => [false,true].flatMap fun y =>
    [false,true].flatMap fun z => [false,true].map fun t => (x,y,z,t)

/-- Each vertical list contains precisely the existing neighbors in that column. -/
def okRow (above : Option Row) (r : Row) (below : Option Row) : Bool :=
  let vertical := above.toList ++ below.toList
  okCell r.1 (r.2.1 :: vertical.map (·.1)) &&
  okCell r.2.1 (r.1 :: r.2.2.1 :: vertical.map (·.2.1)) &&
  okCell r.2.2.1 (r.2.1 :: r.2.2.2 :: vertical.map (·.2.2.1)) &&
  okCell r.2.2.2 (r.2.2.1 :: vertical.map (·.2.2.2))

def M : Model Row where
  rows := rows
  complete := by
    rintro ⟨x,y,z,t⟩
    cases x <;> cases y <;> cases z <;> cases t <;> decide +kernel
  unique := by decide +kernel
  ok := okRow

def L : Terms := [(6,12), (9,9), (16,5), (3,4), (6,2), (1,0)]
def U : Terms := [(5,13), (1,11), (1,10), (4,8), (1,7), (28,6), (2,3), (2,1)]

set_option maxHeartbeats 6000000 in
theorem certificate : M.Certificate 14 1 1 L U where
  left := by simp [L]
  right := by simp [U]
  base := by decide +kernel
  small := by decide +kernel
  even := by decide +kernel

def a := M.a

theorem A183305 (n : Nat) :
    a (n+16) + 6*a (n+14) + 9*a (n+11) + 16*a (n+7) + 3*a (n+6) +
      6*a (n+4) + a (n+2) =
    5*a (n+15) + a (n+13) + a (n+12) + 4*a (n+10) + a (n+9) +
      28*a (n+8) + 2*a (n+5) + 2*a (n+3) := by
  have h := certificate.recurrence (n+1) (by omega)
  simpa only [a, linear, L, U, List.map_cons, List.map_nil, List.sum_cons,
    List.sum_nil, Nat.one_mul, Nat.add_zero, Nat.add_assoc] using h

theorem twice (n : Nat) : (M.solutions (n+1)).length = 2 * a (n+1) := by
  rw [M.count]
  exact certificate.parity n

#print axioms A183305
#print axioms twice

end WidthFour
