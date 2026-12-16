"""Exact tests for the spanning-tree Gibbs law and the Kruskal factorization.

Give each edge a distinct positive integer cost b and weight 2**(-b).
These are deterministic test environments. Dividing the costs by 1+max(b)
and taking beta=(1+max(b))*log(2) puts the labels strictly in (0,1).
No logarithms or floating point operations are used in this program.

For each environment enumerate ALL trees, compare their weight sum with
a Laplacian cofactor, check each conditional odds factor and test every
simultaneous choice of direct exchanges. The tests do not infer a limit
theorem from finitely many graphs.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import prod


@lru_cache(None)
def complete(n):
    return tuple(combinations(range(n), 2))


@lru_cache(None)
def trees(n):
    """Decode every Prüfer word to its sorted tuple of edge indices."""
    if n == 1:
        return ((),)
    index = {e: i for i, e in enumerate(complete(n))}
    out = []
    for word in product(range(n), repeat=n-2):
        d = [1] * n
        for x in word:
            d[x] += 1
        chosen = []
        for x in word:
            y = d.index(1)
            chosen.append(index[min(x, y), max(x, y)])
            d[y] = 0
            d[x] -= 1
        i, j = (k for k in range(n) if d[k] == 1)
        chosen.append(index[i, j])
        out.append(tuple(sorted(chosen)))
    assert len(set(out)) == len(out) == n ** (n-2)
    return tuple(out)


def det(a):
    """Integer determinant by fraction-free elimination."""
    a = [row[:] for row in a]
    sign = prev = 1
    for k in range(len(a)-1):
        if not a[k][k]:
            i = next((i for i in range(k+1, len(a)) if a[i][k]), None)
            if i is None:
                return 0
            a[k], a[i] = a[i], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                z = p*a[i][j] - a[i][k]*a[k][j]
                assert z % prev == 0
                a[i][j] = z // prev
        prev = p
    return sign*a[-1][-1] if a else 1


def laplacian(size, edges):
    a = [[0]*size for _ in range(size)]
    for i, j, weight in edges:
        a[i][i] += weight
        a[j][j] += weight
        a[i][j] -= weight
        a[j][i] -= weight
    return a


def minor(a, start):
    return det([row[start:] for row in a[start:]])


def half_rank(costs, shift):
    """Compare tie-block arithmetic with a direct scan through ranked trees."""
    hist = Counter(costs)
    total = sum(count << (shift-c) for c, count in hist.items())
    left, k = total, 0
    for c, count in sorted(hist.items()):
        unit = 2 << (shift-c)
        if count*unit >= left:
            k += (left+unit-1)//unit
            break
        left -= count*unit
        k += count
    partial = 0
    for i, c in enumerate(sorted(costs), 1):
        partial += 1 << (shift-c)
        if 2*partial >= total:
            assert i == k
            return k, total, len(hist) < len(costs)
    raise AssertionError("empty spectrum")


def check(n, b):
    edges = complete(n)
    assert len(set(b)) == len(b) == len(edges) and all(x > 0 for x in b)
    # Scale all edge weights to integers. Every tree has n-1 edges.
    top = max(b, default=0)
    w = [1 << (top-x) for x in b]
    shift = (n-1)*top
    costs = {t: sum(b[e] for e in t) for t in trees(n)}
    k, total, tied = half_rank(costs.values(), shift)
    full = laplacian(n, ((u, v, w[e]) for e, (u, v) in enumerate(edges)))
    assert minor(full, 1) == total

    # Compute the MST by Kruskal, retaining the current component partition.
    part = [{u} for u in range(n)]
    ancestors = set()
    mst, groups = [], []
    z, z0, independent = Q(1), Q(1), Q(1)
    indirect_bound, collision_bound = Q(0), Q(0)
    previous = total
    for f in sorted(range(len(edges)), key=b.__getitem__):
        u, v = edges[f]
        a = next(s for s in part if u in s)
        if v in a:
            continue
        c = next(s for s in part if v in s)
        other = [s for s in part if s != a and s != c]
        comp = {x: i for i, s in enumerate([a, c] + other) for x in s}
        parallel, remaining = [], []
        for e, (x, y) in enumerate(edges):
            i, j = comp[x], comp[y]
            if i == j or e == f:
                continue
            assert b[e] > b[f]
            if {i, j} == {0, 1}:
                parallel.append(e)
            else:
                remaining.append((i, j, w[e]))

        # The indirect network has all A-B edges deleted. Its conductance
        # equals the Schur complement at A after grounding B (or vice versa).
        L = laplacian(len(part), remaining)
        indirect = Q(minor(L, 1), minor(L, 2))
        via = sum(min(-L[0][i], L[i][i]+L[0][i]) for i in range(2, len(L)))
        assert 0 <= indirect <= min(L[0][0], L[1][1], via)
        ratios = [Q(w[e], w[f]) for e in parallel]
        direct = 1 + sum(ratios, Q(0))
        factor = direct + indirect/w[f]
        ancestors.add(f)
        retained = sum(1 << (shift-h) for t, h in costs.items()
                       if ancestors.issubset(t))
        assert factor == Q(previous, retained)
        previous = retained
        z *= factor
        z0 *= direct
        independent *= prod(1+r for r in ratios)
        indirect_bound += indirect/w[f]
        collision_bound += sum(x*y for x, y in combinations(ratios, 2))
        mst.append(f)
        groups.append([f] + parallel)
        part = [a | c] + other

    base = min(costs.values())
    assert len(part) == 1 and costs[tuple(sorted(mst))] == base
    assert previous == 1 << (shift-base)
    assert z == Q(total, previous)
    assert 0 <= 1-z0/z <= indirect_bound
    assert 0 <= 1-z0/independent <= collision_bound

    # Identify bottlenecks independently by traversing the final MST.
    adj = [[] for _ in range(n)]
    for f in mst:
        u, v = edges[f]
        adj[u].append((v, b[f]))
        adj[v].append((u, b[f]))
    assert sorted(e for row in groups for e in row) == list(range(len(edges)))
    for f, row in zip(mst, groups):
        for e in row:
            x, y = edges[e]
            stack = [(x, -1, 0)]
            while stack:
                i, parent, peak = stack.pop()
                if i == y:
                    assert peak == b[f]
                    break
                stack.extend((j, i, max(peak, value)) for j, value in adj[i]
                             if j != parent)
            else:
                raise AssertionError("missing path")

    # One choice per group, including keeping f, must always yield a tree.
    count = direct_mass = 0
    for choice in product(*groups):
        h = costs[tuple(sorted(choice))]
        assert h-base == sum(b[e]-b[f] for e, f in zip(choice, mst))
        direct_mass += 1 << (shift-h)
        count += 1
    assert z0 == Q(direct_mass, previous)
    return k, count, tied


def samples(n):
    if n <= 4:
        yield from permutations(range(1, len(complete(n))+1))
        return
    for seed in range(8):
        def key(i):
            return sha256(f"{n}/{seed}/{i}".encode("ascii")).digest()
        yield tuple(sorted(range(1, len(complete(n))+1), key=key))


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    print("n orders tests trees direct_choices tied_tests half_rank_range")
    for n in range(1, 8):
        ranks = []
        orders = direct = ties = 0
        for costs in samples(n):
            orders += 1
            last = len(trees(n))
            for power in (1, 2, 4):
                k, count, tied = check(n, tuple(power*x for x in costs))
                assert 1 <= k <= last
                ranks.append(k)
                last = k
                direct += count
                ties += int(tied)
        print(n, orders, len(ranks), len(trees(n))*len(ranks), direct, ties,
              f"{min(ranks)}..{max(ranks)}")
    # Superincreasing costs make the energies of all trees distinct.
    for n in range(2, 6):
        assert not check(n, tuple(1 << i for i in range(len(complete(n)))))[2]
    print("Distinct tree energies tested separately for n=2 through 5.")
    print("Kruskal and Gibbs checks passed.")


if __name__ == "__main__":
    main()
