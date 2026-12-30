"""Rational certificate for two local Mellin zeros. Python 3.10+, no imports outside stdlib.

Input: the three laws at 2 in Zhao Yu Ma, arXiv:2310.08791v2, Lemma 7.1(b-d).
The paper proves the analytic remainder bounds and the use of Rouche's theorem.
This file verifies the finite arithmetic in those bounds and comparisons.
"""

from fractions import Fraction as Q
from math import factorial

ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def scale(z, a):
    return z[0]*a, z[1]*a


def mul(z, w):
    x, y = z
    u, v = w
    return x*u-y*v, x*v+y*u


def norm2(z):
    return z[0]**2 + z[1]**2


def log_series(x):
    w = (x-1)/(x+1)
    assert abs(w) <= Q(1, 3)
    h = 2*sum(w**j/j for j in range(1, 20, 2))
    assert abs(h) < Q(7, 10)
    return h


def exp_series(z):
    assert norm2(z) < 16
    answer = ONE
    for j in range(30, 0, -1):
        answer = add(ONE, scale(mul(z, answer), Q(1, j)))
    return answer


def transforms(atoms, z):
    value, derivative = ZERO, ZERO
    for x, probability in atoms:
        assert Q(2, 3) <= x <= 2 and probability > 0
        h = log_series(x)
        term = scale(exp_series(scale(z, h)), probability)
        value = add(value, term)
        derivative = add(derivative, scale(term, h))
    return value, derivative


def laws():
    start = [(Q(2, 3), Q(1, 2)), (Q(1), Q(1, 4))]
    a = start + [(Q(4, 3), Q(1, 8)), (Q(2), Q(1, 8))]
    start = start + [(Q(3, 2), Q(1, 8))]
    b = start + [(Q(5, 3), Q(1, 16)), (Q(2), Q(1, 16))]
    c = start + [(Q(2), Q(1, 48))]
    for j in range(1, 9):
        c.append((2-Q(1, 2**(j+1)), Q(1, 2**(2*j+2))))
        c.append((2-Q(1, 3*2**j), Q(1, 2**(2*j+4))))
    return {"A": a, "B": b, "C": c}


def main():
    centers = {"A": (Q("1.3908"), Q("4.0238")),
               "B": (Q("1.0934"), Q("4.1740"))}
    r = Q(1, 1000)
    error = Q(1, 10**5)
    log_error = Q(2, 21*3**21)/(1-Q(1, 9))
    exp_error = Q(81*4**31, factorial(31))
    assert log_error < Q(1, 10**10)
    # The exponential changes by at most 4*|z|*log_error, and a
    # derivative contributes at most a further 4*log_error.
    assert 24*log_error + exp_error < Q(1, 10**8)
    tail_mass = Q(5, 48*4**8)
    assert 4*tail_mass + Q(1, 10**8) < error
    data = laws()
    for name, atoms in data.items():
        mass = sum(p for _, p in atoms)
        assert mass == 1 - (tail_mass if name == "C" else 0)

    for target, z in centers.items():
        assert norm2(z) < 25 and r < z[0] < 2-r
        assert r < z[1] and (z[1]+r)*Q(7, 10) < 3  # < pi
        for name, atoms in data.items():
            v, d = transforms(atoms, z)
            if name == target:
                assert norm2(v) < (Q(1, 10000)-error)**2
                assert norm2(d) > (Q(1, 4)+error)**2
            else:
                assert norm2(v) > (Q(1, 100)+error)**2
        print(f"Center {target}: |M_{target}| < 1/10000, |M'_{target}| > 1/4, "
              "both other moduli > 1/100.")
    assert Q(1, 10000) + 2*r**2 < r/4
    assert 4*r < Q(1, 100)
    print("Both radius-1/1000 disk comparisons passed in rational arithmetic.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    main()
