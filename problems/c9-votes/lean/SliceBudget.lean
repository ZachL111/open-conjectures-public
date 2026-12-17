import Std

/-!
Arithmetic in the proof for four directions. The inputs are counts of
positive and negative slices and the local error estimates established
separately by the C++ enumeration. Errors are scaled by eight.
-/
namespace SliceBudget

theorem direction (n b c E : Int) (hb : 0 ≤ b)
    (sum : 9 ≤ n + b + 2*c)
    (error : E ≤ 26*(n-b-c) + 8*b) :
    E ≤ 39*(n-3) := by omega

theorem three (a b c : Int) (ha : 3 ≤ a) (hb : 3 ≤ b) (hc : 3 ≤ c) :
    39*(a+b+c-9) < 8*(a*b + a*c + b*c) := by
  have h1 := Int.mul_nonneg (show 0 ≤ a-3 by omega) (show 0 ≤ b-3 by omega)
  have h2 := Int.mul_nonneg (show 0 ≤ a-3 by omega) (show 0 ≤ c-3 by omega)
  have h3 := Int.mul_nonneg (show 0 ≤ b-3 by omega) (show 0 ≤ c-3 by omega)
  have h : a*b+a*c+b*c = (a-3)*(b-3)+(a-3)*(c-3)+(b-3)*(c-3)+6*(a+b+c)-27 := by grind
  omega

def pairs (a b c d : Int) := a*b+a*c+a*d+b*c+b*d+c*d

structure Group where
  p : Int
  m : Int
  hp : 0 ≤ p
  hm : 0 ≤ m
  lo : 4 ≤ p + m
  hi : p + m ≤ 9

def Group.count (a : Group) := a.p + a.m

private def excess (a : Group) :=
  32*((a.count-4)*(9-a.count))+64*(a.p*a.m)

private theorem excess_nonneg (a : Group) : 0 ≤ excess a := by
  have h1 := Int.mul_nonneg a.hp a.hm
  have h2 := Int.mul_nonneg (Int.sub_nonneg.mpr a.lo) (Int.sub_nonneg.mpr a.hi)
  unfold excess Group.count
  omega

private theorem square_nonneg (x : Int) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have h := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
    have he : (-x)*(-x) = x*x := by grind
    omega

set_option maxHeartbeats 500000 in
theorem four (a b c d : Group) :
    39*(a.count+b.count+c.count+d.count-12) <
      8*(pairs a.p b.p c.p d.p + pairs a.m b.m c.m d.m) := by
  let s := a.count+b.count+c.count+d.count
  let u := a.p+b.p+c.p+d.p - (a.m+b.m+c.m+d.m)
  let M := pairs a.p b.p c.p d.p + pairs a.m b.m c.m d.m
  have h : 8*(8*M-39*(s-12)) = (4*s-91)*(4*s-91)+71+16*(u*u) +
      excess a + excess b + excess c + excess d := by
    simp only [M,s,u,pairs,excess,Group.count]
    grind
  have ha := excess_nonneg a
  have hb := excess_nonneg b
  have hc := excess_nonneg c
  have hd := excess_nonneg d
  have hu := square_nonneg u
  have hs := square_nonneg (4*s-91)
  change 39*(s-12) < 8*M
  omega

#print axioms direction
#print axioms three
#print axioms four
end SliceBudget
