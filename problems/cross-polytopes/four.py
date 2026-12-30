"""Finite checks for the four-dimensional quadrature, Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cos, fsum, pi, sin

from check import factors, sinc


def exact_coefficients():
    def ed(c):
        x = 1/(c+F(1, 3))
        return -x/3+x*x/45, -x/2
    def tensor(c):
        e, d = ed(c)
        a, b = ed(-c)
        return (1, e+a, d+b, e*a, d*a+e*b, d*b)
    # Terms are XX, XH, X(partial_v^2 G), H(0), H''(0), mixed fourth.
    row = [x+3*y for x, y in zip(tensor(F(0)), tensor(F(2, 3)))]
    assert row == [4, F(16, 15), 0, F(-12, 25), F(-4, 5), 0]
    e, d = ed(F(1, 3))
    assert (row[1]*e, row[1]*d) == (row[3], row[4])
    assert 8*e + 3 == 1-2*F(4, 5) and 8*d == -6
    print("PASS exact tensor coefficients and central cancellation")


def exact_counts(radius):
    # Compare orbit counts against the original four independent indices.
    # Multiply the coefficient of each term in the repeated-pair identity by 6.
    a, b, c, d, e = [Counter() for _ in range(5)]
    R = range(-radius, radius+1)
    count = 0
    for x in product(R, repeat=4):
        count += 1
        if len({i % 2 for i in x}) != 1:
            continue
        key = tuple(sorted(map(abs, x)))
        kind = sorted(Counter(key).values())
        if kind == [1, 3]:
            a[key] += 6
        if kind == [1, 1, 2]:
            a[key] += 1
        if kind == [2, 2]:
            c[key] += 1
        if kind == [4]:
            e[key] += 1
    for k, n in product(R, repeat=2):
        if k % 2 != n % 2 or abs(n) == abs(k):
            continue
        key = tuple(sorted(map(abs, [k, k, n, n])))
        i, j = (k+n)//2, (k-n)//2
        assert i and j and i+j == k and i-j == n
        d[key] += 3*(2 if k else 1)*(2 if n else 1)
    assert c == d
    for k, n, m in product(R, repeat=3):
        if abs(n) == abs(m) or not (k % 2 == n % 2 == m % 2):
            continue
        key = tuple(sorted(map(abs, [k, k, n, m])))
        two_alpha = (2 if k else 1)*(2 if abs(k) in (abs(n),abs(m)) else 1)
        b[key] += 6*two_alpha
    assert a == b
    assert e == Counter({(k,)*4: 16 if k else 1 for k in range(radius+1)})
    print(f"PASS orbit counts from {count} ordered quadruples")


def bracket_zero(fun, lo, hi):
    lo, hi = lo+1e-6, hi-1e-6
    assert fun(lo) > 0 and fun(hi) < 0
    for _ in range(53):
        m = (lo+hi)/2
        if fun(m) > 0:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def mu(c, cutoff):
    def J(t):
        return (cos(t)/sin(t)-1/t)/t
    # c = -2/3 has a node strictly below pi.
    for k in range(0 if c < -1/3 else 1, cutoff):
        t = bracket_zero(lambda x: J(x)-c, k*pi, (k+1)*pi)
        w = 1/(1 - sinc(t)**2 + c*sin(t)**2)
        assert abs(J(t)-c) < 1e-9 and w > 0
        if c == 0:
            assert abs(w-(1+1/t**2)) < 1e-11
        yield t, 2*w  # account for both signs


def pair_nodes(n, m, cutoff):
    assert n > m >= 0 and n % 2 == m % 2
    p = (-1)**n
    a, b = (n*pi)**2, (m*pi)**2
    def L(t):
        s = t*t
        ratio = cos(t/2)/sin(t/2) if p == 1 else -sin(t/2)/cos(t/2)
        return 1/s + ratio/(2*t) - 1/(s-a) - 1/(s-b)
    endpoints = [k*pi for k in range(2-n % 2, cutoff+1, 2)]
    if n % 2:
        endpoints.append((cutoff+1)*pi)
    for left, right in zip([0] + endpoints, endpoints):
        t = bracket_zero(L, left, right)
        if t >= cutoff*pi:
            continue
        s, W = t*t, 1-p*cos(t)
        A = p*sin(t)/(2*t*W)
        Lp = (-1/s**2 - A*A/2 - 1/(8*s) - A/(2*s)
              + 1/(s-a)**2 + 1/(s-b)**2)
        mass = -1/(4*s*W*Lp)
        # Direct residual of the derivative of s W/(s-a)/(s-b).
        residual = (W + p*t*sin(t)/2) - s*W*(1/(s-a)+1/(s-b))
        assert abs(residual) < 1e-8 and mass > 0
        yield t, 2*mass


def grid_parts(v):
    # v already accounts for signs. All coordinates must have equal parity.
    S1111, S211, S22 = [], [], []
    for group in (v[0::2], v[1::2]):
        sym = [1., 0., 0., 0., 0.]
        for x in group:
            for i in (4, 3, 2, 1):
                sym[i] += x*sym[i-1]
        S1111.append(24*sym[4])
        S211.append(12*fsum(x*x*(sym[2]-x*(sym[1]-x)) for x in group))
        S22.append(3*(fsum(x*x for x in group)**2 - fsum(x**4 for x in group)))
    return fsum(S1111), fsum(S211), fsum(S22)


def sample(K):
    assert K % 2 == 0
    sign = lambda k: 2 if k else 1
    p, f0 = factors("0.48", "0.01", 2)
    v = [sign(k)*p(k*pi) for k in range(K+1)]
    S1111, S211, S22 = grid_parts(v)
    G = lambda u, w: p(u+w)**2*p(u-w)**2
    H = lambda u: p(u)**4
    axis = lambda u: p(2*u)**2*p(0)**2
    X = [(k*pi, 2) for k in range(1, K+1)]
    Z, D, A, B = [list(mu(c, K)) for c in (0, 1/3, 2/3, -2/3)]
    def tensor(U, V):
        return fsum(a*b*G(x, y) for x, a in U for y, b in V)
    def act(U, f):
        return fsum(a*f(x) for x, a in U)
    tensor0 = tensor(Z, Z)
    delta = tensor0 + 3*tensor(A, B) - 4*tensor(X, X) - F(16, 15)*act(D, H)
    assert abs(delta) < 2e-7
    assert tensor0 > 2*act(Z, axis)
    # A second test has first-coordinate support radius greater than one.
    # This makes the exceptional subtraction at the origin numerically large.
    q = lambda t: cos(.90*t)*sinc(.60*t/10)**10
    r = lambda t: sinc(.245*t/10)**10
    q2 = -.90**2-.60**2/30
    w = [sign(k)*r(k*pi) for k in range(K+1)]
    P, T, U = [], [], []
    count = 0
    for n in range(2, K+1):
        for m in range(n % 2, n, 2):
            row = list(pair_nodes(n, m, K))
            count += len(row)
            P.append(2*v[n]*v[m]*fsum(b*p(t)**2 for t, b in row))
            T.append(2*w[n]*w[m]*act(row, q))
            U.append(2*w[n]*w[m]*fsum(
                (.5 if k==0 else 2)*(2 if k in (n,m) else 1)*q(k*pi)
                for k in range(n % 2, K+1, 2)))
    special = act(X, lambda x:q(2*x))-.8-6*q2-act(Z, lambda x:q(2*x))
    assert abs(special) > .1
    assert abs(fsum(U)-fsum(T)-special) < 3e-6
    rhs = (S1111 + 5*S211/6 + S22 + 2*fsum(P) + 2*act(X, axis)
           + 8*act(D, H) + 3*H(0) - 2*act(Z, axis))
    lhs = 2*f0**4
    assert abs(lhs-rhs) < 1e-7*max(1,abs(lhs))
    assert abs(lhs-rhs+3*H(0)) > .5
    print(f"PASS cutoff {K} pi, {count} pair roots, square and diamond formulas")
    print("PASS four-dimensional identity and omitted-origin negative controls")


if __name__ == "__main__":
    exact_coefficients()
    exact_counts(11)
    for cutoff in (48, 80):
        sample(cutoff)
    print("These four-dimensional floating-point tests do not certify tails.")
