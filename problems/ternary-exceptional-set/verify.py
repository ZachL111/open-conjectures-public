"""Exact finite checks only. Python 3.10+, no external packages."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd, isqrt, prod


def F(x, y, z):
    return x*y+x*z+y*z


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))


def divisor_check():
    # Use small disjoint sets and signed integer factors. The first set
    # allows genuine multiple counts of a single triple.
    I = range(51, 101)
    A, B, C = (5, 7, 11), (2, 3), (13, 17)

    def weight(n, P):
        return sum(n % p == 0 for p in P)

    def yzweight(x, y, z):
        return ((x+2*y) % 17-8) * ((z*z) % 11-5) * weight(x+z, B) * weight(y+z, C)

    def g(n):
        return n % 13 - 6

    direct = sum(weight(x+y, A)*yzweight(x, y, z)*g(F(x, y, z))
                 for x, y, z in product(I, repeat=3))
    groups = defaultdict(list)
    grouped = Counter()
    for x, y in product(I, repeat=2):
        for a in A:
            if (x+y) % a:
                continue
            M = (x+y)//a
            i, t = divmod(x, M)
            j = a-i
            assert y == j*M-t
            groups[M, t].append((i, j))
            for z in I:
                n = a*z+(j-i)*t+i*j*M
                assert M*n-t*t == F(x, y, z)
                grouped[M, t, n] += yzweight(x, y, z)

    assert direct == sum(w*g(M*n-t*t) for (M, t, n), w in grouped.items())
    second = Counter()
    for (M, t), pairs in groups.items():
        for (i, j), (k, h), z in product(pairs, pairs, I):
            rhs = (i+j)*z+(j-i-h+k)*t+(i*j-k*h)*M
            z2, rem = divmod(rhs, k+h)
            if rem or z2 not in I:
                continue
            w1 = yzweight(i*M+t, j*M-t, z)
            w2 = yzweight(k*M+t, h*M-t, z2)
            second[j-i == h-k] += w1*w2
    assert sum(second.values()) == sum(x*x for x in grouped.values())
    assert all(second[k] for k in (True, False))
    print("Signed transfer sum =", direct)
    print("Second moment, equal and different slopes =", second[True], second[False])


def sign_check():
    tested = 0
    for l in range(5, 74):
        if not prime(l):
            continue
        units = range(1, l)
        char = {a: 1 if pow(a, (l-1)//2, l) == 1 else -1 for a in units}
        counts = Counter()
        split = Counter()
        for x, y, z in product(units, repeat=3):
            n = F(x, y, z) % l
            counts[n, char[x], char[y], char[z]] += 1
            if (x+y) % l == 0:
                split[n] += 1
        for n in range(l):
            cases = [counts[(n,)+s] for s in product((-1, 1), repeat=3)]
            assert (l-1)*(l-3) <= sum(cases) <= (l-1)**2+2*(l-1)
            assert split[n] == (2*(l-1) if char.get(-n % l) == 1 else 0)
            if l >= 23:
                assert min(cases) > 0
                tested += len(cases)
    print("Quadratic sign cases with positive counts, primes 23 through 73 =", tested)


def ramanujan(q, n):
    # Local factors for the chosen period.
    out = 1
    for p in (2, 3, 5, 7):
        power = 1
        while q % p == 0:
            power *= p
            q //= p
        if power > 1:
            out *= power*(n % power == 0) - (power//p)*(n % (power//p) == 0)
    assert q == 1
    return out


def fourier_check():
    # Small artificial period. Force a split prime at 5, leave 7 free.
    D = 48*5
    m = D*7
    residues = (13, 1, 11)

    def distribution(M):
        coords = [[x for x in range(r, M, 24) if gcd(x, M) == 1] for r in residues]
        return Counter(F(x, y, z) % M for x, y, z in product(*coords) if (x+y) % 5 == 0)

    full = distribution(m)
    fixed = distribution(D)
    free = Counter(F(*xyz) % 7 for xyz in product(range(1, 7), repeat=3))
    divs = [q for q in range(1, m+1) if m % q == 0]
    assert sum(full.values()) == sum(fixed.values())*6**3 > 0
    for n in range(m):
        exact = 0
        for q in divs:
            q1 = gcd(q, D)
            q2 = q//q1
            term = sum(ramanujan(q, t-n)*count for t, count in full.items())
            b1 = sum(ramanujan(q1, t-n)*count for t, count in fixed.items())
            b2 = 6**3 if q2 == 1 else 7*free[n % 7]-6**3
            assert term == b1*b2
            exact += term
        assert exact == m*full[n]
    print("Exact order Fourier and CRT factorizations checked =", m*len(divs))


def residues_check():
    U = [r for r in range(24) if gcd(r, 24) == 1]
    for residues in product(U, repeat=3):
        target = F(*residues) % 48
        for shifts in product(range(2), repeat=3):
            lifts = [r+24*h for r, h in zip(residues, shifts)]
            assert F(*lifts) % 48 == target
    for n in range(3, 48, 4):
        if n % 3 != 1:
            w = (n-1)//2
            assert w in U and F(1, 1, w) == n
    for reps, target in (((1, 1, -1), 47), ((13, 1, 11), 23)):
        assert F(*reps) % 48 == target and prod(reps) % 24 == 23
        for m in (32, 64, 128):
            lifts = [range(r % 8, m, 8) for r in reps]
            counts = Counter(F(*t) % m for t in product(*lifts))
            assert set(counts) == set(range(target % 16, m, 16))
            assert len(set(counts.values())) == 1
    print("All compatible unit classes mod 24, both product choices and 2-adic lifts checked.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    divisor_check()
    sign_check()
    fourier_check()
    residues_check()
