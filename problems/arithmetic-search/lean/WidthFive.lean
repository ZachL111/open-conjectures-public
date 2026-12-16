import WidthFiveData

namespace WidthFive

open Strip

def L : Terms := [(26, 27), (157, 24), (43, 23), (643, 21), (952, 20), (2021, 18), (2111, 17), (1249, 15), (4657, 14), (1514, 13), (1230, 11), (6552, 6), (2819, 5), (2898, 4), (973, 3)]
def U : Terms := [(9, 28), (24, 26), (47, 25), (641, 22), (3460, 19), (2715, 16), (1961, 12), (6713, 10), (8832, 9), (10212, 8), (1971, 7), (302, 2), (433, 1), (286, 0)]

set_option maxHeartbeats 24000000 in
theorem certificate : M.Certificate 29 2 5 L U where
  left := by simp [L]
  right := by simp [U]
  base := by
    apply Machine.transfer sound
    decide +kernel
  small := by
    simp only [Machine.totals sound]
    decide +kernel
  even := by
    simp only [Machine.totals sound]
    decide +kernel

def a := M.a

theorem A183306 (n : Nat) :
    a (n+32) + 26*a (n+30) + 157*a (n+27) + 43*a (n+26) +
     643*a (n+24) + 952*a (n+23) + 2021*a (n+21) + 2111*a (n+20) +
     1249*a (n+18) + 4657*a (n+17) + 1514*a (n+16) + 1230*a (n+14) +
     6552*a (n+9) + 2819*a (n+8) + 2898*a (n+7) + 973*a (n+6) =
    9*a (n+31) + 24*a (n+29) + 47*a (n+28) + 641*a (n+25) +
     3460*a (n+22) + 2715*a (n+19) + 1961*a (n+15) + 6713*a (n+13) +
     8832*a (n+12) + 10212*a (n+11) + 1971*a (n+10) + 302*a (n+5) +
     433*a (n+4) + 286*a (n+3) := by
  have h := certificate.recurrence (n+2) (by omega)
  simpa only [a, linear, L, U, List.map_cons, List.map_nil, List.sum_cons,
    List.sum_nil, Nat.one_mul, Nat.add_zero, Nat.add_assoc] using h

theorem twice (n : Nat) : (M.solutions (n+1)).length = 2 * a (n+1) := by
  rw [M.count]
  exact certificate.parity n

#print axioms A183306
#print axioms twice

end WidthFive
