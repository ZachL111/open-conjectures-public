"""Check the ratio 6780 independently of trees.txt and the transform."""
from math import isqrt, lcm


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p)+1))


a, q, t = 6779, 203341, 119220
assert prime(a) and prime(q)
assert 0 < t < q-1 and t % 2 == 0 and a % q
assert lcm(a-1, 60) == q-1 and t % (a-1) == 3994 and t % 60 == 0

# S_r(p) is congruent to p B_r modulo p^2 for 2 <= r <= p-3 even.
# Pair the bases j, p-j by including both powers explicitly.
squares = [j*j for j in range(1, a)]
powers = squares.copy()
irregular = []
for r in range(2, a-1, 2):
    if sum(powers) % (a*a) == 0:
        irregular.append(r)
    powers = [u*v % (a*a) for u,v in zip(powers, squares)]
assert irregular == [3994]
print("Irregular indices at 6779:", irregular)
print("Exponent class modulo", q-1, "is", t)

total = 0
for x in range(1,q):
    y = pow(x,t,q*q)
    assert (a*total-y) % q
    total = (total+y) % (q*q)
assert total % q == 0 and total // q == 129639
print("Unit residues excluded:", q-1)
print("Bernoulli residue modulo", q, "is", total//q)
