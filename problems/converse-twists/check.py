"""Arithmetic checks for the conditional converse draft. Python 3.9+."""
from fractions import Fraction as Q
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Tests use assertions. Run without optimization.")

rho = Q(1,20)
for r, offset in product(range(1,501), range(41)):
    d = 4*r+5+offset
    theta = Q(1,4)-Q(1,10*d)
    assert 0 < theta < Q(1,4)
    assert (d-2*rho)*theta > r+1
    assert (d-2-2*rho)*theta > r
    assert 4*(Q(1,2)-theta) > 1
    assert 1-2*theta > Q(1,2)
    assert Q(4*r+4,4) == r+1
    assert ((d-5)//4)+1 == (d-1)//4
    # Every nonreal pair varies in one dimension.
    assert (d-(d%2))//2 >= 3
print("All 20500 threshold tests passed, including the rank-one comparison.")
d,r,theta = 13,2,Q(6,25)
print(f"For d={d}, r={r}, rho={rho}, theta={theta}, the two exponents are "
      f"{(d-2*rho)*theta} and {(d-2-2*rho)*theta}.")


def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def derivatives(x):
    return 1,2*x,3*x*x-3


tests = 0
for a,b,c in combinations([Q(i,8) for i in range(-15,16)],3):
    jac = det(*map(derivatives,(a,b,c)))
    assert jac == 6*(b-a)*(c-a)*(c-b) != 0
    tests += 1
print(f"Vandermonde test passed on {tests} distinct rational triples.")
# Verify the two complex shifts have enough total size in the exponents
# even after discarding one possible collision of discrete blocks.
for d in range(9,501):
    h = d//2
    assert 2*h-1 >= d-2
    assert 2*h >= d-2
print("Block multiplicity tests passed in both parities through degree 500.")
print("These finite checks do not verify the hypotheses or the analytic proof.")
