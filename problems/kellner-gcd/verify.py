"""Exact checks for Kellner's gcd conjecture. Python 3.10+, standard library."""
from fractions import Fraction
from math import comb, gcd, isqrt, lcm
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def seed(p, r):
    """Evaluate the three modular power sums. No Bernoulli tables are used."""
    assert prime(p) and r % 2 == 0 and r > 4 and r % p not in (0, 1, 2)
    assert pow(2, r, p) != 1 and pow(2, r-2, p) != 1
    def moment(j, a):
        s = sum(pow(x, j, p**(a+1)) for x in range(1, p)) % p**(a+1)
        assert s % p**a == 0
        return s // p**a
    b = moment(r-2, 1)
    m0 = moment(r, 3)
    m1 = moment(r+p*(p-1), 3)
    a = r*(r-1)*pow(6, -1, p)*b % p
    c = (m0-a) % p
    d = (m1-m0) % p
    assert a*d % p
    print(f"p={p}, r={r}, moments={(b,m0,m1)}, quadratic={a}, constant={c}, slope={d}")
    return b,m0,m1,a,c,d


def bernoulli(k):
    values = [Fraction(1)]
    for j in range(1, k+1):
        values.append(-sum(comb(j+1,i)*b for i,b in enumerate(values))/(j+1))
    return values


def evaluate(A, x, modulus=None):
    y = 0
    for a in reversed(A):
        y = y*x + a
        if modulus:
            y %= modulus
    return y


def witness():
    """Reconstruct m and evaluate S_284(m) exactly at the resulting integer."""
    p, k = 37, 284
    B = bernoulli(k)
    N, D = abs(B[k].numerator), B[k].denominator
    assert B[k].numerator % p**3 == 26*p**2*D % p**3
    R = N // p**2
    assert gcd(p, R*D) == gcd(R, D) == 1
    # Q(x) = S_k(x)/x,  F(u) = Q(p*u)/p^2
    Q = [comb(k,j)*B[k-j]/(j+1) for j in range(k+1)]
    F = [a*p**j/p**2 for j,a in enumerate(Q)]
    modulus = p**(k-3)
    A = [c.numerator * pow(c.denominator, -1, modulus) % modulus for c in F]
    assert [c%p for c in A] == [26,0,30]+[0]*(k-2)
    u = 3
    w = p
    while w < modulus:
        y = evaluate(A, u, w*p)
        assert y % w == 0
        u += w * (-22*(y//w) % p)
        w *= p
    assert evaluate(A, u, modulus) == 0
    # u is fixed modulo w. Also impose R|u and p*u = 1 (mod D).
    u += w * (-u*pow(w,-1,R) % R)
    u += w*R * ((1-p*u)*pow(p*w*R,-1,D) % D)
    m = p*u
    assert m % R == 0 and m % D == 1 and m % p**2 == 3*p
    assert m == int(Path(__file__).with_name("m284.txt").read_text())
    den = lcm(*(a.denominator for a in Q))
    coeffs = [a.numerator * (den // a.denominator) for a in Q]
    S, remainder = divmod(m*evaluate(coeffs, m), den)
    assert remainder == 0
    expected = N * p**(k-3)
    assert gcd(S, S+m**k) == m*expected
    print(f"k={k}, digits of m={len(str(m))}, digits of |N_k|={len(str(N))}")
    print("Exact gcd(S_k(m), S_k(m+1)) = m*|N_k|*37^281")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep proof checks enabled.")
    assert seed(37, 284) == (4, 19, 26, 30, 26, 7)
    assert prime(100043) and 2*100043+1 == 200087
    assert seed(200087, 29515006016) == (5781, 91417, 13186, 33796, 57621, 121856)
    witness()
