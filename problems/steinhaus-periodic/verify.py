"""Exact finite checks accompanying the periodic-configuration Steinhaus proof.

Run with Python 3.9 or later. No external dependencies. These calculations
verify arithmetic and selected algebraic identities, not analytic estimates.
"""

from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Run without -O so assertions are enabled")


def exponents():
    # Rows, unweighted large-frequency estimate, and shell differencing.
    assert F(".4") - (F("1.199") - 2 * F(".4")) == F(".001")
    assert F("1.199") - 2 * F(".599") == F(".001")
    for t in (F(".4"), F(".6"), F("2")):
        for length in (F(".2"), F(".399")):
            j = t - F(".4")
            allowed = max(t - F(".6"), 2 * (t - F(".6")))
            assert max(j - length, 2 * (j - length),
                       (3*j - F(".4") - length)/2) <= allowed
    m, b, l = F(".24"), F(".25"), F(".52")
    assert 4*m < 1 and l == 1 - 2*m and b < l
    assert 3 - 2*m - b == F("2.27")
    assert 3 - 2*m - b - 2*l == F("1.23")
    omega0, omega1 = 1/F(".565"), 1/F(".49")
    assert F("1.76") < omega0 < omega1 < F("2.05")
    margins = []
    for omega in (omega0, omega1):
        for power in (-m, -b, (omega - F("2.27"))/2,
                      (F("1.23")-omega)/2):
            margins.append(omega - 2 - power)
    assert min(margins) == omega0 - F("1.76") > F(".0099")
    print("Minimum shell margin in powers of N =", min(margins))

    # Profile estimates with finite numbers of integrations by parts.
    assert -F(".564")*12 + 14*F(".01") < -6
    assert -F(".564")*F("8.5") + 20*F(".01") < -4
    assert F(".6") * F(".95") > F(".5")
    assert 2 + F(".6") * F("1.2") == F("2.72") < 3
    eps0 = F(".0001")
    assert 2 * (1+eps0/4) - (2+eps0) == -eps0/2
    assert F(".565") / (2+2*eps0) > F(".23") > F(".2")
    assert F(".565") / 6 - 2*eps0*100 > F(".04")
    assert F(".04") > F(".0001")*F("2.72")

    # The first two terms of the tail recurrence.
    c, r, h = F(".599"), F(".565"), F(".86")
    assert 3*c*r > 3*F(".338") > 1
    assert F("2.28")*c*h > F("2.28")*F(".514") > 1
    assert 3*c*r > F("1.015") and 2*c*h > F("1.03")


    # A squared rational test for each inequality
    # (sqrt(1/c) - sqrt(r*b))^2 < r*kappa - margin.
    for b, kappa, margin in (
            (F(11, 6), F(1, 6), F(".0189")),
            (F(7, 4), F(1, 4), F(".0526")),
            (F(3, 2), F(1), F(".427"))):
        a = 1/c + r*b - r*kappa + margin
        assert a > 0 and a*a < 4*r*b/c
        assert margin > F(".018") > F(".005")
        print("Power margin at", (b, kappa), "exceeds", margin)
    assert F(".5995") > c
    for alpha in (F("1"), F("1.5"), F("2.1")):
        target = c + F(".399")*(alpha-1)
        assert target < F(".6") + F(".399")*(alpha-1)
        assert target < F(".5995")*alpha
    assert c + F(".399")/2 > F(".79")
    assert 2*c*r/(1-c) > F("1.68")
    assert 2*F(".79")*r/F(".21") > F("4.2")
    assert c + F(".399")*F("1.1") == F("1.0379") > 1
    print("Final Fourier exponent =", F("1.0379"))


def plus(x, y):
    return (x[0]+y[0], x[1]+y[1])


def scale(a, x):
    return (a*x[0], a*x[1])


def dot(x, y):
    return x[0]*y[0] + x[1]*y[1]


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def left(x):
    return (-x[1], x[0])


def rotate(a, v):
    return plus(scale(v[0], a), scale(v[1], left(a)))


def unit(t):
    t = F(t)
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))


def check_profiles():
    count = 0
    for i, j, s, k in product(range(-3, 4), range(-3, 4),
                              (11, 127, 509), ((5, -8), (21, 19), (-7, 1))):
        theta, a = unit(F(i, 3)), unit(F(j, 4))
        q = F(1, s)
        y = scale(s, theta)
        x = plus(y, scale(-1, rotate(a, k)))

        def projected(z):
            return dot(theta, z) - q*dot(z, z)/2

        t = projected(x)
        grad = plus(theta, scale(-q, x))
        assert 1-2*q*t == dot(grad, grad) == q*q*dot(k, k)
        assert grad == scale(q, rotate(a, k))
        for h in product(range(-2, 3), repeat=2):
            z = plus(x, scale(-1, rotate(a, h)))
            kh = plus(k, h)
            assert projected(z) == q*(s*s-dot(kh, kh))/2
            assert projected(z) == t - dot(grad, rotate(a, h)) - q*dot(h, h)/2
            count += 1
    print("Shifted profile identities checked =", count)


def check_curvature():
    vectors = tuple(product(range(-2, 3), repeat=2))
    n1 = n2 = 0
    for h, k in product(vectors, repeat=2):
        area = det(h, k)
        if not area:
            continue
        for xi, eta in ((2, 3), (-1, 4), (2, 0), (0, 1), (3, -3)):
            # Expand |w + X h + Y k| / |w| through degree three.
            w = plus(scale(xi, h), scale(eta, k))
            r2 = dot(w, w)
            a, b = F(2*dot(w, h), r2), F(2*dot(w, k), r2)
            c, d, e = F(dot(h, h), r2), F(2*dot(h, k), r2), F(dot(k, k), r2)
            xy = d/2-a*b/4
            xxy = 2*(-(a*d+b*c)/4 + 3*a*a*b/16)
            xyy = 2*(-(b*d+a*e)/4 + 3*b*b*a/16)
            assert xy == F(-xi*eta*area**2, r2**2)
            numerator = (eta-xi)*r2-3*xi*eta*dot(w, plus(h, scale(-1, k)))
            assert xxy-xyy == F(-area**2*numerator, r2**3)
            n1 += 1

        for j in range(-2, 3):
            angle = unit(F(j, 3))
            a, b = dot(angle, h), dot(angle, k)
            da, db = dot(left(angle), h), dot(left(angle), k)
            dda, ddb = -a, -b
            if da == 0:
                continue
            # H(a(t)) = b(t), independently via chain rule.
            hp = db/da
            hpp = (ddb-hp*dda)/da**2
            hppp = (-db+hp*da-3*hpp*da*dda)/da**3
            assert hpp*da**3 == area
            assert (1-hp)*hp/hpp == (da-db)*db*da/area
            derivative = 1-2*hp-(1-hp)*hp*hppp/hpp**2
            num = (dda-ddb)*db*da+(da-db)*(ddb*da+db*dda)
            assert derivative == num/(area*da)
            n2 += 1
    print("Dual critical phase tests =", n1)
    print("Projection curvature tests =", n2)

    # Third-order derivatives of y / sqrt((1+x)^2+y^2) at zero
    # from y*(1 - (2x+x^2+y^2)/2 + 3*(2x)^2/8).
    xxy, yyy = 2*(-F(1, 2)+F(3, 8)*4), 6*(-F(1, 2))
    assert (xxy, yyy) == (2, -3)
    for u, v in product(range(-9, 10), repeat=2):
        assert (xxy*v)*(yyy*v)-(xxy*u)**2 == -6*v*v-4*u*u
    print("Differenced Hessian tests =", 19**2)


def check_weights():
    quarter = ((1, 0), (0, 1), (-1, 0), (0, -1))
    motifs = [
        (((0, 0), 1), ((2, 2), 1)),
        (((0, 0), 3), ((1, 3), 4), ((1, 0), 2)),
        (((0, 0), 4), ((1, 2), 3), ((2, 1), 1), ((3, 3), 2)),
    ]
    zeros = 0
    for motif in motifs:
        d = sum(w*w for _, w in motif)
        assert sum(w*v for a, w in motif for b, v in motif if a == b) == d
        total = 0
        for k in product(range(4), repeat=2):
            z = (0, 0)
            corr = (0, 0)
            for a, w in motif:
                z = plus(z, scale(w, quarter[dot(k, a) % 4]))
                for b, v in motif:
                    corr = plus(corr, scale(w*v, quarter[(dot(k, a)-dot(k, b)) % 4]))
            assert corr == (dot(z, z), 0)
            total += dot(z, z)
            zeros += z == (0, 0)
        assert total == 16*d
    assert zeros > 0
    print("Weighted coset frequencies =", 16*len(motifs), "with", zeros, "zeros")


def check_tree():
    # Vertices 1,...,6 form a binary tree under the artificial root 0.
    # Every possible assignment of lengths 0, 1, 3, 7 is tested.
    count = 0
    for values in product((0, 1, 3, 7), repeat=6):
        lengths = (0,) + values
        accumulated = {0}
        previous = {i: 0 for i in range(3, 7)}
        for threshold in (8, 4, 2, 1):
            marked, charged = set(), set()
            paths = {}
            for v in reversed(range(7)):
                candidates = [paths[u] for u in (2*v+1, 2*v+2)
                              if u < 7 and u not in marked]
                tail, path = max(candidates, default=(0, ()))
                assert tail < threshold
                paths[v] = (lengths[v]+tail, (v,)+path)
                if v and lengths[v]+tail >= threshold:
                    marked.add(v)
                    assert charged.isdisjoint(paths[v][1])
                    charged.update(paths[v][1])
            accumulated.update(marked)
            start = {}
            for leaf in range(3, 7):
                path = (0, (leaf-1)//2, leaf)
                endpoint = max(set(path) & accumulated)
                old = previous[leaf]
                assert endpoint >= old
                assert sum(lengths[v] for v in path if v > endpoint) < threshold
                assert sum(lengths[v] for v in path if old < v <= endpoint) <= 2*threshold
                assert start.setdefault(endpoint, old) == old
                previous[leaf] = endpoint
            count += 1
    print("Tree assignments and thresholds =", count)

    # Coefficients of (1+z+...+z^(K-1))^16 by inclusion-exclusion.
    for k in (2, 3, 5, 7, 16):
        coeff = [sum((-1)**j*comb(16, j)*comb(i-j*k+15, 15)
                     for j in range(i//k+1)) for i in range(16*(k-1)+1)]
        assert max(coeff) <= k**15 and min(coeff) >= 1
        assert sum(coeff) == k**16
    print("Spline refinement masks checked =", 5)



def vector_sum(v, w):
    return tuple(x+y for x, y in zip(v, w))


def times(c, v):
    return tuple(c*x for x in v)


def inner(v, w):
    return sum(x*y for x, y in zip(v, w))


def givens(v, seed):
    # Product of rational plane rotations of determinant one.
    y = list(v)
    for j in range(1, len(v)):
        a, b = unit(F(j+seed, 11+j))
        y[0], y[j] = a*y[0]-b*y[j], b*y[0]+a*y[j]
    return tuple(y)


def check_dimensions():
    # All d-dependent exponent conditions are affine. The endpoints
    # d = 3 and 4 check the base and sign of the slope for d >= 3.
    def margins(d):
        return ((d-1) - F(".599")*d - F(".2"),
                (d-1) - F(".5995")*d,
                (d-1) - F(".565")*d,
                F(".564")*(2*d+20-F(d+1, 2)) - F(".02")*(2*d+20) - 4,
                F(".564")*(2*d+20-F(d, 2)-1) - F(".01")*(2*d+20) - 6,
                d - F("2.1"),
                d-3+1)
    assert min(margins(3)) > 0
    assert all(a <= b for a, b in zip(margins(3), margins(4)))
    assert min(margins(2)[3:5]) > 0
    tests = 0
    for d in range(2, 11):
        for seed in range(1, 13):
            k = tuple((((i+2)*seed + i*i) % 13)-6 for i in range(d))
            h = tuple(((i+seed*seed) % 7)-3 for i in range(d))
            w = tuple(((seed + i**2) % 11)-5 for i in range(d))
            ak = givens(k, seed)
            ah = givens(h, seed)
            theta = givens((0,)*(d-1)+(1,), seed-2)
            other = givens((0,)*(d-1)+(1,), seed-1)
            assert inner(theta, theta) == 1 and inner(other, other) == 1
            assert inner(ak, ak) == inner(k, k)
            assert inner(ak, ah) == inner(k, h)
            assert inner(ah, ah) == inner(h, h)
            # Two-vector area via the squares of all two-row minors.
            area2 = sum((h[i]*w[j]-h[j]*w[i])**2
                        for i in range(d) for j in range(i))
            assert area2 == inner(h, h)*inner(w, w)-inner(h, w)**2
            for s in (31, 89):
                q = F(1, s)
                x = vector_sum(times(s, theta), times(-1, ak))
                gradient = vector_sum(theta, times(-q, x))
                t = inner(theta, x)-q*inner(x, x)/2
                assert inner(gradient, gradient) == 1-2*q*t
                assert gradient == times(q, ak)
                kh = vector_sum(k, h)
                u = vector_sum(x, times(-1, ah))
                assert inner(theta, u)-q*inner(u, u)/2 == q*(s*s-inner(kh, kh))/2


                # Differentiate the second phase at fixed first phase
                # and compare with its affine part and displayed remainder.
                x = tuple(F(t, 50) for t in w)
                q2 = F(1, s+seed+1)
                g = vector_sum(theta, times(-q, x))
                g2 = vector_sum(other, times(-q2, x))
                assert g[-1] != 0
                actual = tuple(g2[j]-g2[-1]*g[j]/g[-1] for j in range(d-1))
                b = q2-q
                corr = (other[-1]-theta[-1]-b*x[-1])/(theta[-1]-q*x[-1])
                predicted = tuple(other[j]-theta[j]-b*x[j] -
                                  corr*(theta[j]-q*x[j]) for j in range(d-1))
                assert actual == predicted
                tests += 1
    print("Rational rotations and profile gradients in dimensions 2 to 10 =", tests)

    masks = 0
    for d in range(2, 11):
        order = 2*d + 22
        for k in (2, 3, 5):
            coeff = [1]
            for _ in range(order):
                expanded = [0]*(len(coeff)+k-1)
                for i, c in enumerate(coeff):
                    for j in range(k):
                        expanded[i+j] += c
                coeff = expanded
            assert max(coeff) <= k**(order-1)
            assert sum(coeff) == k**order
            masks += 1
    print("Dimension-specific spline refinement masks checked =", masks)


if __name__ == "__main__":
    exponents()
    check_profiles()
    check_curvature()
    check_weights()
    check_tree()
    check_dimensions()
    print("All finite checks passed.")
