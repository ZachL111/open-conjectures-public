"""Exact certificates for rank-two matroid independence and base polytopes.

Run with Python 3.9 or later. --direct also derives every independence
numerator from lattice counts, independently of the rank-two formula.
"""

from argparse import ArgumentParser
from math import comb

def coefficients(a, b, tail, base=False):
    """Two large classes, small classes in tail, plus one singleton if base."""
    n = a + b + sum(tail)
    d = n - b
    values = [1]
    for j in range(1, d + 1):
        t = comb(d, j) * comb(b + 1, j)
        t += sum(comb(k, j) * comb(n - k, j - 1)
                 for k in range(a + 1, d))
        t -= sum(comb(k, j) * comb(n - k, j - 1)
                 for r in tail for k in range(j, r + 1))
        t -= int(base and j == 1)
        values.append(t)
    return values


def violation(n, r, t):
    """Lattice points of 2t times the standard simplex exceeding a class cap."""
    # u is the total outside the r chosen coordinates, counting slack, from 0 to t-1.
    term = comb(2 * t + r - 1, r - 1)
    total = 0
    for u in range(t):
        total += term
        term = (term * (2*t-u) * (n-r+u+1)
                // ((2*t-u+r-1) * (u+1)))
    return total


def direct(a, b, ones, h):
    """Check the dimension-n Ehrhart identity at n+1 distinct dilations."""
    n = a + b + ones
    for t in range(n + 1):
        count = (comb(2*t+n, n) - violation(n, a, t) - violation(n, b, t)
                 - ones * (comb(t-1+n, n) if t else 0))
        term, predicted = comb(t+n, n), 0
        for j, hj in enumerate(h[:t+1]):
            predicted += hj * term
            term = term * (t-j) // (t+n-j)
        if predicted != count:
            raise ArithmeticError(('lattice count', t, predicted, count))


def laguerre(h, v):
    """Evaluate p, p', p'' at -1 for p(z) = z^d h(v/z) by Horner."""
    A = B = C = 0
    power = 1
    for coeff in h:
        A, B, C = -A + coeff * power, A - B, 2*B - C
        power *= v
    delta = B*B - A*C
    if delta >= 0:
        raise ArithmeticError('Failed Laguerre certificate')
    return 1000000 * (A*C - B*B) // (A*C)


def partitions(n, limit):
    if n == 0:
        yield ()
    for k in range(1, min(n, limit)+1):
        for rest in partitions(n-k, k):
            yield (k,) + rest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--direct', action='store_true')
    args = parser.parse_args()
    for a, b, M, v in [(561, 600, 3, 660), (558, 613, 6, 336)]:
        h = coefficients(a, b, (1,) * M)
        if args.direct:
            direct(a, b, M, h)
            print(f'All {a+b+M+1} lattice counts agree.')
        margins = [laguerre(coefficients(a, b, tail, base), v)
                   for tail in partitions(M, M) for base in (False, True)]
        print(f'a={a}, b={b}, M={M}, v={v}, degree={len(h)-1}: '
              f'{len(margins)} certificates, minimum margin {min(margins)} ppm')


if __name__ == '__main__':
    main()
