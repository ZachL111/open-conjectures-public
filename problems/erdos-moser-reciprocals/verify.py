"""Regression tests for reciprocal squares. No search is assumed in the proof."""
from math import isqrt
from fractions import Fraction


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def local():
    checks = links = unit = 0
    for q in range(3, 300, 2):
        if not prime(q):
            continue
        for m in range(3, 2*q*q + 4, 8):
            a, r = divmod(m, q)
            B = (q-1)*a+r-2
            for n, c, factor in [(m-1, 1, 2), ((m+1)//2, 1, 4),
                                 (2*m-1, 2, 1), (2*m+1, 4, 1)]:
                if n % q == 0:
                    assert 2*B == factor*((q-1)*(n//q)-c)
                    checks += 1
            if q <= 17 and r:
                k = q*(q-1)
                assert B % (q*q) == (
                    sum(pow(i, k, q*q) for i in range(m))-pow(m, k, q*q)
                ) % (q*q)
                unit += 1
        for c in (1, 2, 4):
            for b in range(1, q):
                for A in (0, 1, 2, 5, 7):
                    # Solve cy + A q y^2 = -bc(1+q) in the unit residue.
                    y = (-b - q*b*(c+A*b)*pow(c, -1, q*q)) % (q*q)
                    U = q*y
                    assert (c*y+A*q*y*y+b*c*(1+q)) % (q*q) == 0
                    assert (c*y*y + 2*b*(c+A*b)*U - c*b*b) % (q*q) == 0
                    if A == c == b == 1:
                        assert (y+1+2*q) % (q*q) == 0
                    links += 1
    print("Shift identities, direct unit counts, square identities", checks, unit, links)


def residue():
    good = set()
    for d in range(-1, 9):
        for p in range(9):
            if p % 3 == 0:
                continue
            m = p*p + d*(p+1)+2
            a, r = divmod(m, 3)
            if r and (2*a+r-2) % 3 == 0:
                assert p % 3 == 1
                good.add(d % 9)
    assert good == {2, 4, 5, 8}
    print("Possible residues of d modulo 9", sorted(good))
    assert 4*(Fraction(1, 4)-Fraction(1, 8)+Fraction(1, 9)) == Fraction(17, 18)
    assert Fraction(16, 1000)+Fraction(8, 1000) < Fraction(1, 18)
    assert Fraction(2, 1000)+Fraction(4, 1000**2) < 1
    print("Constant comparisons passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local()
    residue()
