"""Tests for the degree-capped paper, Python 3.9+. No external libraries.

Small product generators and quadratic forms are checked over the integers.
The asymptotic construction uses floating point only to sample its parameter
choices. All size, edge load and degree checks on those samples are integral.
"""
from itertools import combinations, product
from math import ceil, exp, log, lcm, prod


def positive(a):
    """Strict positive definiteness by fraction-free Schur complements."""
    a = [row[:] for row in a]
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(i))
    den = 1
    for i in range(n):
        pivot = a[i][i]
        if pivot <= 0:
            return False
        for j in range(i + 1, n):
            for h in range(j, n):
                x = pivot * a[j][h] - a[i][j] * a[i][h]
                q, r = divmod(x, den)
                assert not r
                a[j][h] = q
        den = pivot
    return True


def product_check(g, bd, ks):
    n = len(g)
    d = list(map(len, g))
    scale = lcm(*d)
    # Integer masses and jump rates, both in the chain's rescaled time.
    mu = [scale // x for x in d] if bd else d
    M = sum(mu)
    A = [x for x in range(n) if n * mu[x] >= M]
    mass = sum(mu[x] for x in A)
    q = [{y: scale // (d[y] if bd else d[x]) for y in g[x]} for x in range(n)]
    L = [[mu[x] * (sum(q[x].values()) if x == y else -q[x].get(y, 0))
          for y in range(n)] for x in range(n)]
    # Poincare estimate on functions vanishing at 0, using invariance
    # under adding constants. Also test the pinned estimate at each y in A.
    R = H = 1
    while not positive([[M*R*L[i][j] + mu[i]*mu[j] - (i == j)*mu[i]*M
                         for j in range(1, n)] for i in range(1, n)]):
        R *= 2
    for y in A:
        ind = [i for i in range(n) if i != y]
        while not positive([[H*L[i][j] - (i == j)*mu[i] for j in ind]
                             for i in ind]):
            H *= 2

    for k in ks:
        states = [t for t in product(range(n), repeat=k+1) if t[0] not in t[1:]]
        ids = {t: i for i, t in enumerate(states)}
        assert len(states) == n * (n-1)**k
        mat = [[0]*len(states) for t in states]
        # Form (1 + 2/delta) max(R,H/k) E_product - ||F||^2
        # with the common mass and scalar denominators cleared.
        c = (mass + 2*M) * max(k*R, H)
        for i, t in enumerate(states):
            wt = prod(mu[x] for x in t)
            mat[i][i] -= mass*k*wt
            for j, x in enumerate(t):
                for z, rate in q[x].items():
                    dest = t[:j] + (z,) + t[j+1:]
                    v = c*wt*rate
                    mat[i][i] += v
                    if dest in ids:
                        mat[i][ids[dest]] -= v
        assert positive(mat)
    return len(ks)


def small():
    count = 0
    for n in range(2, 5):
        e = list(combinations(range(n), 2))
        for mask in range(1 << len(e)):
            g = [set() for _ in range(n)]
            for i, (x, y) in enumerate(e):
                if (mask >> i) & 1:
                    g[x].add(y)
                    g[y].add(x)
            reach = {0}
            for _ in range(n):
                reach |= set().union(*(g[x] for x in reach))
            if len(reach) != n:
                continue
            for bd in [False, True]:
                count += product_check(g, bd, [1, 2, 3] if n < 4 else [1, 2])
    print("killed product inequalities over the integers", count)


def sample(n, D):
    assert 3 <= D < n
    m = 2 * ((4*n + D-1) // D)
    q, r = divmod(n-m, 3*m//2)
    assert m >= 4 and m % 2 == 0 and q > 0
    assert q*30 >= D and 3*(q+bool(r)) <= D
    assert m + q*(3*m//2) + r == n

    a, L = n/D, log(n)
    w = log(2 + L**3/a)
    B = a + L**3 / w**2
    J = D.bit_length()-8
    eps = w/(8*J)
    assert 0 < eps <= 1/8
    W = max(4, a*eps, n/(4**J))
    N = [ceil((1 << i)*W*exp(eps*(J-i))) for i in range(J+1)]
    N[-1] = max(N[-1], (n + (1 << J) - 1) >> J)
    m = 2*ceil(B) + 2*N[0]
    U = n-m-sum(N)
    assert m >= 4 and m % 2 == 0 and m >= N[0]
    assert 4*m <= n and 4*sum(N) <= n and 2*U >= n
    assert 1 << (J+1) < U
    for i in range(J):
        b = 1 << i
        assert b <= N[i] < N[i+1] <= 3*N[i]
        q, r = divmod(b*N[i+1], N[i])
        assert b*N[i]*(q+bool(r)) <= (b+1)*b*N[i+1]
        assert (b//2 if i else 1) + q + bool(r) <= D
    b = 1 << J
    assert b + b//2 <= D
    q, r = divmod(b*N[-1], U)
    assert q >= 1 and 2*q*U >= b*N[-1]
    assert 2*b + q + bool(r) <= D


def sizes():
    count = 0
    for p in range(18, 54):
        for D in [(1 << p)-1, 1 << p, (1 << p)+1]:
            for n in [D+1, 2*D-1, 4*D, 100*D+7, D*p**2, D*p**3+1, D*D]:
                sample(n, D)
                count += 1
    print("paired degree and size samples", count)
    count = 0
    for x in range(1, 44):
        for y in range(1, 38):
            for r in range(1, y+1):
                load = [0]*y
                for j in range(x):
                    row = {(j*r+i) % y for i in range(r)}
                    assert len(row) == r
                    for i in row:
                        load[i] += 1
                q, s = divmod(x*r, y)
                assert sorted(load) == [q]*(y-s) + [q+1]*s
                count += 1
    print("explicit cyclic block joins", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small()
    sizes()
