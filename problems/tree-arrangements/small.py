"""Exact finite MaxLA checks on free trees. Uses only the standard library."""
from itertools import permutations
from math import factorial


def codes(ngh):
    """Rooted types, encoded as nested sorted tuples of child types."""
    def visit(v, parent):
        return tuple(sorted(visit(w, v) for w in ngh[v] if w != parent))
    return {visit(root, -1) for root in range(len(ngh))}


def trees(limit):
    # Every tree of order n>1 arises by reattaching a leaf to a smaller tree.
    # Isomorphism is equivalent to equality of the least rooted code.
    current = {(): ((),)}
    for n in range(1, limit + 1):
        yield n, list(current.values())
        if n == limit:
            break
        nxt = {}
        for tree in current.values():
            for i in range(n):
                t = list(tree)
                t[i] += (n,)
                t.append((i,))
                nxt.setdefault(min(codes(t)), tuple(t))
        current = nxt


def direct(edges, colour):
    """Search all permutations, both unrestricted and in two colour blocks."""
    best = bip = 0
    first = [v for v, s in enumerate(colour) if s > 0]
    for pos in permutations(range(len(colour))):
        value = sum(abs(pos[u] - pos[v]) for u, v in edges)
        best = max(best, value)
        if value > bip:
            lo, hi = min(pos[v] for v in first), max(pos[v] for v in first)
            if hi < len(first) or lo >= len(pos) - len(first):
                bip = value
    return best, bip


def score(signed):
    # Sorting maximizes the linear objective for this edge orientation.
    return sum(k * s for k, s in enumerate(sorted(signed)))


def check_tree(tree, brute):
    n = len(tree)
    deg = list(map(len, tree))
    edges = [(u, v) for v in range(n) for u in tree[v] if u < v]
    colour = [1] * n
    for u, v in edges:  # Each new vertex was added as a leaf to an earlier one.
        colour[v] = -colour[u]
    assert all(colour[u] != colour[v] for u, v in edges)
    levels = range(1, max(deg) + 1)
    N = [sum(d >= k for d in deg) for k in levels]
    imbalance = [sum(c for c, d in zip(colour, deg) if d >= k) for k in levels]
    S = sum(x*x for x in imbalance)
    L = deg.count(1)
    assert sum(imbalance) == 0 and S % 2 == 0
    signed = [c*d for c, d in zip(colour, deg)]
    bip = score(signed)
    ceiling4 = sum(t * (2*n-t) for t in N)
    assert 4 * bip == ceiling4 - S
    best, mixed = bip, -1
    # Consecutive binary reflected Gray words change just one edge.
    for i in range(1, 1 << len(edges)):
        bit = i & -i
        u, v = edges[bit.bit_length() - 1]
        change = -2 if (i ^ (i >> 1)) & bit else 2
        signed[u] += change * colour[u]
        signed[v] += change * colour[v]
        value = score(signed)
        best = max(best, value)
        if i ^ (i >> 1) == (1 << len(edges)) - 1:
            assert value == bip and all(abs(x) == d for x, d in zip(signed, deg))
        else:
            mixed = max(mixed, value)
    if n >= 3:
        assert 4 * mixed <= ceiling4 - (2*L + 2)
    if S <= 2*L:
        assert mixed < bip
    if S <= 2*L + 4:
        assert best == bip
    if brute:
        assert direct(edges, colour) == (best, bip)
    return S, L, best, bip, mixed


def run_maxla_checks(limit=12, brute_to=8):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tree_count = orientations = arrangements = 0
    first_gap = None
    print("n rooted free bip-opt S<=2L S<=2L+4 mixed-ties")
    for n, group in trees(limit):
        rooted = bip_count = strong = weak = tied = 0
        for t in group:
            rooted += len(codes(t))
            S, L, best, bip, mixed = check_tree(t, n <= brute_to)
            bip_count += best == bip
            strong += S <= 2*L
            weak += S <= 2*L + 4
            tied += mixed == bip
            if best > bip and (first_gap is None or S - 2*L < first_gap[0]):
                first_gap = (S-2*L, n, S, L, best, bip,
                             [(i, j) for i in range(n) for j in t[i] if i < j])
        tree_count += len(group)
        orientations += len(group) << (n-1)
        if n <= brute_to:
            arrangements += len(group) * factorial(n)
        print(n, rooted, len(group), bip_count, strong, weak, tied)
    print("Trees, orientations, arrangements =", tree_count, orientations, arrangements)
    print("Smallest S-2L on failure (gap, n, S, L, optimum, bipartite, edges) =", first_gap)


if __name__ == "__main__":
    run_maxla_checks()
