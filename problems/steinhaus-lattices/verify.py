"""Exact finite checks for the lattice Steinhaus manuscript. Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod
from random import Random


def require(value):
    if not value:
        raise ArithmeticError("failed exact identity or inequality")


def exponents():
    for key, weights in [
        ("1.5", [".65", ".51", ".46"]),
        ("2.1", ["1", ".71", ".66"]),
    ]:
        b = F(key)
        beta = [None] + list(map(F, weights))
        reciprocal = [F(0)] + [1 / z for z in beta[1:]]
        reciprocal += reciprocal[-2::-1]
        margins = []
        for j in range(1, 4):
            require(2 - b < j * beta[j] < b)
            if j < 3:
                require(beta[j] > b / 3)
            if key == "1.5":
                require(j * (beta[j] - F("1.2") / 3) < b - F("1.2"))
            for i in range(1, j + 1):
                loss = beta[j] * (reciprocal[j - i] + reciprocal[j + i]) / 2
                require(loss < 1)
                margins.append(1 - loss)
        print("b =", key, "minimum strict concavity margin =", min(margins))
    p, theta, u = F("2.5"), F(".42"), F(".45")
    require(F("2.1") + F(".3") == 2 * F("1.2"))
    require(2 - u > F("1.5"))
    require(3 - p > 0)
    require(u > theta and theta*p < 10)
    require(F(8,64) < F(1,4))
    require(F(7,4)**2 > 3)
    require(theta * p > 1 and u * p > 1)
    print("dyadic margin =", 3 - p, "iteration factor =", theta * p)


def rotation(t):
    return ((1 - t*t) / (1 + t*t), 2*t / (1 + t*t))


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def determinant(M):
    d = len(M)
    out = F(0)
    for perm in permutations(range(d)):
        inversions = sum(perm[i] > perm[j] for i, j in combinations(range(d), 2))
        out += (-1)**inversions * prod(M[i][perm[i]] for i in range(d))
    return out


def phased_frames():
    rng = Random(19458)
    count = 0
    for _ in range(80):
        frame = [[F(i == j) for j in range(3)] for i in range(3)]
        for k, l in [(0, 1), (1, 2), (2, 0)]:
            c, s = rotation(F(rng.randrange(-8, 9), 7))
            x, y = frame[k], frame[l]
            frame[k] = [c*a - s*b for a, b in zip(x, y)]
            frame[l] = [s*a + c*b for a, b in zip(x, y)]
        rotations = [rotation(F(rng.randrange(-9, 10), 6)) for _ in range(3)]
        for scale in [F(1), F(3, 2), F(5)]:
            for angle in [F(-2), F(0), F(3, 7)]:
                c, s = rotation(angle)
                axes = [((u*c - v*s) / scale, scale * (u*s + v*c)) for u, v in rotations]
                lengths = [inner(x, x) for x in axes]
                for j in (1, 2, 3):
                    columns = [[frame[i][k]*a for i in range(3) for a in axes[i]]
                               for k in range(j)]
                    gram = [[inner(x, y) for x in columns] for y in columns]
                    mass, model = F(0), F(0)
                    for subset in combinations(range(3), j):
                        weight = determinant([frame[i][:j] for i in subset])**2
                        mass += weight
                        model += weight*prod(lengths[i] for i in subset)
                    require(mass == 1 and model == determinant(gram))
                    count += 1
    print("exact phased volume identities =", count)


def geometry():
    rng = Random(39858)
    count = 0
    for dimension in (3, 4, 7):
        for _ in range(4000):
            x = tuple(rng.randrange(-3, 4) for _ in range(dimension))
            y = tuple(rng.randrange(-100, 101) for _ in range(dimension))
            z = tuple(rng.randrange(-100, 101) for _ in range(dimension))
            if inner(y, y) < inner(z, z):
                y, z = z, y
            r2, s2 = inner(y, y), inner(z, z)
            delta = sub(y, z)
            w2 = inner(delta, delta)
            require(w2 > 0 and s2 > 0)
            uw, yz = inner(y, delta), inner(y, z)
            b2 = r2 - F(uw**2, w2)
            lam = F(yz, r2)
            require(lam == 1 - F(uw, r2))
            require(s2 == r2 - 2*uw + w2)
            transverse = tuple(a - lam*b for a, b in zip(z, y))
            require(inner(transverse, transverse) == w2*b2/r2)
            xy, xz = sub(x, y), sub(x, z)
            n, m = inner(xy, xy), inner(xz, xz)
            strip = m - s2 - lam*(n-r2)
            require(strip == (1-lam)*inner(x, x)-2*inner(x, transverse))
            v2 = n - F(inner(xy, delta)**2, w2)
            require(n*m-inner(xy, xz)**2 == w2*v2)
            require(-s2-lam*(n-r2)+m == strip)
            count += 1
    print("exact sphere, strip, phase and coarea configurations =", count)


if __name__ == "__main__":
    exponents()
    phased_frames()
    geometry()
    print("All finite checks passed. These checks do not prove the analytic estimates.")
