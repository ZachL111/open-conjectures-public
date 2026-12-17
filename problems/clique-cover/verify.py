"""Finite exact checks only. Python 3 standard library. Run without -O."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import prod


def dot(x, y):
    assert len(x) == len(y)
    return sum(a * b for a, b in zip(x, y))


def mv(a, x):
    return [dot(row, x) for row in a]


def solve(a, rhs):
    """Gauss-Jordan elimination, including the empty system."""
    t = [list(row) + [x] for row, x in zip(a, rhs)]
    for i in range(len(t)):
        pivot = next(j for j in range(i, len(t)) if t[j][i])
        t[i], t[pivot] = t[pivot], t[i]
        t[i] = [x / t[i][i] for x in t[i]]
        for j in range(len(t)):
            if i != j:
                t[j] = [x - t[j][i] * y for x, y in zip(t[j], t[i])]
    return [row[-1] for row in t]


def check(name, n, weights):
    vtx = range(n)
    scale = Q(n - 1, 2 * sum(weights))
    w = [[Q(0)] * n for _ in vtx]
    for (i, j), a in zip(combinations(vtx, 2), weights, strict=True):
        w[i][j] = w[j][i] = scale * a
    d = list(map(sum, w))
    z = [a * n / (n - 1) for a in d]
    u = [a / n for a in z]
    pi = [a / (n - 1) for a in d]
    assert sum(z) == n and u == pi
    lap = [[(d[i] if i == j else -w[i][j]) for j in vtx] for i in vtx]
    a = [[(z[i] if i == j else 0) - lap[i][j] - u[i] * z[j]
          for j in vtx] for i in vtx]
    assert all(sum(row) == 0 for row in a)

    def dynamic(xi, speed, initial):
        # Solve by the visited set, with no inclusion-exclusion.
        @lru_cache(None)
        def value(mask):
            if mask == (1 << n) - 1:
                return [Q()] * n
            visited = [i for i in vtx if mask >> i & 1]
            matrix = [[lap[i][j] + (xi * z[i] if i == j else 0)
                       for j in visited] for i in visited]
            rhs = [speed[i] + sum(w[i][j] * value(mask | (1 << j))[j]
                                  for j in vtx if j not in visited)
                   for i in visited]
            ans = [Q()] * n
            for i, x in zip(visited, solve(matrix, rhs)):
                ans[i] = x
            return ans
        return sum(initial[i] * value(1 << i)[i] for i in vtx)

    target = (n - 1) * sum(Q(1, i) for i in range(1, n))
    p = [Q(1, 3 + i) for i in vtx]   # Independent formal variables p_i.
    odds = [x / (1 - x) for x in p]
    no_hit = prod(1 - x for x in p)
    steps = dynamic(Q(0), d, pi)
    assert steps >= target
    assert (steps == target) == (len(set(weights)) == 1)
    speed_loop = [x + Q(i, n) for i, x in enumerate(d)]
    start_loop = [x / sum(speed_loop) for x in speed_loop]
    loop_steps = dynamic(Q(0), speed_loop, start_loop)
    assert loop_steps > target
    checked = 0
    for xi in (Q(0), Q(1, 7), Q(1, 2)):
        kinv = [[(z[i] if i == j else Q()) - a[i][j] / (1 + xi)
                 for j in vtx] for i in vtx]
        k = [solve(kinv, [Q(i == j) for j in vtx]) for i in vtx]
        assert mv(k, z) == [1] * n
        b = [[z[i] * k[i][j] * z[j] - (z[i] if i == j else 0)
              for j in vtx] for i in vtx]
        assert all(sum(row) == 0 for row in b)
        for i in vtx:
            for j in vtx:
                assert b[i][j] == (a[i][j] / (1 + xi)
                                   + dot(a[i], mv(k, a[j])) / (1 + xi)**2)
        sums = [Q()] * 5
        for mask in range(1, 1 << n):
            s = [i for i in vtx if mask >> i & 1]
            other = [i for i in vtx if i not in s]
            sign = (-1)**(len(s) + 1)
            ks = [[k[i][j] for j in s] for i in s]
            rho = solve(ks, [Q(1)] * len(s))
            f = sum(rho)
            mat = [[lap[i][j] + (xi * z[i] if i == j else 0)
                    for j in other] for i in other]

            def killed(x, y):
                return dot([x[i] for i in other],
                           solve(mat, [y[i] for i in other]))

            exact = killed(u, u)
            assert exact == (1 + xi) / (n * xi + f) - Q(1, n)
            sums[0] += sign * exact
            sums[1] += sign * killed(pi, d)
            sums[2] += sign * killed(start_loop, speed_loop)
            # Direct Taylor inverse of K(x)_SS applied to ones, versus
            # the sum over walks with each intermediate factor 1/z_i.
            bs = [[b[i][j] for j in s] for i in s]
            pmat = [[b[i][j] / (z[i] * z[j]) for j in s] for i in s]
            y = [z[i] for i in s]
            path = [Q(1)] * len(s)
            for degree in range(5):
                assert y == [z[i] * t for i, t in zip(s, path)]
                if degree == 1:
                    assert sum(y) == -sum(map(sum, bs))
                y = [-z[i] * t for i, t in zip(s, mv(pmat, y))]
                path = [-t / z[i] for i, t in zip(s, mv(bs, path))]
            mult = sign * prod(p[i] for i in s)
            sums[3] += mult
            sums[4] += mult * sum(map(sum, bs))
            checked += 1

        assert sums[0] == dynamic(xi, u, u)
        if not xi:
            assert steps == sums[1] and loop_steps == sums[2]
            assert steps == (n - 1) * sums[0]
        assert sums[3] == 1 - no_hit
        assert sums[4] == no_hit * (
            sum(b[i][i] * (odds[i] + odds[i]**2) for i in vtx)
            - dot(odds, mv(b, odds)))
    print(f"{name}: n={n}, systems={checked}, E_pi C={steps}, target={target}")


def bipartite(m):
    # Complete bipartite graph with two classes of m vertices each.
    # f(a,b) and g(a,b) are remaining cover times when a and b vertices
    # are still missing and the next step is right or left respectively.
    f, g = {(0, 0): Q(0)}, {(0, 0): Q(0)}
    for a in range(m + 1):
        for b in range(m + 1):
            if a + b == 0:
                continue
            x, y = Q(a, m), Q(b, m)
            c = 1 + (y * g[a, b - 1] if b else 0)
            d = 1 + (x * f[a - 1, b] if a else 0)
            f[a, b] = (c + (1 - y) * d) / (1 - (1 - x) * (1 - y))
            g[a, b] = d + (1 - x) * f[a, b]
            assert f[a, b] == c + (1 - y) * g[a, b]
    n = 2 * m
    actual = f[m - 1, m]
    harmonic = sum(Q(1, i) for i in range(1, n))
    # Nonzero normalized Laplacian eigenvalues are (n-1)/n, with
    # multiplicity n-2, and 2(n-1)/n, with multiplicity one.
    trace = Q(n * (n - 2), n - 1) + Q(n, 2 * (n - 1))
    approx = harmonic * trace
    delta = Q(0)
    from math import comb
    for a in range(m + 1):
        for b in range(m + 1):
            if a + b == 0:
                continue
            # B=K-I has eigenvalue 1/(n-1) on within-class
            # fluctuations and -(n-2)/(2(n-1)) on the class contrast.
            q = Q(a + b, n - 1) - Q(a*a + b*b, m * (n - 1))
            q -= Q((n - 2) * (a - b)**2, 2*n*(n - 1))
            delta += (-1)**(a+b+1) * comb(m, a) * comb(m, b) * q / (a+b)**2
    assert (n - 1) * (harmonic + delta) == approx
    assert actual >= (n - 1) * harmonic
    print(f"K_({m},{m}): cover={float(actual):.8f}, trace estimate={float(approx):.8f}, "
          f"difference={float(actual-approx):+.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check("uniform", 5, [1] * 10)
    check("unequal degrees", 5, [1, 9, 11, 2, 3, 5, 4, 8, 3, 12])
    check("equal degrees", 4, [7, 2, 5, 5, 2, 7])
    check("missing edges", 6, [3, 0, 0, 4, 1, 2, 5, 0, 3, 0, 5, 0, 6, 2, 0])
    check("small perturbation", 4, [1000001] + [1000000] * 5)
    for m in (4, 8, 16, 32, 64):
        bipartite(m)
    print("All finite rational checks passed.")
