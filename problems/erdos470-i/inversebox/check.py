"""Exact small examples for Thin rectangles on modular hyperbolas.

The asymptotic estimates in the manuscript do not depend on these tests.
Run with Python 3.9 or later and assertions enabled.
"""
from collections import Counter
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def determinant(rows):
    """Fraction-free elimination with row pivoting."""
    a = [row[:] for row in rows]
    n = len(a)
    sign, divisor = 1, 1
    for i in range(n-1):
        pos = next((j for j in range(i, n) if a[j][i]), None)
        if pos is None:
            return 0
        if pos != i:
            a[i], a[pos] = a[pos], a[i]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                numer = a[i][i]*a[j][k] - a[i][k]*a[j][i]
                assert numer % divisor == 0
                a[j][k] = numer // divisor
        divisor = a[i][i]
    return sign * a[-1][-1]


def det_tests():
    rng = Random(470)
    nonzero, total = 0, 0
    for q in [7, 12, 27, 31, 60, 91, 128, 315, 1009, 10**5+5]:
        for d in range(1, 10):
            for trial in range(8):
                c = (-1)**trial * (trial + 1)
                x = rng.randrange(-q, q)
                pairs = []
                for h in range(1, 1000):
                    g = gcd(x+h, q)
                    if c % g:
                        continue
                    y = (c//g * pow((x+h)//g, -1, q//g)) % (q//g)
                    y += rng.randrange(-1, 2) * (q//g)
                    assert ((x+h)*y-c) % q == 0
                    pairs.append((h, y))
                    if len(pairs) == 2*d+1:
                        break
                assert len(pairs) == 2*d+1
                rows = [[h**i for i in range(d)] + [y*h**i for i in range(d+1)]
                        for h, y in pairs]
                value = determinant(rows)
                assert value % q**d == 0
                # Compute the same integer after the column operations, dividing
                # each transformed column by q.
                for row in rows:
                    for j in reversed(range(1, d+1)):
                        a = row[d+j] + x*row[d+j-1] - c*row[j-1]
                        assert a % q == 0
                        row[d+j] = a // q
                assert determinant(rows) * q**d == value
                nonzero += value != 0
                total += 1
    assert nonzero > 0
    print("modular determinants", total, "nonzero", nonzero, "largest order", 19)


def evaluate(coeff, x):
    answer = 0
    for a in reversed(coeff):
        answer = answer*x + a
    return answer


def interpolation_tests():
    rng = Random(470)
    count, tight = 0, 0
    for q in [2, 3, 5, 7, 11]:
        for m in range(1, 8):
            polynomials = []
            # Deliberately include repeated roots and the polynomial with
            # roots 0,1,...,m-1, as well as nonmonic primitive polynomials.
            for roots in [[3]*m, list(range(m)), [0]*m, [q]*m]:
                f = [1]
                for r in roots:
                    f = [a-r*b for a, b in zip([0]+f, f+[0])]
                polynomials.append(f)
            for _ in range(30):
                f = [rng.randrange(-15, 16) for i in range(m)] + [rng.randrange(1, 16)]
                a = gcd(*f)
                polynomials.append([z//a for z in f])
            for f in polynomials:
                assert f[-1] and gcd(*f) == 1
                for j in range(1, 5):
                    criterion = q**((j-1)*m+1)
                    # Sample a common interval and all explicit roots.
                    classes = {h % (q**j) for h in range(-200, 201)
                               if evaluate(f, h) % criterion == 0}
                    assert len(classes) <= m
                    tight += len(classes) == m
                    count += 1
    print("prime power class tests", count, "attaining the class bound", tight)


def prime_powers(n):
    p = 2
    while p*p <= n:
        power = 1
        while n % p == 0:
            power *= p
            n //= p
        if power > 1:
            yield p, power
        p += 1
    if n > 1:
        yield n, n


def function_value(factors, function):
    if function == "psi":
        return prod(q+q//p for p, q in factors)
    if function == "sigma":
        return prod((p*q-1)//(p-1) for p, q in factors)
    return prod(q-q//p for p, q in factors)


def arithmetic(limit):
    total = Counter()
    composite_modulus = Counter()
    noncoprime = Counter()
    for n in range(2, limit+1):
        factors = list(prime_powers(n))
        for function, a, b in [("sigma",2,1), ("phi",1,2), ("sigma",3,2),
                               ("phi",2,3), ("psi",2,1), ("psi",3,2)]:
            sign = -1 if function == "phi" else 1
            c = b*function_value(factors, function) - a*n
            if not c:
                continue
            for p, q in factors:
                if p != q:
                    continue
                other = [pair for pair in factors if pair[0] != p]
                for mask in range(1, 1 << len(other)):
                    left, right = [], []
                    for bit, pair in enumerate(other):
                        (left if mask >> bit & 1 else right).append(pair)
                    v = prod(f[1] for f in left)
                    t = prod(f[1] for f in right)
                    assert v*p*t == n
                    fv = function_value(left, function)
                    ft = function_value(right, function)
                    g = gcd(b*fv, a*v)
                    assert c % g == 0
                    A, C = b*fv//g, a*v//g
                    assert gcd(A, C) == 1
                    Q = A*C
                    r = A*(sign*pow(A, -1, C) % C)
                    assert r % A == (r-sign) % C == 0
                    y = A*ft-C*t
                    assert A*(p+sign)*ft - C*p*t == c//g
                    assert p*y + sign*A*ft == c//g
                    assert ((p+r)*y-c//g) % Q == 0
                    total[function] += 1
                    composite_modulus[function] += A > 1 and C > 1
                    noncoprime[function] += gcd(c//g, Q) > 1
    for function in ("sigma", "phi", "psi"):
        print(function, "splits", total[function], "both moduli nontrivial", composite_modulus[function],
              "noncoprime offsets", noncoprime[function])


if __name__ == "__main__":
    det_tests()
    interpolation_tests()
    arithmetic(10_000)
