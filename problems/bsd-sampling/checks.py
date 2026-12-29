"""Small reproducible checks. No assertions about limiting distributions."""
import cmath
from math import comb, prod, log, cos, factorial
from fractions import Fraction

def primes(limit):
    for p in range(2, limit + 1):
        if all(p % j for j in range(2, int(p**0.5)+1)):
            yield p

def count(p):
    # y^2 = x^3 - x. At 2 the singular point is (1,0).
    if p == 2:
        return 2
    squares = [0] * p
    for y in range(p):
        squares[y*y % p] += 1
    return 1 + sum(squares[(x*x*x-x) % p] for x in range(p))

def factor(p, a, t):
    z = cmath.exp(-(1+1j*t)*log(p))
    return 1 - a*z + (p if p != 2 else 0)*z*z

data = {}
P = Fraction(1)
for p in primes(4096):
    N = count(p)
    a = p + int(p != 2) - N
    data[p] = a
    assert a*a <= 4*p
    assert abs(factor(p,a,0) - N/p) < 1e-13
    if p % 4 == 3:
        assert a == 0
    P *= Fraction(N,p)
    if p in (2,3,5,7,11,13):
        print(f"p={p:2} Np={N:2} ap={a:2} product={P}")
assert len(data) == 564
print("Local factors:", len(data))
print(f"Product through 4096: {float(P):.10f}")

def logmod(x,t):
    return sum(log(abs(factor(p,a,t))) for p,a in data.items() if p <= x)

blocks = 0
for start, stop in [(2,4),(4,16),(16,512),(512,4096)]:
    y = log(start)
    for t in (-7.5,0,0.2,1.125,8.75):
        B = 0j
        higher = 0.0
        for p,a in data.items():
            if not start < p <= stop:
                continue
            B += a/p*cmath.exp(-1j*t*(log(p)-y))
            # Newton recurrence for the two power sums. All p here are good.
            last, cur = 2,a
            for k in range(2,100):
                last,cur = cur,a*cur-p*last
                higher -= (cur / p**k) * cos(k*t*log(p)) / k
        lhs = logmod(stop,t)-logmod(start,t)
        rhs = -(cmath.exp(-1j*t*y)*B).real + higher
        assert abs(lhs-rhs) < 1e-11
        blocks += 1
print("Vertical block checks:", blocks)

def determinant(matrix):
    m = [[Fraction(x) for x in row] for row in matrix]
    det = Fraction(1)
    for j in range(len(m)):
        i = next((i for i in range(j,len(m)) if m[i][j]),None)
        if i is None:
            return 0
        if i != j:
            m[i],m[j]=m[j],m[i]
            det *= -1
        det *= m[j][j]
        for row in m[j+1:]:
            q = row[j]/m[j][j]
            for k in range(j,len(row)):
                row[k] -= q*m[j][k]
    return det

for d in range(1,17):
    matrix = [[comb(d,i)*j**(d-i) for j in range(d)] for i in range(1,d+1)]
    expected = (-1)**(d*(d-1)//2)*prod(comb(d,i) for i in range(1,d+1))*prod(factorial(j) for j in range(d))
    assert determinant(matrix)==expected
    for n in (0,1,17,123):
        assert sum((-1)**(d-j)*comb(d,j)*(n+j)**d for j in range(d+1)) == factorial(d)
print("Independent shifts and the next finite-difference identity: degrees 1..16")
print("PASS: finite normalization, sign and polynomial checks.")
