"""Exact controls for Short lists of divisors for rough weird numbers."""

from math import prod, gcd
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Use assertions")


def increments(k, u, cross):
    """Return marginal costs in units of 1/(100*(k-1))."""
    d = 100 * (k - 1)
    pair = [u * j * (j - 1) // 2 for j in range(k + 1)]
    step = [d * j + pair[j] for j in range(k + 1)]
    costs = [0]
    for ell in range(1, k + 1):
        best = pair[ell]  # m=h=r=0
        for m in range(ell + 1):
            partial = step[m] + pair[ell-m]
            if partial >= best:
                continue
            extra = cross * (ell - m)
            for h in range(m + 1):
                if partial + step[h] >= best:
                    break
                subtotal = partial + step[h] + 2 * pair[m-h]
                if subtotal >= best:
                    continue
                # First nonnegative forward difference, clipped to [0,h].
                r = max(0, min(h, -((d - u*(3*h-3+extra)) // (4*u))))
                value = subtotal + step[r] + 3*pair[h-r] + u*extra*(h-r)
                best = min(value, best)
        costs.append(step[ell] + best)
    delta = [y - x for x, y in zip(costs, costs[1:])]
    assert delta[0] == d and sorted(delta) == delta
    return delta


def family():
    A = Q(147487, 100000)
    assert A**5000 < 2**2803
    for k, u, milli in [
        (2, 100, 1703), (3, 100, 1786), (8, 233, 1911),
        (14, 285, 1962), (26, 355, 2000), (48, 415, 2023),
        (64, 425, 2030), (96, 445, 2037), (128, 460, 2041),
        (256, 460, 2046), (512, 470, 2049), (1024, 470, 2050)
    ]:
        d = 100 * (k - 1)
        p = increments(k, u, 1)
        q = increments(k, u, 0)
        assert all(x <= 2*y for x, y in zip(p, q))
        P, Q0 = prod(p), prod(q)
        assert Q0 <= P
        C = Q(milli, 1000)
        assert A**(16*k) * P**7 * Q0**9 > (C * d * (1 + Q(u, 200)))**(16*k)
        critical = 2 * A / (4 * A - C)
        assert critical < Q(77, 100)
        print(f"C={C}, list at most {k-1}, crossover s={critical}", flush=True)


def progressions():
    # Compare direct congruence counts with the predicted spacing.
    limit = 500
    tested, soluble = 0, 0
    for a in range(1, 401):
        sigma = sum(t for t in range(1, a + 1) if a % t == 0)
        common = gcd(2 * a, sigma)
        for d in range(-50, 51):
            if d == 0:
                continue
            tested += 1
            hits = [v for v in range(1, limit + 1) if (2*a*v + d) % sigma == 0]
            if d % common:
                assert hits == []
                continue
            soluble += 1
            spacing = sigma // common
            assert spacing * abs(d) >= a
            assert all(y - x == spacing for x, y in zip(hits, hits[1:]))
            assert a * len(hits) <= a + abs(d) * limit
    print(f"Progressions tested {tested}, soluble {soluble}")


if __name__ == "__main__":
    family()
    progressions()
