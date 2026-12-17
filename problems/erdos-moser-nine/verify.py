"""Exact finite checks for the proof of the nine-prime bound."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def F(x):
    return (x*x-1)*(4*x*x-1)


def polynomial():
    cases = 0
    for q in range(3, 251, 2):
        if any(q % j == 0 for j in range(2, isqrt(q)+1)):
            continue
        for a in range(2, 100):
            n = a*q*q-q
            for m, b in [(n+1, a), (2*n-1, 2*a-3)]:
                if m % 8 != 3:
                    continue
                assert m % (q-1) == b % (q-1)
                assert 2 <= b <= 2*a
                assert F(b) > 0
                assert (F(m)-F(b)) % (q-1) == 0
                assert F(m) == 2*(m-1)*((m+1)//2)*(2*m-1)*(2*m+1)
                cases += 1
    print("Polynomial reductions", cases)


def exceptions():
    count = 0
    for r in range(3, 151, 2):
        for y in range(r*r):
            if (3*r*y*y+4*y+2+2*r) % (r*r) == 0:
                assert (8*y*y+11*r*y-2) % (r*r) == 0
                count += 1
            if (3*r*y*y+2*y+4+4*r) % (r*r) == 0:
                assert (y*y+16*r*y-4) % (r*r) == 0
                count += 1
    for q in range(1, 65, 2):
        if (3*q*q-2*q-5) % 32 == 0:
            assert q % 8 == 7
            assert (11*(q-1)-2) % 8 == 0
        assert (7*q*q-4*q) % 8 == 3
    assert 800*6*15**4 < 10**9
    assert 8*(Q(1,4)+Q(17,72)) + Q(11,1000) < 4
    print("Exceptional local square identities", count)


def constants():
    cases = 0
    for s in product(range(1, 8), repeat=3):
        if sum(s) <= 9:
            assert sum(Q(1, 2**t) for t in s) >= Q(3, 8)
            cases += 1
    assert Q(2, 3)+Q(3, 8) == Q(25, 24)
    assert 2**25 * (6*10*11**3)**24 < 10**1000
    assert 128*6 == 768 and 768*16 < 10**5
    assert 6**16*2**3 < 3000**4
    assert 12*3000**2 < 10**9
    assert 768*2*6**4 < 10**7
    assert (10**(9*9+7))**2 < 10**1000
    print("Remaining shift triples", cases)
    print("Constant comparisons passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    polynomial()
    exceptions()
    constants()
