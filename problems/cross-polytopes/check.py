"""Finite checks for the octahedral quadrature. Python 3.9+, standard library.

These checks exercise the nodes, weights, combinatorics and both sampling
identities. The contour argument in the paper is independent of this code.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, cos, factorial, fsum, pi, sin


if not __debug__:
    raise RuntimeError("These tests require assertions (do not run with -O).")


def verify_multiplicity(radius):
    # Aggregate the threefold lattice by signed-permutation orbits. Compare
    # coefficients multiplied by three, so all counts are exact integers.
    lattice = {}
    repeated = {}
    r = range(-radius, radius + 1)
    for k, ell, n in product(r, repeat=3):
        key = tuple(sorted(map(abs, (k, ell, n))))
        if len(set(key)) < 3:
            four_or_zero = 4 if len({k % 2, ell % 2, n % 2}) > 1 else 0
            lattice[key] = lattice.get(key, 0) + four_or_zero
    for k, n in product(r, repeat=2):
        key = tuple(sorted(map(abs, (k, k, n))))
        weight = 2 if k % 2 != n % 2 else 0
        repeated[key] = repeated.get(key, 0) + (12 if k else 6) * weight
    assert repeated == lattice
    return len(lattice)


def cot_minus_pole(s):
    # The cancellation at the deleted pole can be severe. Use the series
    # of cot(s) - 1/s and its derivative when s is small.
    if s < 0.05:
        cs = (-1 / 3, -1 / 45, -2 / 945, -1 / 4725, -2 / 93555)
        return (fsum(c * s ** (2*i + 1) for i, c in enumerate(cs)),
                fsum((2*i + 1)*c * s ** (2*i) for i, c in enumerate(cs)))
    return cos(s)/sin(s) - 1/s, -1/sin(s)**2 + 1/s**2


def q_pair(n, k, s):
    # t = k*pi + s, 0 < s < pi. Here n,k are nonnegative.
    t = k*pi + s
    if n == k:
        a, b = cot_minus_pole(s)
        return (a + 1/t - 1/(2*k*pi + s),
                b - 1/t**2 + 1/(2*k*pi + s)**2)
    u, v = (k - n)*pi + s, (k + n)*pi + s
    return (cos(s)/sin(s) + 1/t - 1/u - 1/v,
            -1/sin(s)**2 - 1/t**2 + 1/u**2 + 1/v**2)


def nodes(n, cutoff):
    # For n>0 the interval spanning the omitted pole at n*pi has
    # its unique root to the right of n*pi, since Q_n(n*pi)=1/(2*n*pi).
    # For n=0 the root in (-pi,pi) is zero and is handled separately.
    for k in range(cutoff):
        if (n == 0 and k == 0) or k == n - 1:
            continue
        lo, hi = 0., pi
        for _ in range(57):
            s = (lo + hi)/2
            val, _ = q_pair(n, k, s)
            if val > 0:
                lo = s
            else:
                hi = s
        s = (lo + hi)/2
        val, der = q_pair(n, k, s)
        t = k*pi + s
        assert abs(val) < 1e-11 and der < 0
        assert k*pi < t < (k+1)*pi
        w = 1. - (-1)**(k+n) * cos(s)
        b = -w/(sin(s)**2 * der)
        assert 0 < b <= pi*pi/2 + 1e-11
        # Independent repeated-coordinate zero condition for the octahedron.
        z = n*pi
        residual = (t*t + z*z)*sin(t)/t - (t*t - z*z)*cos(t)
        assert abs(residual) <= 3e-12*(1 + t*t + z*z)
        yield t, b


def sinc(x):
    return sin(x)/x if x else 1.


def factors(width, shift, carrier, power=12):
    # A symmetric pair of translates of a modulated B-spline of degree
    # power - 1 is supported on [-width-|shift|, width+|shift|].
    a, c = F(width)/power, F(shift)
    assert abs(c) < a*power
    g0 = sum((-1)**j * comb(power, j) *
             max(F(0), c + power*a - 2*j*a)**(power-1)
             for j in range(power+1))/((2*a)**power * factorial(power-1))
    f0 = float(g0)*cos(float(c)*carrier)
    aa, cc = float(a), float(c)
    def spectrum(t):
        return 0.5*cos(cc*t)*(sinc(aa*(t-carrier))**power +
                             sinc(aa*(t+carrier))**power)
    return spectrum, f0


def two_dimensional(table, u, v):
    p, _ = factors(*u)
    q, _ = factors(*v)
    assert sum(F(x[0])+abs(F(x[1])) for x in [u, v]) < 2
    K = len(table)-1
    sign = lambda n: 2 if n else 1
    p_grid = [sign(k)*p(k*pi) for k in range(K+1)]
    q_grid = [sign(k)*q(k*pi) for k in range(K+1)]
    lhs = 2*fsum(fsum(p_grid[(n+1) % 2::2])*y for n, y in enumerate(q_grid))
    node_sum = fsum(y * fsum(2*b*p(t) for t, b in row)
                    for row, y in zip(table, q_grid))
    atom = 1.5*p(0)*q(0)
    rhs = p(0)*fsum(q_grid[1::2]) + atom + node_sum
    assert abs(lhs-rhs) < 2e-9*max(1, abs(lhs))
    assert abs(lhs-(rhs-atom)) > 1e-4  # Omit the t=n=0 residue.
    return abs(lhs-rhs)/max(1, abs(lhs))


def three_dimensional(table, spec):
    assert 3*(F(spec[0])+abs(F(spec[1]))) < 2
    p, f0 = factors(*spec)
    grid = [(2 if k else 1)*p(k*pi) for k in range(len(table))]
    even, odd = grid[::2], grid[1::2]
    E, O = fsum(even), fsum(odd)
    distinct = 4*((E**2-fsum(x*x for x in even))*O +
                  (O**2-fsum(x*x for x in odd))*E)
    correction = 4*fsum(y*fsum(2*b*p(t)**2 for t, b in row)
                         for row, y in zip(table, grid))
    atom = 6*p(0)**3
    lhs, rhs = 8*f0**3, distinct + atom + correction
    assert abs(lhs-rhs) < 3e-9*max(1, abs(lhs))
    assert abs(lhs-(rhs-atom/2)) > 1e-5  # Halve the zero-frequency weight.
    return abs(lhs-rhs)/max(1, abs(lhs))


def main():
    print("PASS exact orbit counts", verify_multiplicity(15))
    N = 144
    table = [list(nodes(n, N)) for n in range(N+1)]
    count = sum(map(len, table))
    print("PASS positive roots, weights and transform zeros", count)
    two_tests = [
        (("0.81", "0.05", 2), ("0.94", "0.12", 1)),
        (("1.25", "0.04", 5), ("0.64", "-0.03", 7)),
        (("0.67", "0.11", 3), ("0.97", "0.19", 4)),
        (("1.46", "0.02", 1), ("0.48", "-0.02", 9)),
    ]
    three_tests = [("0.65", "0", 0), ("0.60", "0.04", 7),
                   ("0.54", "-0.12", 4), ("0.58", "0.08", 12),
                   ("0.46", "0.20", 10)]
    for k in (N//2, N):
        sub = [[(t,b) for t,b in row if t < k*pi] for row in table[:k+1]]
        err2 = max(two_dimensional(sub, x, y) for x, y in two_tests)
        err3 = max(three_dimensional(sub, x) for x in three_tests)
        assert max(err2,err3) < 3e-9
        print(f"PASS cutoffs +/-{k} pi, {len(two_tests)} diamond and "
              f"{len(three_tests)} octahedral tests, normalized errors < 3e-9")
    print("PASS omitted-atom and half-atom negative controls")
    print("Finite consistency checks only. The proof uses no numerical bounds.")


if __name__ == "__main__":
    main()
