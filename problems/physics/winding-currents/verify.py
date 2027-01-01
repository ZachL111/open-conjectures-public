"""Exact checks for the winding-current paper. Python 3.9+, standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random


def require(ok):
    if not ok:
        raise ArithmeticError("verification failed")


def generator(p, q):
    n = len(p)
    L = [[0]*n for _ in p]
    for i in range(n):
        j = (i+1) % n
        L[i][j] += p[i]
        L[j][i] += q[i]
        L[i][i] -= p[i]
        L[j][j] -= q[i]
    return L


def solve(A, b):
    """Exact Gaussian elimination."""
    M = [list(map(F, row+[rhs])) for row, rhs in zip(A, b)]
    n = len(M)
    for k in range(n):
        i = next(i for i in range(k, n) if M[i][k])
        M[k], M[i] = M[i], M[k]
        for i in range(k+1, n):
            if M[i][k]:
                z = M[i][k]/M[k][k]
                for j in range(k, n+1):
                    M[i][j] -= z*M[k][j]
    x = [F(0)]*n
    for i in reversed(range(n)):
        x[i] = (M[i][-1]-sum(M[i][j]*x[j] for j in range(i+1, n)))/M[i][i]
    return x


def eigen_derivatives(L, p, q, mark):
    # Differentiate L(z) f(z) = Lambda(z) f(z) with f_0(z) = 1.
    # No characteristic coefficients or product-of-rates formula are used.
    n = len(p)
    C, f = [0], [[1]*n]
    A = [row[1:]+[-1] for row in L]
    i, j = mark, (mark+1) % n
    for m in range(1, 4):
        rhs = [F(0)]*n
        for k in range(1, m+1):
            z, w = comb(m,k), f[m-k]
            rhs[i] -= z*p[i]*w[j]
            rhs[j] -= z*(-1)**k*q[i]*w[i]
            if k < m:
                for r in range(n):
                    rhs[r] += z*C[k]*w[r]
        y = solve(A, rhs)
        f.append([0]+y[:-1])
        C.append(y[-1])
    return C[1:]


def characteristic(L):
    # Faddeev-LeVerrier, coefficients of det(s I-L) in ascending powers.
    n = len(L)
    M = [[int(i == j) for j in range(n)] for i in range(n)]
    coef = [1]
    for k in range(1, n+1):
        M = [[sum(a*b for a,b in zip(row,col)) for col in zip(*M)] for row in L]
        c, r = divmod(-sum(M[i][i] for i in range(n)), k)
        require(r == 0)
        coef.append(c)
        for i in range(n):
            M[i][i] += c
    require(coef[-1] == 0)
    return coef[::-1]+[0]


def g(n):
    return F(-n*n+8*n-8, 16*(n-1)**2)


def check(p, q, mark):
    n = len(p)
    L = generator(p, q)
    d = characteristic(L)
    U, V = prod(p), prod(q)
    c, u = F(U+V, d[1]), F(U-V, U+V)
    B = 2*d[2]*c**2/(U+V)
    C = 6*d[3]*c**3/(U+V)
    S = 1-3*B*(1-u**2*B)-u**2*C
    require([c*u, c*(1-u**2*B), c*u*S] == eigen_derivatives(L, p, q, mark))
    require(g(n) <= S < 1)
    if U == V:
        require(S >= F(1, n*n))
    if n > 2 and U*V:
        require(S > g(n))
    return S


def one_gap():
    # Use X = s/sqrt(161) and Z = z/sqrt(161).
    # P(s) = R(X) = 1 + (161/4)(1+3X)^2(1+7X),
    # cosh(a) = 165/4, sinh(a) = 13 sqrt(161)/4.
    r = F(161, 4)
    R = [1+r, 13*r, 51*r, 63*r]
    require((1+r)**2-F(13**2*161,16) == 1)
    t = F(63,13)
    require(2*R[2] == R[1]*(3+t) and 3*R[3] == R[1]*3*t)
    require(1+r*(1-3/t)**2*(1-7/t) == F(-905,567) < -1)
    # Directly differentiate R(X(Z)) = cosh(a + sqrt(161) Z).
    # X'(0) = 1, X''(0) = v sqrt(161).
    v = (161*R[0]-2*R[2])/R[1]
    require(v == t)
    w3 = (161*R[1]-6*R[2]*v-6*R[3])/R[1]
    w4 = (161**2*R[0]-2*R[2]*(4*w3+3*v*v)-36*R[3]*v)/R[1]
    # Remove the closed double root from (R^2-1)/(R(0)^2-1).
    # The quartic is r(1+7X)(R(X)+1)/(R(0)^2-1).
    e1, e2, e3 = [(R[k]+7*(R[k-1]+int(k == 1)))/(R[0]+1)
                  for k in range(1,4)]
    require(e1 == 4*v)
    p2 = e1*e1-2*e2
    p3 = e1*p2-e2*e1+3*e3
    centered = p3-3*v*p2+3*v*v*e1-4*v**3
    require(centered == w4-w3*v < 0)
    print("One open gap, scaled affinity derivative =", centered)


def main():
    count = 0
    for n in (2, 3, 4):
        for rates in product((1, 3), repeat=2*n):
            check(rates[:n], rates[n:], count % n)
            count += 1
    rng = Random(12031)
    for n in range(2, 13):
        for _ in range(12):
            p, q = [[rng.randint(1, 100) for _ in range(n)] for _ in range(2)]
            check(p, q, rng.randrange(n))
            count += 1
        for a, b in [(11,2), (3,3), (2,11)]:
            require(check([a]*n,[b]*n,n-1) == F(1,n*n))
            count += 1
        p = [1]+[n-1]*(n-1)
        require(check(p,[0]*n,0) == g(n))
        require(0 <= check([10**8*x for x in p],[1]*n,1)-g(n) < F(1,10**6))
        count += 2
    print(count, "exact ring checks passed")
    one_gap()


if __name__ == "__main__":
    main()
