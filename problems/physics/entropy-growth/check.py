"""Independent checks for the Hartman–Maldacena growth manuscript.

Python 3 with SymPy and mpmath. Assertions cover selected dimensions and
sample families. They do not replace the comparison proof.
"""

from functools import lru_cache

import mpmath as mp
import sympy as sp


def ricci(d, areal):
    """Compute mixed Ricci components directly from the diagonal metric."""
    t, z, k = sp.symbols("t z k", real=True)
    x = sp.symbols(f"x0:{d - 1}", real=True)
    coords = (t, z) + x
    n = len(coords)
    a, b = [sp.Function(name)(z) for name in ("a", "b")]
    omega = (1 + k * sum(s**2 for s in x) / 4) ** -2
    # Evaluate at the transverse origin only AFTER taking derivatives.
    origin = dict.fromkeys(x, 0)
    if areal:
        g = [-a * b**2, 1 / a] + [z**2 * omega] * len(x)
    else:
        g = [-a / z**2, 1 / (a * b**2 * z**2)] + [omega / z**2] * len(x)

    @lru_cache(None)
    def connection(i, j, m):
        return (
            (sp.diff(g[i], coords[j]) if i == m else 0)
            + (sp.diff(g[i], coords[m]) if i == j else 0)
            - (sp.diff(g[j], coords[i]) if j == m else 0)
        ) / (2 * g[i])

    def mixed(j):
        result = 0
        for i in range(n):
            result += sp.diff(connection(i, j, j), coords[i])
            result -= sp.diff(connection(i, j, i), coords[j])
            for m in range(n):
                result += connection(i, i, m) * connection(m, j, j)
                result -= connection(i, j, m) * connection(m, j, i)
        return sp.factor((result / g[j]).subs(origin))

    rt, rz, rx = map(mixed, range(3))
    if areal:
        # Here z is r, a is F and b is y. Set 8 pi G_N = 1.
        trace = rt + rz + (d - 1) * rx
        tt = rt - trace / 2 - d * (d - 1) // 2
        rr = rz - trace / 2 - d * (d - 1) // 2
        mass = z ** (d - 2) * (z**2 + k - a)
        B = d * z ** (d - 1) + k * (d - 2) * z ** (d - 3)
        P = z ** (d - 2) * a * b
        assert sp.simplify(mass.diff(z) + 2 * z ** (d - 1) * tt / (d - 1)) == 0
        assert sp.simplify(P.diff(z) - b * (B + z ** (d - 1) * (tt + rr) / (d - 1))) == 0
        assert sp.simplify(a * b.diff(z) / b - z * (rr - tt) / (d - 1)) == 0
    else:
        D = -b * a.diff(z) * z ** (1 - d)
        L = 2 * (d - 2)
        radial = (d - 1) * z * a * b * b.diff(z)
        transverse = z ** (d + 1) * b / 2 * (L * k * z ** (1 - d) / b - D.diff(z))
        w = D / b
        rhs = b.diff(z) / b * (-2 * (d - 1) * a / z**d - w) + L * k * z ** (1 - d) / b**2
        assert sp.simplify(rz - rt - radial) == 0
        assert sp.simplify(rx - rt - transverse) == 0
        assert sp.simplify(rx - rz - z ** (d + 1) * b**2 / 2 * (rhs - w.diff(z))) == 0


def shell(B):
    """d=3 example, C^2 quintic interpolation on the transition interval.

    Integrate the transition once in t=z/delta and use elementary
    antiderivatives on the two constant pieces. All numbers use 60 digits.
    """
    B = sp.Integer(B)
    t = sp.Symbol("t", positive=True)
    u = t - 1
    h = 1 - (1 - 1 / B) * (10 * u**3 - 15 * u**4 + 6 * u**5)

    def primitive(expr):
        # Each integrand is a Laurent polynomial.
        result = sp.S.Zero
        for term in sp.Add.make_args(sp.expand(expr)):
            coef, power = term.as_coeff_exponent(t)
            assert not coef.has(t)
            result += coef * (sp.log(t) if power == -1 else t**(power+1)/(power+1))
        return result

    def piece(expr):
        A = primitive(expr)
        return A.subs(t, 2) - A.subs(t, 1)

    A = primitive(t**2 * h)
    I0 = sp.Rational(1, 3) + A - A.subs(t, 1)
    constants = (I0.subs(t, 2), sp.Rational(1, 6) + piece(h * I0 / t**2), piece((h - 1) / t**2), B)
    i0, j0, r0, B = [mp.mpf(str(sp.N(v, 65))) for v in constants]

    def values(H, delta):
        k = -1 / H**2
        I = delta**3 * i0 + (1 - 8 * delta**3) / (3 * B)
        tail = 1 / (2 * delta) - 1
        J = delta**2 * j0 + (i0 - 8 / (3 * B)) * delta**3 * tail / B + (1 - 4 * delta**2) / (6 * B**2)
        R = r0 / delta + (1 / B - 1) * tail
        D = (1 + 2 * k * J) / I
        M = H**3 * (D + 2 * k - 2 * k * R) / 3
        c = (D / B + 2 * k / B**2) / 3
        assert D > 0 and c > 0
        return M, lambda z: (c * (z**3 - 1) - k / B**2 * (z**2 - 1)) / z**4

    return values


def samples():
    mp.mp.dps = 60
    one = mp.mpf(1)
    profile = shell(2)
    print("Hyperbolic, fixed M=1, d=3, B=2")
    for H in map(mp.mpf, (3, 10, 30, 100)):
        lo, hi = mp.mpf("1e-8"), one / 3
        assert profile(H, lo)[0] < 1 < profile(H, hi)[0]
        for _ in range(180):
            mid = (lo + hi) / 2
            if profile(H, mid)[0] < 1:
                lo = mid
            else:
                hi = mid
        mass, growth = profile(H, mid)
        assert abs(mass - 1) < mp.mpf("1e-39")
        sample = H**4 * growth(mp.mpf(2))
        assert sample > H**4 / 10
        print(f"H={int(H):3}, delta={mp.nstr(mid, 10)}, G^2 >= {mp.nstr(sample, 10)} (rounded)")

    print("Hyperbolic, fixed H=1, d=3, sample at planar peak")
    peak = mp.root(4, 3)
    planar = 3 / peak**4
    previous = one / 4  # max of (z^2-1)/z^4 for H=1, K=-1
    for B in (2, 8, 32, 128):
        _, growth = shell(B)(one, mp.mpf("1e-6"))
        value = growth(peak)
        assert previous < value < planar
        previous = value
        print(f"B={B:3}, sampled G^2={mp.nstr(value, 10)}")
    print(f"Planar squared factor at H=1 is {mp.nstr(planar, 10)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    for dimension in (3, 4, 5):
        for areal in (True, False):
            ricci(dimension, areal)
        print(f"Ricci and Einstein identities passed for d={dimension}")
    samples()
