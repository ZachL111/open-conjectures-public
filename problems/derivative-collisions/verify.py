"""Finite tests for both collision constructions, using integer arithmetic."""
from fractions import Fraction
from math import gcd


def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0)+1
        p += 1
    if n > 1:
        out[n] = 1
    return out


def derivative(n, assign):
    return sum((n//p)*k*assign(p) for p, k in factors(n).items())


def bernoulli_check():
    tested = 0
    for a in range(1, 8):
        for b in range(1, 8):
            A, B = sorted((2**(2*b), 3**(3*a)))
            e = a*b
            L = lambda n: sum(Fraction(k*{2: a, 3: b}[p], p)
                              for p, k in factors(n).items())
            assert 1 < A < B and L(A) == L(B) == e
            C = 100
            r = 2
            while B**(2*r)//A**(2*r+1) <= 2*r+C:
                r += 1
            k = 2*r
            n = B**k//A**(k+1)
            assert B**k >= r*r*A**(k-2)
            assert n*A**(k+1) <= B**k < (n+1)*A**(k+1)
            assert n*((k+1)*e+C) > (n+1)*(k*e+C)
            tested += 1
    print("Distinct pairs D(2), D(3) with reversed endpoint inequality =", tested)


def collision_check(label, assign, M, K):
    # The assignments below admit the required residual slope as a
    # nonnegative combination of D(2) and D(3), with a bounded search.
    D = lambda n: derivative(n, assign)
    for y in range(K+1, 400):
        h = D(y)-D(y+1)-D(M)
        for i in range(200):
            for j in range(200):
                if i*D(2)+j*D(3) != h:
                    continue
                c = M**M * 2**(2*i)*3**(3*j)
                if c <= K:
                    continue
                assert c % M == 0 and set(factors(c)) <= set(factors(M)) | {2, 3}
                assert D(c) == c*(D(y)-D(y+1))
                x1, x2 = c*y, c*(y+1)
                assert x1 < x2 and gcd(x1, x2) == c
                assert D(x1) == D(x2)
                print(f"{label}: M={M}, y={y}, c={c}, common value={D(x1)}")
                return
    raise AssertionError(label)


def rule_check():
    trials = 0
    for a in range(-4, 5):
        for b in range(-4, 5):
            D = lambda n: derivative(n, lambda p: {2: a, 3: b}.get(p, p-3))
            for c in range(1, 26):
                assert D(c**c) == c**c*D(c)
                for y in range(1, 26):
                    assert D(c*y)-D(c*(y+1)) == c*(D(y)-D(y+1))-D(c)
                    trials += 1
    print("Jump identities verified =", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    rule_check()
    bernoulli_check()
    collision_check("ordinary", lambda p: 1, 6, 8)
    collision_check("prime values p", lambda p: p, 6, 8)
    collision_check("one nonzero prime", lambda p: int(p == 2), 6, 8)
    collision_check("mixed signs", lambda p: -p if p == 3 else p, 6, 8)
    collision_check("zero map", lambda p: 0, 6, 8)
