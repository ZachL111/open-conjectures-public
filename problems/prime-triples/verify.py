"""Exact finite checks. No estimate as X goes to infinity is tested."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, gcd, prod


@lru_cache(None)
def divisors(n):
    return tuple(j for j in range(1, n+1) if n % j == 0)


def prime(n):
    return n >= 2 and len(divisors(n)) == 2


@lru_cache(None)
def mobius(n):
    ps = [p for p in divisors(n) if prime(p)]
    return (-1)**len(ps) if prod(ps) == n else 0


@lru_cache(None)
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def ramanujan(k, t):
    return sum(d*mobius(k//d) for d in divisors(gcd(k, t)))


def square_roots_and_moments():
    for d in range(2, 1501):
        counts = defaultdict(int)
        for a in range(d):
            if gcd(a, d) == 1:
                counts[a*a % d] += 1
        assert max(counts.values()) <= 2*len(divisors(d))
    for j in range(1001):
        assert (j+1)**4 <= comb(j+15, 15)
    # Squaring the fourth-power inequality is unnecessary. Verify the
    # polynomial giving its induction step by evaluation at four points.
    for z in range(4):
        assert (z+16)*(z+1)**3-(z+2)**4 == z*(11*z**2+27*z+17)
    print("Unit square root bounds checked for d = 2,...,1500.")
    print("Fourth-moment divisor comparison checked through exponent 1000.")


def local_factors():
    # The complete sum over t in Proposition 6, including non-coprime k,d.
    count = 0
    for d in range(2, 61, 2):
        b = 101*103
        for k in range(1, 101):
            if mobius(k) == 0:
                continue
            rhs = int(gcd(k, d) == 1)
            ok = [t for t in range(k) if gcd(b+d*t, d*k) == 1]
            assert sum(ramanujan(k, t) for t in ok) == rhs
            count += 1
    print("Complete Ramanujan sums checked:", count)
    # Direct verification with all three prime variables reduced to units.
    for p in range(2, 61):
        if not prime(p):
            continue
        valid = sum((a*b + b*c + c*a) % p != 0
                    for a, b, c in product(range(1, p), repeat=3))
        assert F(valid*p, (p-1)**4) == 1 + F(1, (p-1)**3)
    print("Four-prime local density checked by enumeration through 60.")


def collisions(x, h):
    # Use all integer inputs and signed test functions instead of primes.
    # Split into assigned divisors exactly once as in Proposition 4.
    I = range(x+1, 2*x+1)
    E = {r: (13*r) % 17 - 8 for r in I}
    Z, block = defaultdict(int), defaultdict(dict)
    first = 0
    for p, q in product(I, repeat=2):
        a = next((a for a in range(h, 2*h) if (p+q) % a == 0), None)
        if not a:
            continue
        M = (p+q)//a
        i, u = divmod(p, M)
        j = a-i
        assert q == j*M-u
        w = (7*p+11*q) % 23 - 11
        assert (i, j) not in block[M, u]
        block[M, u][i, j] = w
        for r in I:
            n = a*r + (j-i)*u + i*j*M
            y = p*q+(p+q)*r
            assert y == M*n-u*u
            Z[M, u, n] += w * E[r]
            first += w*E[r]*(y % 29-14)
    assert first == sum(v*((M*n-u*u) % 29-14) for (M, u, n), v in Z.items())
    expanded = [0, 0]
    count = [0, 0]
    for (M, u), entries in block.items():
        for ((i, j), w), ((k, l), w2) in product(entries.items(), repeat=2):
            a, ap = i+j, k+l
            diff = (j-i)-(l-k)
            idx = int(diff == 0)
            found = []
            for r in I:
                t, rem = divmod(a*r + diff*u + (i*j-k*l)*M, ap)
                if rem or t not in I:
                    continue
                found.append(r)
                count[idx] += 1
                expanded[idx] += w*w2*E[r]*E[t]
            assert len(found) <= 1 + x*gcd(a, ap)//ap
            assert len({r % (ap//gcd(a, ap)) for r in found}) <= 1
    assert min(count) > 0
    assert sum(expanded) == sum(value**2 for value in Z.values())
    print(f"X={x} H={h} different/equal slopes {count}, second moment {sum(expanded)}")


def examples():
    for x in (50, 100, 250):
        P = [p for p in range(x+1, 2*x+1) if prime(p)]
        mask = bytearray(b"\x01")*(12*x*x+1)
        for j in range(2, 4*x+1):
            if mask[j]:
                mask[j*j::j] = b"\x00"*len(mask[j*j::j])
        count = sum(mask[p*q+(p+q)*r] for p, q, r in combinations(P, 3))
        direct = sum(mask[p*q+(p+q)*r] for p, q, r in product(P, repeat=3))
        assert direct == 6*count
        print(f"X={x} prime inputs {len(P)}, ordered triples with prime output {direct}")


if __name__ == "__main__":
    assert __debug__
    square_roots_and_moments()
    local_factors()
    collisions(28, 3)
    collisions(61, 6)
    examples()
