"""Finite exact checks of the formulas in Turán equality for operator norm balls.

Only the Python standard library is required. These checks do not certify any
infinite-dimensional analytic step.
"""
from fractions import Fraction as Q
from math import factorial, prod


def require(condition, context):
    if not condition:
        raise ArithmeticError(str(context))


def determinant(rows):
    """Rational elimination, allowing matrices with zero leading diagonal."""
    matrix = [list(map(Q, row)) for row in rows]
    result = Q(1)
    n = len(matrix)
    for i in range(n):
        pivot = next((j for j in range(i, n) if matrix[j][i]), None)
        if pivot is None:
            return Q(0)
        if pivot != i:
            matrix[pivot], matrix[i] = matrix[i], matrix[pivot]
            result = -result
        row = matrix[i]
        result *= row[i]
        for target in matrix[i + 1:]:
            scale = target[i] / row[i]
            for k in range(i + 1, n):
                target[k] -= scale * row[k]
    return result


def rising(x, k):
    return prod((x + i for i in range(k)), start=Q(1))


def grams(rank, d, a):
    """Remove Gamma(b)^rank times the Gaussian scale before elimination."""
    b = d / 2

    def entry(k, gaussian):
        degree = k * a
        if degree % 2:
            return 0
        half = degree // 2
        return rising(b, half) if gaussian else 1 / (b + half)

    return [determinant([[entry(i + j, gaussian) for i in range(rank)]
                         for j in range(rank)]) for gaussian in (True, False)]


def check_gram():
    count = 0
    dims = [Q(i) for i in range(1, 13)]
    dims += [Q(1, 11), Q(1, 3), Q(1, 2), Q(5, 3), Q(25, 4), Q(37, 7)]
    for d in dims:
        b = d / 2
        for k in range(30):
            # Coefficients in the binomial series for the Laplace derivative.
            left = rising(d + 1, 2 * k) / (4**k * rising(b + 1, k))
            require(left == rising(b + Q(1, 2), k), ('Laplace', d, k))
        for r in range(1, 13):
            for a in (1, 2):
                gaussian, cube = grams(r, d, a)
                rhs = prod(rising(b, a*j)*rising(b, a*j+1) for j in range(r))
                require(gaussian**2 == cube*rhs, ('ratio', d, r, a))
                if a == 2:
                    require(gaussian == prod(factorial(j)*rising(b, j)
                                             for j in range(r)), ('Gaussian', d, r))
                    require(cube == prod(factorial(j)**2/rising(b+j, r)
                                         for j in range(r)), ('cube', d, r))
                count += 1
    print('Laplace expansion coefficients:', len(dims) * 30)
    print('Exact determinant ratios:', count)


def check_volume():
    count = 0
    for r in range(1, 11):
        for m in range(r, 16):
            b = m - r + 1
            gaussian, cube = grams(r, Q(2*b), 2)
            volume_over_pi_rm = cube / (gaussian * factorial(b-1)**r)
            expected = prod(Q(factorial(j), factorial(m+j)) for j in range(r))
            require(volume_over_pi_rm == expected, ('volume', r, m))
            count += 1
    print('Complex rectangular volumes:', count)


def check_tangent_maps():
    count = 0
    for s in range(-12, 13):
        for t in range(-12, 13):
            target = (s*s-t*t)**2
            # Two complex skew generators P_ij and Q_ij, split into real parts.
            u = [[t, 0, -s, 0], [0, t, 0, -s],
                 [-s, 0, t, 0], [0, -s, 0, t]]
            # Coordinate matrix on the entries of X for X -> t X J - s J X.
            v = [[0, t, s, 0], [-t, 0, 0, s],
                 [-s, 0, 0, t], [0, -s, -t, 0]]
            # Quaternion q -> t q i - s i q in the real basis 1,i,j,k.
            w = [[0, s-t, 0, 0], [t-s, 0, 0, 0],
                 [0, 0, 0, t+s], [0, 0, -t-s, 0]]
            for block in (u, v, w):
                require(abs(determinant(block)) == target, ('tangent', s, t))
                count += 1
    print('Real Jacobians of off-diagonal tangent blocks:', count)


if __name__ == '__main__':
    check_gram()
    check_volume()
    check_tangent_maps()
    print('All finite checks passed.')
