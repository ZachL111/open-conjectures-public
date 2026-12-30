import Weights

/-!
The radical of the binary intersection form, given in coordinates.
For 2d+1 bits, the leading bit is fixed by the parity of the others.
For 2d+2 bits, one may first complement the entire vector to make
the first bit zero. The remaining vector has odd length and even weight.
-/
namespace Eventown
variable {n d : ℕ}

def par (x : Cube n) : Bit := ∑ i, x i
def constant (n : ℕ) (c : Bit) : Cube n := fun _ => c
def alt (x y : Cube n) := dot x y + par x * par y
def dual (x : Cube n) := x + constant n (par x)

lemma par_add (x y : Cube n) : par (x + y) = par x + par y := by
  simp [par,Finset.sum_add_distrib]
lemma par_const (c : Bit) : par (constant n c) = n*c := by
  simp [par,constant,nsmul_eq_mul]
lemma dot_add (x y z : Cube n) : dot (x + y) z = dot x z + dot y z := by
  simp [dot,add_mul,Finset.sum_add_distrib]
lemma dot_add_right (x y z : Cube n) : dot x (y + z) = dot x y + dot x z := by
  simp [dot,mul_add,Finset.sum_add_distrib]
lemma dot_const (c : Bit) (x : Cube n) : dot (constant n c) x = c * par x := by
  simp [dot,par,constant,Finset.mul_sum]
lemma dot_self (x : Cube n) : dot x x = par x := by simp [dot,par,bit_mul_self]
lemma add_self (x : Cube n) : x + x = 0 := by ext; simp [bit_add_self]
lemma dot_dual (x y : Cube n) : dot (dual x) y = alt x y := by
  rw [dual,dot_add,dot_const,alt]

lemma dual_inv (x : Cube (d+d)) : dual (dual x) = x := by
  have hh : par (dual x) = par x := by
    rw [dual,par_add,par_const,Nat.cast_add,bit_add_self,zero_mul,add_zero]
  rw [dual,hh,dual,add_assoc,add_self,add_zero]

def symplectic (d : ℕ) : Model (d+d) where
  perm := ⟨dual,dual,dual_inv,dual_inv⟩
  symm x y := by
    change eps (dot (dual x) y) = eps (dot (dual y) x)
    rw [dot_dual,dot_dual,alt,alt,dot_comm x y,mul_comm]
  diag x := by
    change eps (dot (dual x) x) = 1
    rw [dot_dual,alt,dot_self,bit_mul_self,bit_add_self,eps_zero]

lemma symplectic_zero (d : ℕ) : (symplectic d).perm 0 = 0 := by
  change dual (0 : Cube (d+d)) = 0
  ext
  simp [dual,constant,par]

def head (x : Cube (n+1)) : Bit := x 0
def rest (x : Cube (n+1)) : Cube n := (0 : Fin (n+1)).removeNth x
def join (a : Bit) (x : Cube n) : Cube (n+1) := ins 0 a x
def extend (x : Cube n) : Cube (n+1) := join (par x) x

@[simp] lemma head_join (a : Bit) (x : Cube n) : head (join a x) = a := ins_at 0 a x
@[simp] lemma rest_join (a : Bit) (x : Cube n) : rest (join a x) = x := by
  simp [rest,join,ins]
@[simp] lemma join_rest (x : Cube (n+1)) : join (head x) (rest x) = x := ins_drop ..
lemma par_join (a : Bit) (x : Cube n) : par (join a x) = a + par x := by
  unfold par
  rw [Fin.sum_univ_succAbove _ 0]
  simp [join,ins]
@[simp] lemma par_extend (x : Cube n) : par (extend x) = 0 := by
  rw [extend,par_join,bit_add_self]
lemma extend_rest (x : Cube (n+1)) (hx : par x = 0) : extend (rest x) = x := by
  have h : head x + par (rest x) = 0 := by rw [← par_join,join_rest,hx]
  have hh : head x = par (rest x) := by
    rw [← add_zero (head x),← bit_add_self (par (rest x)), ← add_assoc,h,zero_add]
  rw [extend,← hh,join_rest]
lemma dot_extend (x y : Cube n) : dot (extend x) (extend y) = alt x y := by
  unfold extend join
  rw [dot_ins,add_comm]
  rfl

def normalize (x : Cube (n+1)) : Cube n := rest x + constant n (head x)
def inflate (a : Bit) (x : Cube n) : Cube (n+1) := join a (x + constant n a)

lemma normalize_inflate (a : Bit) (x : Cube n) : normalize (inflate a x) = x := by
  rw [normalize,inflate,rest_join,head_join,add_assoc,add_self,add_zero]
lemma inflate_normalize (x : Cube (n+1)) : inflate (head x) (normalize x) = x := by
  rw [inflate,normalize,add_assoc,add_self,add_zero,join_rest]
lemma par_inflate (a : Bit) (x : Cube (d+d+1)) : par (inflate a x) = par x := by
  rw [inflate,par_join,par_add,par_const,Nat.cast_succ,Nat.cast_add,bit_add_self,zero_add,
    one_mul,add_comm (par x) a,← add_assoc,bit_add_self,zero_add]
lemma par_normalize (x : Cube (d+d+2)) : par (normalize x) = par x := by
  rw [← par_inflate (head x),inflate_normalize]
lemma dot_inflate (a b : Bit) (x y : Cube (d+d+1)) (hx : par x = 0) (hy : par y = 0) :
    dot (inflate a x) (inflate b y) = dot x y := by
  unfold inflate join
  rw [dot_ins,dot_add,dot_add_right,dot_const,par_add,hy,par_const,
    Nat.cast_succ,Nat.cast_add,bit_add_self,zero_add,zero_add,one_mul,
    dot_comm x (constant _ b),dot_const,hx,mul_zero,add_zero,
    add_comm (dot x y) _,← add_assoc,bit_add_self,zero_add]

end Eventown
