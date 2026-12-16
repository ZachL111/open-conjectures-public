"""Exact finite checks for the two involutions and the two factor lifts.

Graphs supplied as (order, edge set) use labels 0,...,order-1.  The search
enumerates all feasible involutions on the markers, using path lengths and
multiplicities.  For each positive predicate it lifts one witness, constructs
both adjacency matrices, and checks their ordinary product entry by entry.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def examples():
    for n in range(1, 4):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            yield n, {e for j, e in enumerate(edges) if mask & (1 << j)}
    yield 4, set()
    yield 4, set(combinations(range(4), 2))
    yield 4, {(0, 1), (1, 2), (2, 3)}
    yield 4, {(0, 1), (0, 2), (0, 3)}


def has_free_involution(graph):
    n, edges = graph
    for p in permutations(range(n)):
        if all(p[i] != i and p[p[i]] == i for i in range(n)):
            if all(tuple(sorted((p[u], p[v]))) in edges for u, v in edges):
                return True
    return False


def build(X, Y):
    n, ex = X
    m, ey = Y
    side, B, paths = [], [], defaultdict(list)

    def vertex(s):
        side.append(s)
        B.append(set())
        return len(B) - 1

    x = [[vertex(s) for _ in range(n)] for s in (0, 1)]
    y = [[[vertex(s), vertex(s)] for _ in range(m)] for s in (0, 1)]
    marks = len(B)

    def join(a, b, length, copies):
        for _ in range(copies):
            inside = [vertex(side[a] ^ (i % 2)) for i in range(1, length)]
            paths[a, b].append(inside)
            paths[b, a].append(inside[::-1])
            for u, v in zip([a] + inside, inside + [b]):
                assert v not in B[u] and side[u] != side[v]
                B[u].add(v)
                B[v].add(u)

    for s in (0, 1):
        for a, pair in product(x[s], y[1 - s]):
            for b in pair:
                join(a, b, 3, 2)
        for i, j in ex:
            join(x[s][i], x[s][j], 4, 2)
        for i, j in ey:
            for a, b in product(y[s][i], y[s][j]):
                join(a, b, 4, 2)
    for i in range(m):
        for a, b in product(y[0][i], y[1][i]):
            join(a, b, 5, 1)

    for s in range(2):
        for i, a in enumerate(x[s]):
            assert len(B[a]) == 4*m + 2*sum(i in e for e in ex)
        for j, pair in enumerate(y[s]):
            for a in pair:
                assert len(B[a]) == 2*n + 4*sum(j in e for e in ey) + 2
    assert all(len(row) >= 4 for row in B[:marks])
    assert all(len(row) == 2 for row in B[marks:])
    seen = {0}
    queue = [0]
    for u in queue:
        for v in B[u] - seen:
            seen.add(v)
            queue.append(v)
    assert len(seen) == len(B)
    # A 4-cycle would give two distinct two-step walks to the same v != u.
    for u, row in enumerate(B):
        ends = [v for w in row for v in B[w] if v != u]
        assert len(set(ends)) == len(ends)
    return B, side, paths, marks


def actions(side, paths, marks, flip):
    # A label lists the lengths of all paths between two markers.
    labels = {e: tuple(sorted(len(c) + 1 for c in cc)) for e, cc in paths.items()}
    sig = [sorted(labels[u, v] for v in range(marks) if (u, v) in labels)
           for u in range(marks)]
    choices = []
    for u in range(marks):
        # A reversed single length-5 path would fix its middle edge.
        choices.append([v for v in range(marks) if v != u and
                        side[u] ^ side[v] == flip and sig[u] == sig[v] and
                        labels.get((u, v)) != (5,)])
    order = sorted(range(marks), key=lambda u: len(choices[u]))
    p = {}

    def visit():
        if len(p) == marks:
            yield [p[i] for i in range(marks)]
            return
        u = next(i for i in order if i not in p)
        for v in choices[u]:
            if v in p:
                continue
            # The reverse comparison follows by interchanging a and b.
            if all(labels.get((u, a)) == labels.get((v, b)) for a, b in p.items()):
                p[u], p[v] = v, u
                yield from visit()
                del p[u], p[v]

    yield from visit()


def verify_lift(B, side, paths, marker_map, flip):
    n = len(B)
    p = marker_map + [None] * (n - len(marker_map))
    for (u, v), chains in paths.items():
        if u < v:
            images = paths[p[u], p[v]]
            if p[u] == v:  # Interchange the two paths above a reversed pair.
                assert len(images) == 2
                images = images[::-1]
            for chain, image in zip(chains, images, strict=True):
                for a, b in zip(chain, image, strict=True):
                    p[a] = b
    for i in range(n):
        assert p[i] != i and p[p[i]] == i and p[i] not in B[i]
        assert side[i] ^ side[p[i]] == flip
        assert {p[j] for j in B[i]} == B[p[i]]

    # The leaf at i has index n+i. Each right vertex acquires one extra copy.
    Q = [row | {n + i} for i, row in enumerate(B)] + [{i} for i in range(n)]
    p += [n + j for j in p]
    extra = iter(range(2*n, 3*n))
    cells = [[i, next(extra)] if s else [i]
             for i, s in enumerate(side + [1 - t for t in side])]
    G, H, K = ([set() for _ in range(3*n)] for _ in range(3))
    for i, cell in enumerate(cells):
        for t, a in enumerate(cell):
            G[a] = {b for j in Q[i] for b in cells[j]}
            if flip:
                K[a] = set(cells[p[i]])
                H[a] = {cells[j][t] for j in Q[p[i]]}
            else:
                H[a] = {cells[p[i]][t]}
                K[a] = {b for j in Q[p[i]] for b in cells[j]}

    for A in (G, H, K):
        assert all(u not in row and all(u in A[v] for v in row)
                   for u, row in enumerate(A))
    assert all(len(row) == 1 for row in H) == (not flip)
    assert any(len(row) > 1 for row in K)
    for u, row in enumerate(G):
        assert Counter(v for w in H[u] for v in K[w]) == Counter(row)
    return len(G)


def run_graph_checks():
    cases = [(g, has_free_involution(g)) for g in examples()]
    counts, successes, largest = [0, 0], [0, 0], 0
    for (X, ok_x), (Y, ok_y) in product(cases, repeat=2):
        B, side, paths, marks = build(X, Y)
        for flip, expected in enumerate((ok_x, ok_y)):
            found = False
            for p in actions(side, paths, marks, flip):
                counts[flip] += 1
                if not found:
                    size = verify_lift(B, side, paths, p, flip)
                    largest = max(largest, size)
                    successes[flip] += 1
                    found = True
            assert found == expected, (X, Y, flip)
    table = Counter((x, y) for (_, x), (_, y) in product(cases, repeat=2))
    assert len(table) == 4
    print(f"Ordered graph pairs checked = {len(cases)**2}")
    print("Input truth cases (00, 01, 10, 11) =", tuple(table[k] for k in sorted(table)))
    print(f"Marker involutions (preserving, exchanging) = {tuple(counts)}")
    print(f"Verified products (matching, nonprime) = {tuple(successes)}")
    print(f"Largest product order = {largest}")


def symmetric_choices(options):
    """Choose one column support per vertex to make a simple graph."""
    chosen = []

    def visit(i):
        if i == len(options):
            yield tuple(chosen)
            return
        for col in options[i]:
            if i not in col and all((j in col) == (i in old)
                                    for j, old in enumerate(chosen)):
                chosen.append(col)
                yield from visit(i + 1)
                chosen.pop()

    yield from visit(0)


def subset_solutions(columns, target):
    """Enumerate all subsets of nonempty columns summing to a binary target."""
    if not target:
        yield frozenset()
        return
    a = min(target)
    for j, col in enumerate(columns):
        if a in col and col <= target:
            for rest in subset_solutions(columns, target - col):
                yield rest | {j}


def transpose(cols, rows):
    return [frozenset(j for j, col in enumerate(cols) if i in col)
            for i in range(rows)]


def raw_factors(B, side):
    """Use the bipartition of the factors proved in section 1.1.
    Do not identify copies when searching for their incident edges.
    """
    n = len(B)
    Q = [r | {i + n} for i, r in enumerate(B)] + [{i} for i in range(n)]
    s = side + [1-x for x in side]
    L = [i for i in range(2*n) if not s[i]]
    R = [i for i in range(2*n) if s[i]]
    A = [frozenset(i for i, u in enumerate(L) if u in Q[v]) for v in R+R]
    # H = diag(U,V), K has top right block W of shape n by 2n.
    # UW = A = WV. Each column of U occurs in a sum for some
    # column of A since W cannot have an empty row. Thus this is
    # a complete list of possible nonzero column supports.
    allowed = sorted({frozenset(J) for a in A for k in range(1, len(a)+1)
                      for J in combinations(a, k)}, key=sorted)
    results = Counter()
    for U in symmetric_choices([allowed]*n):
        opts = [list(subset_solutions(U, a)) for a in A]
        for W in product(*opts):
            WT = transpose(W, n)
            if not all(WT):
                continue
            for V in symmetric_choices([list(subset_solutions(W, a)) for a in A]):
                # Reconstruct and test the full matrices directly.
                def shift(S):
                    return {n+i for i in S}
                H = list(U) + [shift(r) for r in V]
                K = [shift(r) for r in WT] + list(W)
                G = [shift(r) for r in transpose(A, n)] + A
                for i, row in enumerate(G):
                    assert Counter(j for k in H[i] for j in K[k]) == Counter(row)
                is_pm = any(all(len(row) == 1 for row in M) for M in (H,K))
                results["matching" if is_pm else "nonprime"] += 1
                assert W[:n] == W[n:]
                for i in range(n):
                    assert Counter(j % n for j in V[i]) == Counter(j % n for j in V[n+i])
    return results


def check_small_bases():
    for name, n, chains in [
            ("C6", 6, [list(range(6))+[0]]),
            ("C8", 8, [list(range(8))+[0]]),
            ("theta(3,3,3)", 8, [[0,2,3,1],[0,4,5,1],[0,6,7,1]])]:
        B = [set() for _ in range(n)]
        side = [None]*n
        for chain in chains:
            for k, i in enumerate(chain):
                side[i] = k % 2
            for u, v in zip(chain, chain[1:]):
                B[u].add(v)
                B[v].add(u)
        assert all(len(B[u]) >= 2 and all(side[v]!=side[u] for v in B[u]) for u in range(n))
        assert all(len(B[u] & B[v]) <= 1 for u, v in combinations(range(n), 2))
        expected = set()
        for p in permutations(range(n)):
            if all(p[p[i]] == i and p[i] != i and p[i] not in B[i] and
                   {p[j] for j in B[i]} == B[p[i]] for i in range(n)):
                expected.add("nonprime" if side[p[0]] != side[0] else "matching")
        result = raw_factors(B, side)
        assert set(result) == expected
        print(f"{name}, order {3*n}: {result['matching']} matching, {result['nonprime']} nonprime")


def matrices(n, loops):
    cells = [(i,j) for i in range(n) for j in range(i if loops else i+1, n)]
    for mask in range(1 << len(cells)):
        rows = [0]*n
        for k,(i,j) in enumerate(cells):
            if mask >> k & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        yield tuple(rows)


def check_local_products():
    # Independent brute force. Rows are bit sets. Count diagonal ones once.
    for loops, limit in [(False, 5), (True, 4)]:
        tried = valid = 0
        for n in range(limit+1):
            mats = list(matrices(n, loops))
            support = [[i for i in range(n) if s >> i & 1] for s in range(1 << n)]
            tried += len(mats)**2
            for E in mats:
                if not all(E):
                    continue
                for F in mats:
                    if not all(F) or any(a & b for a,b in zip(E,F)):
                        continue  # isolated vertex or positive diagonal
                    A = []
                    for row in E:
                        union = 0
                        for j in support[row]:
                            if union & F[j]:  # some entry would exceed 1
                                break
                            union |= F[j]
                        else:
                            A.append(union)
                            continue
                        break
                    if len(A) != n or any(not (A[j] >> i & 1)
                                          for i in range(n) for j in support[A[i]]):
                        continue
                    valid += 1
                    for M,N in ((E,F),(F,E)):
                        for i in range(n):
                            assert A[i].bit_count() == M[i].bit_count()*N[i].bit_count()
                            assert all(N[j].bit_count() == N[i].bit_count()
                                       for j in support[M[i]])
                    if not n:
                        continue
                    color = {0:0}
                    queue, bipartite = [0], True
                    for i in queue:
                        for j in support[A[i]]:
                            if j not in color:
                                color[j] = 1-color[i]
                                queue.append(j)
                            elif color[i] == color[j]:
                                bipartite = False
                    if len(color) == n and bipartite:
                        signs = [{color[i]^color[j] for i in range(n) for j in support[M[i]]}
                                 for M in (E,F)]
                        assert {0} in signs and {1} in signs
                    if len(color) == n and all((a & b).bit_count() < 2
                                              for a,b in combinations(A, 2)):
                        assert any(all(r.bit_count()==1 for r in M) for M in (E,F))
        print(f"Diagonal allowed = {loops}, orders 0..{limit}, pairs = {tried}, "
              f"simple products without isolates = {valid}")


def check_boolean_encoding():
    # All local permutations compatible with swapping the distinguished pair.
    points = list(product((0,1), repeat=2))
    actions = []
    for image in permutations(points):
        p = dict(zip(points, image))
        if all(p[a,b][0] == 1-a and p[p[a,b]] == (a,b) for a,b in points):
            actions.append(p)
    assert len(actions) == 2
    counts = []
    for n in range(4):
        clauses = list(product((None, 0, 1), repeat=n))
        choices = list(product(actions, repeat=n))
        truth = list(product((0,1), repeat=n))
        movable, satisfied = {}, {}
        for C in clauses:
            J = [i for i in range(n) if C[i] is not None]
            neighborhoods = {frozenset((i,a,b) for i,s in zip(J,bits)
                                       for a,b in points if (b ^ (a*C[i])) == s)
                             for bits in product((0,1), repeat=len(J))}
            assert len(neighborhoods) == 2**len(J)
            movable[C] = set()
            for maps in choices:
                induced = {N:frozenset((i,*maps[i][a,b]) for i,a,b in N)
                           for N in neighborhoods}
                assert set(induced.values()) == neighborhoods
                assert all(induced[image] == orig for orig,image in induced.items())
                if all(orig != image for orig,image in induced.items()):
                    movable[C].add(tuple(p[0,0][1] for p in maps))
            satisfied[C] = {h for h in truth if any(h[i] != C[i] for i in J)}
            assert movable[C] == satisfied[C]
        total = 0
        for r in range(5):
            for formula in combinations(clauses, r):
                good = {h for h in truth if all(any(c is not None and h[i] != c
                         for i,c in enumerate(C)) for C in formula)}
                assert good == set(truth).intersection(*(movable[C] for C in formula))
                total += 1
        counts.append(total)
    print(f"Normalized formulas with 0..3 variables = {counts}, total = {sum(counts)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO")
    check_local_products()
    check_small_bases()
    run_graph_checks()
    check_boolean_encoding()
    print("All checks passed.")
