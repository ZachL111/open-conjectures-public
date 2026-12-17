"""Companion verifier for general singleton values, with parent threshold three. Python >= 3.10.
No linear feasibility solver or list of submodular functions is needed.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement as multisets, product
from math import factorial, prod


def screen(h, p, inv, beta):
    # exp(7/10) > 2 by the first four terms. One trial may be deleted.
    return beta - 1 >= F(7, 10) * (inv.bit_length() + h + p - 1)


def charge(h, p, r, probs, inv):
    # Upper bound on the expected missed pairs divided by the probability
    # of the unsigned greedy vector. probs has one entry per error subset.
    assert len(probs) == 2**p
    assert all(0 < a < 1 for a in probs)
    base = prod(1-a for a in probs)**(2**r)
    return inv * base * (2**(h+p-1) + sum(a/(1-a) for a in probs))


def survivors(d, h, p, counts):
    r = d-h-p
    if h+p < 2 or d < 2*h+1 or r < 2 or (p and d < 2*h+3):
        return
    inv = factorial(d)//(factorial(h)*factorial(r))
    if screen(h, p, inv, F(3, 2)**p * F(4, 3)**r):
        return
    for x in multisets(range(2, h+p+1), p):
        if any(v > h+i+1 for i, v in enumerate(x)):
            continue
        beta_p = prod(2-F(1, v) for v in x)
        if screen(h, p, inv, beta_p * F(4, 3)**r):
            continue
        for y in multisets(range(3, h+p+2), r):
            if p and (sum(v-2 for v in y) < 2*p or x[-1] >= y[-2]):
                continue
            cost = min(inv, prod(x+y))
            z = prod(1-F(1, v) for v in y)
            if screen(h, p, cost, beta_p*z*2**r):
                continue
            counts[0] += 1
            qs = [z]
            for v in x:
                qs += [a*(1-F(1, v)) for a in qs]
            if charge(h, p, r, qs, cost) >= 1:
                yield x, y


@cache
def bipartite(h, sizes, success):
    # Each dependent is above a subset of the h minimal elements.
    # success=False means all its predecessors must precede it.
    # success=True means at least one must do so.
    if not sizes:
        return F(1)
    assert 1 <= sizes[0] <= sizes[-1] <= h
    classes = tuple(sorted(Counter(sizes).items()))

    @cache
    def row(chosen):
        remaining = []
        for (k, m), b in zip(classes, chosen):
            remaining.extend([k]*(m-b))
            if not success and k > 1:
                remaining.extend([k-1]*b)
        return bipartite(h-1, tuple(sorted(remaining)), success)

    @cache
    def minimize(rows_left, sums):
        if not rows_left:
            assert not any(sums)
            return F(0)
        ranges = [range(max(0, s-(rows_left-1)*m), min(m, s)+1)
                  for s, (_, m) in zip(sums, classes)]
        return min(row(b) + minimize(rows_left-1, tuple(s-u for s, u in zip(sums, b)))
                   for b in product(*ranges))

    return minimize(h, tuple(k*m for k, m in classes))/(h+len(sizes))


def specifications(h, p, y):
    # All remaining partial coordinates have one predecessor each.
    # Relabel roots so those parents occur in order of first appearance.
    assert p in (1, 2)
    for parents in ([(0,)] if p == 1 else [(0, 0), (0, 1)]):
        assert max(parents) < h
        partial = tuple(1 << a for a in parents)

        @cache
        def choices(size):
            return [sum(1 << i for i in subset)
                    for subset in combinations(range(h+p), size-1)
                    if all(h+j not in subset or a in subset
                           for j, a in enumerate(parents))]

        def extend(zero):
            i = len(zero)
            if i == len(y):
                pred = (0,)*h + partial + zero
                for v in range(h+p):
                    need = 3 if v in parents else 2
                    if sum((m >> v) & 1 for m in pred) < need:
                        return
                yield pred
                return
            for mask in choices(y[i]):
                if i and y[i-1] == y[i] and mask < zero[-1]:
                    continue
                yield from extend(zero + (mask,))
        yield from extend(())


def exact_charge(h, p, r, pred):
    n = h+p+r

    @cache
    def extensions(rem):
        if not rem:
            return 1
        return sum(extensions(rem ^ (1 << i)) for i in range(n)
                   if rem & (1 << i) and not (rem & pred[i]))

    @cache
    def success(rem, bad):
        if not bad:
            return F(1)
        # First coordinate must be good. Remove it and all bad
        # coordinates for which it already satisfies the test.
        total = F(0)
        for i in range(h+p):
            if rem & (1 << i) and not (bad & (1 << i)):
                done = sum(1 << j for j in range(n)
                           if bad & (1 << j) and pred[j] & (1 << i))
                total += success(rem ^ (1 << i) ^ done, bad ^ done)
        return total/rem.bit_count()

    full = 2**n-1
    z = (2**r-1) << (h+p)
    qs = [success(full, z | (b << h)) for b in range(2**p)]
    return charge(h, p, r, qs, F(factorial(n), extensions(full)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    assert sum(F(7, 10)**i/factorial(i) for i in range(4)) > 2
    print(" d   product tests   bipartite   partial   orders    max refined charge (upper ppm)")
    for d in range(3, 32):
        counts = [0]
        nb = np = cases = 0
        worst = F(0)
        for h in range(1, (d-1)//2 + 1):
            for p in range(d-h):
                r = d-h-p
                for x, y in survivors(d, h, p, counts):
                    if not p:
                        nb += 1
                        t = tuple(v-1 for v in y)
                        q = bipartite(h, t, True)
                        mass = bipartite(h, t, False)
                        cost = charge(h, p, r, [q], 1/mass)
                        assert cost < 1, (d, h, x, y, float(cost))
                        worst = max(worst, cost)
                    else:
                        np += 1
                        assert x == (2,)*p
                        for pred in specifications(h, p, y):
                            cases += 1
                            cost = exact_charge(h, p, r, pred)
                            assert cost < 1, (d, h, x, y, pred, float(cost))
                            worst = max(worst, cost)
        ppm = -((-10**6*worst.numerator)//worst.denominator)
        print(f"{d:2} {counts[0]:15} {nb:11} {np:9} {cases:8} {ppm:18}", flush=True)
    for d in (32, 33):
        assert F(4, 3)**(d//2+1)-1 > F(7, 10)*(factorial(d).bit_length()+d)
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
