import Std

namespace MoserLifts

private theorem taylor (n : Nat) (x : Int) :
    ∃ r : Int, 6*((1+x)^n-1) = 6*n*x + 3*n*(n-1 : Int)*x^2 +
      n*(n-1 : Int)*(n-2 : Int)*x^3 + x^4*r := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨r, hr⟩ := ih
    refine ⟨r*(1+x)+n*(n-1 : Int)*(n-2 : Int), ?_⟩
    rw [Int.pow_succ, Int.natCast_succ]
    calc
      _ = 6*((1+x)^n-1)*(1+x)+6*x := by grind
      _ = _ := by rw [hr]; grind

/-- A Bézout witness is enough to cancel 6 modulo every power of p. -/
private theorem cancel {p x : Int} (h : ∃ b c : Int, 6*b = 1+p*c)
    {k : Nat} (hx : p^k ∣ 6*x) : p^k ∣ x := by
  induction k generalizing x with
  | zero => simp
  | succ k ih =>
    obtain ⟨u, hu⟩ := ih (Int.dvd_trans (show p^k ∣ p^(k+1) from
      ⟨p,Int.pow_succ p k⟩) hx)
    obtain ⟨v, hv⟩ := hx
    obtain ⟨b,c,hb⟩ := h
    refine ⟨v*b-c*u, ?_⟩
    calc
      x = (6*b)*x - p*c*x := by rw [hb]; grind
      _ = (6*x)*b - p*c*x := by grind
      _ = p^(k+1)*v*b - p*c*(p^k*u) := by rw [hv,← hu]
      _ = _ := by rw [Int.pow_succ]; grind
/-- A uniform second-order expansion. The exponent is any multiple t*p^k.
Scaling by 6 avoids integer division in the statement. -/
theorem power_expansion {p : Nat} (hp : ∃ b c : Int, 6*b = 1+(p:Int)*c)
    (q : Int) (t k : Nat) :
    ∃ r : Int, 6*((1+(p:Int)*q)^(t*p^k)-1) =
      6*(t*p^k : Int)*p*q + 3*(t*p^k : Int)*(t*p^k-1 : Int)*p^2*q^2 +
      (p:Int)^(k+3)*r := by
  induction k with
  | zero =>
    obtain ⟨r, hr⟩ := taylor t ((p:Int)*q)
    refine ⟨t*(t-1 : Int)*(t-2 : Int)*q^3+p*q^4*r, ?_⟩
    simp only [Nat.pow_zero, Nat.mul_one, Int.pow_zero, Int.mul_one]
    rw [hr]
    grind
  | succ k ih =>
    obtain ⟨r,hr⟩ := ih
    let P := (p:Int)^k
    let n := (t:Int)*P
    let z := (1+(p:Int)*q)^(t*p^k)-1
    have hz : 6*z = 6*n*p*q + 3*n*(n-1)*p^2*q^2 + P*p^3*r := by
      rw [Int.pow_add] at hr
      exact hr
    have hdiv : (p:Int)^(k+2) ∣ 6*(z-n*p*q) := by
      refine ⟨3*(t:Int)*(n-1)*q^2+p*r, ?_⟩
      rw [Int.mul_sub, Int.pow_add]
      change 6*z-6*(n*p*q) = P*p^2*_
      rw [hz]
      unfold n
      grind
    obtain ⟨u,hu⟩ := cancel hp hdiv
    rw [Int.pow_add] at hu
    change z - n*p*q = P*p^2*u at hu
    let V := (t:Int)*q+p*u
    have hv : z = (p:Int)*P*V := by
      unfold n at hu
      unfold V
      grind
    obtain ⟨s,hs⟩ := taylor p z
    refine ⟨r + 3*(p-1 : Int)*u*(P*V+n*q) +
      (p-1 : Int)*(p-2 : Int)*P^2*V^3 + P^3*V^4*s, ?_⟩
    rw [Nat.pow_succ, ← Nat.mul_assoc, Int.pow_mul, Int.pow_succ (p:Int) k,
      ← Int.mul_assoc (t:Int) _, show k+1+3 = k+4 from rfl, Int.pow_add]
    change 6*(((1+(p:Int)*q)^(t*p^k))^p-1) =
      6*(n*p)*p*q + 3*(n*p)*(n*p-1)*p^2*q^2 + P*p^4*_
    rw [show (1+(p:Int)*q)^(t*p^k) = 1+z by unfold z; omega, hs]
    have hsq : z^2 = (n*p*q)^2 + P*p^2*u*(z+n*p*q) := by rw [← hu]; grind
    rw [show 6*(p:Int)*z = (p:Int)*(6*z) by grind, hz, hsq, hv]
    grind
/-- Entries are pairs (weight, Fermat quotient). -/
def B (xs : List (Int × Int)) : Int := (xs.map fun x => x.1).sum
def D (xs : List (Int × Int)) : Int := (xs.map fun x => x.1*x.2).sum
def G (xs : List (Int × Int)) : Int := (xs.map fun x => x.1*x.2^2).sum
def F (xs : List (Int × Int)) (p n : Nat) : Int :=
  (xs.map fun x => x.1 * (1+(p:Int)*x.2)^n).sum

theorem sum_expansion {p : Nat} (hp : ∃ b c : Int, 6*b = 1+(p:Int)*c)
    (xs : List (Int × Int)) (t k : Nat) :
    ∃ r : Int, 6*(F xs p (t*p^k)-B xs) =
      6*(t*p^k : Int)*p*D xs + 3*(t*p^k : Int)*(t*p^k-1 : Int)*p^2*G xs +
      (p:Int)^(k+3)*r := by
  induction xs with
  | nil => exact ⟨0, by simp [F,B,D,G]⟩
  | cons x xs ih =>
    obtain ⟨r,hr⟩ := ih
    obtain ⟨s,hs⟩ := power_expansion hp x.2 t k
    refine ⟨r+x.1*s,?_⟩
    have h : 6*(F (x::xs) p (t*p^k)-B (x::xs)) =
        6*(F xs p (t*p^k)-B xs) + x.1*(6*((1+(p:Int)*x.2)^(t*p^k)-1)) := by
      simp [F,B]
      grind
    rw [h,hr,hs]
    have hd : D (x::xs) = x.1*x.2+D xs := by simp [D]
    have hg : G (x::xs) = x.1*x.2^2+G xs := by simp [G]
    rw [hd,hg]
    grind

/-- Exact valuation at a singular prime, when the exponent carries
at least one power of p. The hypothesis on F need only hold modulo p^(k+3).
For p prime, the last hypothesis holds when 3, t, and 2*d-G are units. -/
theorem singular {p t k : Nat} (pp : 0 < p)
    (hp : ∃ b c : Int, 6*b = 1+(p:Int)*c)
    (xs : List (Int × Int)) (hk : 0 < k)
    (hz : (p:Int)^(k+3) ∣ F xs p (t*p^k))
    {d : Int} (hd : D xs = (p:Int)*d)
    (hne : ¬ (p:Int) ∣ 3*(t:Int)*(2*d-G xs)) :
    (p:Int)^(k+2) ∣ B xs ∧ ¬ (p:Int)^(k+3) ∣ B xs := by
  obtain ⟨r,hr⟩ := sum_expansion hp xs t k
  obtain ⟨z,hz⟩ := hz
  obtain ⟨v,hv⟩ : (p:Int) ∣ (p:Int)^k := by
    exact ⟨(p:Int)^(k-1),by rw [← Int.pow_succ',Nat.sub_add_cancel hk]⟩
  let A := 3*(t:Int)*(2*d-G xs)
  let R := 6*z-r-3*(t:Int)^2*v*G xs
  have hb : 6*B xs = (p:Int)^(k+2)*((p:Int)*R-A) := by
    calc
      6*B xs = 6*F xs p (t*p^k)-6*(F xs p (t*p^k)-B xs) := by grind
      _ = _ := by
        rw [hr,hz,hd,Int.pow_add,Int.pow_add (p:Int) k, hv]
        unfold A R
        grind
  refine ⟨cancel hp ⟨_,hb⟩, ?_⟩
  intro bad
  obtain ⟨b,hb'⟩ := bad
  have he : (p:Int)^(k+2)*(6*p*b) = (p:Int)^(k+2)*((p:Int)*R-A) := by
    rw [← hb, hb', Int.pow_succ (p:Int) (k+2)]
    grind
  have hp0 : (p:Int)^(k+2) ≠ 0 := Int.pow_ne_zero (by omega)
  have hh := Int.eq_of_mul_eq_mul_left hp0 he
  apply hne
  exact ⟨R-6*b, by change A = _; grind⟩

#print axioms power_expansion
#print axioms sum_expansion
#print axioms singular
end MoserLifts
