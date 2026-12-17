"""Exact local exclusions and initial prime intervals after the third prime."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign *= -1
        if a % 4 == n % 4 == 3:
            sign *= -1
        a, n = n % a, a
    return sign if n == 1 else 0


def geom(p, v):
    return (p ** (v + 1) - 1) // (p - 1)


excluded = set()
for line in Path(__file__).with_name("local.txt").read_text().splitlines():
    e, p, v, w = map(int, line.split())
    assert w > 1 and geom(p, v) % w == 0 and jacobi(-2*e, w) == -1
    excluded.add((e, p, v))


def reject(e, t, p, v):
    j = geom(p, v)
    return ((e, p, v) in excluded or gcd(j, 15*t*e) != 1
            or jacobi(-2*e, j) != 1)


def index(p, v):
    return Fraction(geom(p, v), p**v)


def prime(x):
    return all(x % d for d in range(2, isqrt(x) + 1))


def upper(x):
    return Fraction(x, x-1)


primes = [p for p in range(13, 1400, 2) if prime(p)]
print("excess, base and retained exponents below 40")
for e in [7, 11]:
    for p in [3, 5, 11, 17, 19]:
        if p != e:
            print(e, p, *(v for v in range(2, 40, 2) if not reject(e, 1, p, v)))
print("e t v3 v5 vt first last")
for e, t in [(7, 11), (7, 17), (7, 19), (11, 17), (11, 19)]:
    if t == 11:
        assert index(3, 4)*index(5, 2)*index(11, 2) > 2
        a_list = [2]
    else:
        a_list = [2, 12] if e == 7 else [2, 16]
        for a in range(2, a_list[-1], 2):
            assert a in a_list or reject(e, t, 3, a)
    b_list = [10] if e == 7 else [2, 6]
    for b in range(2, b_list[-1], 2):
        assert b in b_list or reject(e, t, 5, b)
    c = 10 if t == 11 else 2 if t == 17 else 4 if e == 7 else 6
    for v in range(2, c, 2):
        assert reject(e, t, t, v)
    for a in a_list:
        for b in b_list:
            low = index(3, a)*index(5, b)*index(t, c)
            high = (upper(3) if a >= 12 else index(3, a))
            high *= upper(5) if b >= 6 else index(5, b)
            high *= upper(t)
            allowed = []
            for i in range(len(primes)-4):
                if primes[i] <= t:
                    continue
                bound = high
                for p in primes[i:i+5]:
                    bound *= upper(p)
                if bound <= 2:
                    break
                if low*index(primes[i], 2) < 2:
                    allowed.append(primes[i])
            else:
                raise AssertionError("prime list exhausted")
            print(e, t, a, b, c, min(allowed), max(allowed))
