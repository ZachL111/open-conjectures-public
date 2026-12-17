"""Finite arithmetic checks. No search for an Erdos--Moser solution."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod

# Build local examples by solving D*V = X*sum(V/p) + c.
# The chosen W tests T | W F(a), without assuming any global solution.
shifts = (2, -2, 1, -1)
primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)
for i, (s, ell, c) in enumerate(zip(shifts, (2, 4, 1, 1), (1, 1, 2, 4)), 1):
    roots = [s-r for r in shifts if s != r]
    def F(a):
        return prod(r + ell*(a-c) for r in roots)
    f0 = c*F(c)
    der = F(c) + c*ell*sum(F(c)//r for r in roots)
    der2 = ell*sum(F(c)//r for r in roots) + c*ell*ell*sum(roots)
    assert (f0 < 0) == (i in (2, 3))
    counts = []
    for t in (2, 3):
        count = 0
        for ps in combinations(primes, t):
            p, q = ps[0], ps[-1]
            V = prod(ps)
            H = sum(V//r for r in ps)
            for j in range(1, 12):
                X = (-c*pow(H, -1, V)) % V + j*V
                D = (X*H+c)//V
                n = X*V
                a = (n+c*q)//(q*q)
                assert D*V == X*H+c and n == a*q*q-c*q
                g = gcd(X, q-1)
                if g == 1:
                    continue
                T, L, y = (q-1)//g, (a-c)//g, X//g
                assert a == c+g*L
                W = T//gcd(T, F(a))
                R = W*F(a)//T
                B = R*L+W*f0
                assert R*T == W*F(a)
                assert (a*F(a)-f0-g*L*der) % (g*g) == 0
                assert (c*R*y-D*B) % g == 0
                if t == 2:
                    assert D*p-X == a
                    assert R*y*(g*y+a) == D*(R*L+W*a*F(a))
                    lhs = c**3*R**2*y
                    rhs = c*c*R*D*B+g*(c*c*R*D*W*L*der-D*D*B*B-c*R*L*D*B)
                    assert (lhs-rhs) % (g*g) == 0
                    Y, J, K, M = c*R*y, D*B, D*W*L*der, D*W*L*L*der2
                    C, N = c*c*R, c*R*L
                    H1 = C*K-J*J-N*J
                    assert (C*(Y-J)-g*(C*K-Y*Y-N*Y)-g*g*C*M) % (g**3) == 0
                    v1 = (Y-J)//g
                    assert (C*v1-H1) % g == 0
                    t1 = (C*v1-H1)//g
                    assert (C*t1 - (C*C*M-(2*J+N)*H1)) % g == 0
                else:
                    A = D*p-X
                    assert a == A*ps[1]-X*p
                    assert R*y*(X+A)*(D*a+X*(X+A)) == A*D*D*(R*L+W*a*F(a))
                    residual = R*y*(A*D*L+(D*c+A*A)*y)-A*D*D*W*der*L
                    assert (A*D*(c*R*y-D*B)+g*residual) % (g*g) == 0
                count += 1
        assert count > 50
        counts.append(count)
    print(f"shift {i}: f(c)={f0}, derivative={der}, pairs={counts[0]}, triples={counts[1]}")

# For each monomial substitute q >= const*m/X^(2^(t-1)).
# Triples (m, X, W) are the resulting exponents of their upper bounds.
def monomial(t, z=0, x=0, d=0, a=0, w=0, j=0):
    r = 2**(t-1)
    h = Q(2, r)
    mq = -7*z+h*d-2*a+j
    assert mq <= 0
    return (3*z-h*d+a-j+mq, x+2*d+4*j-r*mq, z+w)
pairs = (monomial(2, z=3, x=1, w=-3), monomial(2, z=1, d=3, w=3))
triples = (monomial(3, z=2, x=1), monomial(3, z=2, d=1, a=1),
           monomial(3, z=1, d=1, w=1), monomial(3, z=1, j=2, w=2))
assert pairs == ((-12,43,0),(-4,14,4))
assert Q(5,18)*43 < 12 and Q(2,7)*14 == 4
assert triples == ((-8,57,2),(-9,64,2),(-4,28,2),(-4,28,3))
for w in (Q(0),Q(4,115)):
    exponents = [(-a-w*c)/b for a,b,c in triples]
    assert min(exponents) == exponents[0]
print("monomial substitutions and all endpoint comparisons passed")
# Remaining counts when one shift is a singleton.
v = min(sum(Q(1, 2**(t-1)) for t in ts)
        for ts in product(range(1,9), repeat=3) if sum(ts) <= 10)
assert v == Q(5,8)
assert Q(2,3)+4*v/9 == Q(68,72)
assert 1-v/9 == Q(67,72)
assert 2*10*15**3 < 10**6 and 10**6 * 10 * 6 < 10**8
assert 8*72 < 10**6
print("minimum balanced sum",v)
assert Q(1,29) < Q(4,115)
bound = (1-Q(5,6)-Q(8,57))/(1-Q(2,57))
alt = (1-Q(6,7)-Q(8,57))/(1-Q(6,7)-Q(2,57))
assert alt == Q(1,43) < bound == Q(3,110) < Q(1,29)
print("W exponent",bound,"U exponent",1-bound)
