"""Exact checks of the fourth-cumulant decomposition. Requires verify.py."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random
from verify import eigen_derivatives, generator, characteristic, solve, require


def direct(L, p, q, mark):
    """Fourth and second derivatives via eigenvectors, with one tilted bond."""
    n = len(p)
    C, f = [0], [[1]*n]
    A = [row[1:]+[-1] for row in L]
    i, j = mark, (mark+1) % n
    for m in range(1, 5):
        rhs = [F(0)]*n
        for k in range(1, m+1):
            z, w = comb(m,k), f[m-k]
            rhs[i] -= z*p[i]*w[j]
            rhs[j] -= z*(-1)**k*q[i]*w[i]
            if k < m:
                for h in range(n):
                    rhs[h] += z*C[k]*w[h]
        y = solve(A, rhs)
        f.append([0]+y[:-1])
        C.append(y[-1])
    return C[4]/C[2]


def check(P, Q, mark):
    L = generator(P, Q)
    K = direct(L, P, Q, mark)
    d = characteristic(L)+[0]*2
    U, V = prod(P), prod(Q)
    c, e = F(U+V,d[1]), F(U-V,U+V)**2
    # Newton identities for Q = product (1 + x_j s), with sum x_j = 1.
    b, h, f = [d[i]*c**i/(U+V) for i in (2,3,4)]
    p = 1-2*b
    q = p-b+3*h
    r = q-b*p+h-4*f
    S0, K0 = 3*p*p-2*q, 15*p*p-20*q+6*r/p
    R = 1-e+e*p
    H = (6*e*S0+(3-11*e)*p-2+6*e)/(1+e*p)
    require(R*K == e**2*p*K0+(1-e)*(1+e*p)*H)
    require(H >= F(-1,5) and K0 < 1)
    S = e*S0+(1-e)*(3*p-2)
    alpha = e**2*p/R
    J = (e*S0+R*(3*p-2))/(1+e*p)
    require(S == alpha*S0+(1-alpha)*J)
    require((1+e*p)*(H-J) == e*(5*S0-3*p*p-6*p+4))
    require((1+e*p)*H == 6*S+10-15*p+e*(7*p-6))
    require(S+K > F(-8,27) and S-K < F(465,1000) and S*K > F(-54,1000))
    if e<=F(2,5):
        require(p>=F(3,5))
    require(K < 1 and (K >= F(-1,10) or (10*K+1)**2 < 5))
    if R < F(1,2):
        require(e > F(3,4) and 1-e <= p*p and K0 < F(1,3))
    if e <= F(1,3):
        require(p >= F(4,7))
    return int(R < F(1,2)), int(H > 1)


def main():
    P,Q = [2,10,10], [1,1,1]
    L = generator(P,Q)
    c1, _, c3 = eigen_derivatives(L,P,Q,0)
    difference = direct(L,P,Q,0)-c3/c1
    require(difference == F(-40850490752,168351368625))
    print("Three-state K-S =",difference)
    cases = []
    for n in (2,3,4):
        for rates in product((1,7),repeat=2*n):
            cases.append(check(rates[:n],rates[n:],len(cases)%n))
    rng = Random(8456)
    for n in range(2,13):
        for _ in range(12):
            p = [rng.randint(1,100) for _ in range(n)]
            q = [rng.randint(1,100) for _ in range(n)]
            cases.append(check(p,q,rng.randrange(n)))
        for a,b in [(1,1),(1,0),(1,3),(11,1)]:
            cases.append(check([a]*n,[b]*n,0))
    r,h = map(sum,zip(*cases))
    print(len(cases),"fourth-cumulant checks passed, including",r,"with R < 1/2 and",h,"with H > 1")


if __name__ == "__main__":
    main()
