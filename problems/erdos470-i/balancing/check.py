"""Finite checks accompanying Balancing divisors in two arithmetic congruences.

The models use integer log weights, not primes of the indicated sizes.
The analytic bounds in the paper are independent of this program.
"""

from itertools import accumulate
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Checks require assertions enabled")


def factors(n):
    p = 2
    while p * p <= n:
        power = 1
        while n % p == 0:
            n //= p
            power *= p
        if power > 1:
            yield p, power
        p += 1
    if n > 1:
        yield n, n


def value(group, sign):
    if sign == 1:
        return prod((p * z - 1) // (p - 1) for p, z in group)
    return prod(z - z // p for p, z in group)


def arithmetic(stop):
    count = dict.fromkeys((1, -1), 0)
    equal = dict.fromkeys(count, 0)
    for n in range(2, stop + 1):
        fs = list(factors(n))
        for sign, a, b in [(1, 2, 1), (-1, 1, 2)]:
            f = value(fs, sign)
            c = b * f - a * n
            if c == 0:
                continue
            for mask in range((1 << len(fs)) - 1):
                inside, outside = [], []
                for bit, pair in enumerate(fs):
                    (inside if mask >> bit & 1 else outside).append(pair)
                v = prod(z for p, z in inside)
                t = n // v
                fv = value(inside, sign)
                assert f == fv * value(outside, sign)
                ell = sum(p == z for p, z in outside)
                modulus = fv * (1 << max(ell - 1, 0))
                assert (a * v * t + c) % modulus == 0
                assert c % gcd(a * v, modulus) == c % gcd(v, fv) == 0
                if b * fv == a * v:
                    equal[sign] += 1
                    if len(outside) == 1 and outside[0][0] == t:
                        assert c == sign * a * v
                    else:
                        assert c * c >= n
                else:
                    # Clear denominators in the two bounds for the ratio.
                    p = min(q for q, z in outside)
                    delta = abs(b * fv - a * v)
                    assert delta >= 1
                    assert delta * n * p <= (
                        abs(c) * v * p + b * max(f * v, fv * n) * len(outside)
                    )
                count[sign] += 1
    print(f"Integer range 2 through {stop}")
    for sign, name in [(1, "sigma"), (-1, "phi")]:
        print(f"{name} proper unitary divisors {count[sign]}, equalities {equal[sign]}")


def synthetic(r, rng, perturbed):
    """Build a long string of near-ties backwards from a small free prefix."""
    h = 4
    x = [2**j for j in range(2, 21)]
    total = h + sum(x)
    a = total // 2
    for i in reversed(range(1, r + 1)):
        shift = rng.randrange(1, 9) if perturbed else 0
        gap = (1 if i == 1 else 8 if i == 2 else rng.randrange(1, 17))
        t = 2 * a - shift
        u = t + gap if perturbed else t
        if not perturbed:
            extras = []
        elif i == 1:
            # The initial two targets have to be exactly equal.
            extras = [total - 2 * a - (u - t)]
        else:
            left = 3 * total // 2 - rng.randrange(1, 1024)
            extras = [left, 3 * total - left]
        x.extend([t, u] + extras)
        a = total + t - a
        total += t + u + sum(extras)
    assert 2 * a == total
    assert x == sorted(x)
    return h, x


def split(r, h, x):
    """Recover the triples and all interval restrictions independently."""
    T = 8
    sums = list(accumulate(x, initial=h))
    assert all(x[j] <= sums[j] for j in range(len(x)))
    m = len(x)
    M = sums[m] // 2
    colors = [set(), set()]
    rows = []
    for i in range(r):
        active = i % 2
        a, b = [M - sum(x[j] for j in colors[z]) for z in [active, 1 - active]]
        assert a + b == sums[m] and b >= a - 9 * T
        j = next(j for j in range(m) if sums[j + 1] > a)
        assert j + 1 < m
        t, u = x[j], x[j + 1]
        d = a - sums[j]
        assert 2 * d > t - 8 * T and 2 * (t - d) > u - 8 * T
        assert abs(2 * d - t) < 8 * T and 0 <= u - t < 16 * T
        colors[active].add(j)
        colors[1 - active].update(range(j + 1, m))
        rows.append((j, j + 1, list(range(j + 2, m))))
        m = j
    blue = colors[1]
    y = M - sum(x[j] for j in blue)
    for j in reversed(range(m)):
        if x[j] <= y:
            blue.add(j)
            y -= x[j]
    assert abs(h + sum(x[j] for j in blue) - M) <= T

    # Rows indexed 2,6,... in the paper are indexed 1,5,... here.
    chosen = range(1, r - 1, 4)
    deleted = {rows[i - 1][1] for i in chosen}
    assert deleted <= blue and len(deleted) == len(chosen)
    surviving = sorted(blue - deleted)
    worst = 0
    for i in chosen:
        first = rows[i - 1][1]
        a = rows[i][0]
        _, b, block = rows[i + 1]
        assert a in surviving and b in surviving
        if block:
            start = surviving.index(block[0])
            assert surviving[start:start + len(block)] == block
        residual = x[first] - 2*x[a] - 3*x[b] - 2*sum(x[j] for j in block)
        assert abs(residual) <= 48 * T
        worst = max(worst, abs(residual))
    return len(chosen), worst


def check_models():
    rng = Random(470)
    results = []
    for r in [3, 4, 7, 8, 12, 24, 40, 81, 160]:
        for trial in range(51):
            results.append(split(r, *synthetic(r, rng, trial > 0)))
    print(f"Integer log models {len(results)}, longest run 160 steps")
    print(f"Disjoint relations checked {sum(n for n, _ in results)}")
    print(f"Maximum absolute residual {max(d for _, d in results)}, limit {48*8}")


if __name__ == "__main__":
    arithmetic(10_000)
    check_models()
