"""Finite checks for the two cores, their splice and the selector clauses.

Each formula is a list of triples of signed, one-based variable indices.
All graph and transversal computations use the Python standard library.
"""
from functools import cache
from itertools import combinations, product


def transversal(requirements):
    """Minimum number of choices meeting every requirement, via exact recursion."""
    rows = sorted(requirements, key=len)
    masks = {}
    for i, row in enumerate(rows):
        for choice in row:
            masks[choice] = masks.get(choice, 0) | (1 << i)
    cover = [{masks[c] for c in row} for row in rows]

    @cache
    def visit(todo):
        if not todo:
            return 0
        i = (todo & -todo).bit_length() - 1
        return 1 + min(visit(todo & ~hit) for hit in cover[i])

    return visit((1 << len(rows)) - 1)


def perfect(adj, white, removed):
    mates = {}

    def augment(w, seen):
        for b in adj[w]:
            if b not in removed and b not in seen:
                seen.add(b)
                if b not in mates or augment(mates[b], seen):
                    mates[b] = w
                    return True
        return False

    return (all(augment(w, set()) for w in white if w not in removed)
            and 2 * len(mates) == len(adj) - len(removed))


def conformal(adj, white, Z):
    """Enumerate simple cycles outside Z. Test complements in the FULL graph."""
    assert perfect(adj, white, set())
    free = [row.copy() for row in adj]
    for a, b in Z:
        free[a].remove(b)
        free[b].remove(a)

    def search():
        v = path[-1]
        for w in free[v]:
            if w == start and len(path) >= 4 and path[1] < v:
                if perfect(adj, white, used):
                    edges = [tuple(sorted(e)) for e in zip(path, path[1:] + [start])]
                    assert len(edges) % 2 == 0
                    yield set(edges[::2]), set(edges[1::2])
            elif w > start and w not in used:
                path.append(w)
                used.add(w)
                yield from search()
                used.remove(w)
                path.pop()

    # The least vertex and the orientation convention give each cycle once.
    for start in range(len(adj)):
        path, used = [start], {start}
        yield from search()


def build(n, p, clauses, second, *, raw=False):
    adj, white, Z, D, v_cycles, choices = [], set(), set(), set(), [], []
    a, b = {}, {}
    r = len(clauses) + int(second)

    def vertex(w):
        i = len(adj)
        adj.append(set())
        if w:
            white.add(i)
        return i

    def edge(x, y):
        assert (x in white) != (y in white) and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)
        return tuple(sorted((x, y)))

    u = [vertex(True) for _ in range(n)]
    for i in range(n):
        v, g, z = vertex(True), vertex(True), vertex(False)
        edge(v, z)
        edge(z, u[(i + 1) % n])
        if i < p and not second:
            Z.add(edge(g, z))
        pair, ends = [], []
        for s in (0, 1):
            b[i, s, 0] = vertex(False)
            first = edge(u[i], b[i, s, 0])
            guard = edge(g, b[i, s, 0])
            if s == 0:
                Z.add(guard)
                if i == 0:
                    gate = guard
            for j in range(1, r + 1):
                a[i, s, j], b[i, s, j] = vertex(True), vertex(False)
                step = edge(b[i, s, j-1], a[i, s, j])
                if not second and i < p and j == 1:
                    D.update((first, step))
                d = edge(a[i, s, j], b[i, s, j])
            ends.append(edge(b[i, s, r], v))
            pair.append(d if second else first)
        if i < p:
            choices.append(pair)
            if second:
                D.update(ends)
                for s in (0, 1):
                    f = edge(a[i, s, r], b[i, 1-s, r])
                    D.add(f)
                    v_cycles.append(set(ends) | {pair[s], f})

    for j, clause in enumerate(clauses, 1):
        cw, cb = vertex(True), vertex(False)
        assert len(clause) == len({abs(t) for t in clause}) == 3
        for lit in clause:
            i, s = abs(lit) - 1, int(lit < 0)
            Z.add(edge(cw, b[i, s, j]))
            Z.add(edge(a[i, s, j], cb))
    assert len(Z) == n + 6 * len(clauses) + (0 if second else p)
    assert len(D) == 4 * p and Z.isdisjoint(D)
    assert max(map(len, adj)) == 3
    if raw:
        return adj, white, Z, D, choices, gate
    return list(conformal(adj, white, Z)), D, v_cycles, choices


def signed_requirements(frames, D):
    return [{(e, '+') for e in f} | {(e, '-') for e in opposite}
            for a, b in frames for f, opposite in ((a, b), (b, a))
            if f.isdisjoint(D)]


def run_core_checks():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    triples = list(product((1, -1), (2, -2), (3, -3)))
    # Every nonempty subset of the eight distinct normalized clauses.
    tests = [c for k in range(1, 9) for c in combinations(triples, k)]
    count = promised = local = witnesses = cycles = 0
    for clauses, p in product(tests, (1, 2, 3)):
        sat = [v for v in product((0, 1), repeat=3)
               if all(any(v[abs(t)-1] == (t > 0) for t in c) for c in clauses)]
        extensions = {v[:p] for v in sat}
        delta = int(len(extensions) == 2**p)
        count += delta
        promise = all({v[i] for v in sat} == {0, 1} for i in range(3))
        promised += promise
        for second in (False, True):
            frames, D, v_cycles, choices = build(3, p, clauses, second)
            cycles += len(frames)
            full = [a | b for a, b in frames]
            global_cost = transversal(full)
            if second:
                req = signed_requirements(frames, D)
                assert transversal(req) == p + delta, (p, clauses)
                if promise:
                    assert len(v_cycles) == 2*p and all(c in full for c in v_cycles)
                    local += len(v_cycles)
                    assert global_cost == 2*p + 1, (p, clauses, global_cost)
            else:
                assert global_cost == p + delta, (p, clauses)
                assert not signed_requirements(frames, D)
                req = [{(e, '+') for e in row} for row in full]
            # Does the proposed p-edge choice leave an uncovered requirement?
            for alpha in product((0, 1), repeat=p):
                selected = {(pair[1-x], '+') for pair, x in zip(choices, alpha)}
                assert any(selected.isdisjoint(row) for row in req) == (alpha in extensions)
                witnesses += 1
    total = len(tests) * 3
    assert total == 765
    print(f"Core formula/split tests = {total} (delta 0/1 = {total-count}/{count})")
    print(f"Z-avoiding conformal cycles across both cores = {cycles}")
    print(f"Prescribed assignment witnesses checked = {witnesses}")
    print(f"Cases satisfying the promise = {promised}, local v-cycles checked = {local}")


def splice(A, B):
    """Replace each chosen guard by a 3-edge path. Link opposite interiors."""
    adj, white, Z, D, ends = [], set(), set(), set(), []
    for rows, W, z, d, _, (u, v) in (A, B):
        k = len(adj)
        adj.extend([{k+y for y in row} for row in rows])
        white.update(k+x for x in W)
        Z.update((k+x, k+y) for x, y in z)
        D.update((k+x, k+y) for x, y in d)
        u, v = k+u, k+v
        assert u in white and v not in white
        Z.remove((u, v))
        adj[u].remove(v)
        adj[v].remove(u)
        ends.append((u, v))

    def marked(u, v):
        assert (u in white) != (v in white) and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
        Z.add(tuple(sorted((u, v))))

    k = len(adj)
    adj.extend([set() for _ in range(4)])
    for i, (u, v) in enumerate(ends):
        x, y = k + 2*i, k + 2*i + 1
        white.add(y)
        marked(u, x)
        marked(x, y)
        marked(y, v)
    marked(k, k+3)
    marked(k+1, k+2)
    assert len(Z) == len(A[2]) + len(B[2]) + 6 and Z.isdisjoint(D)
    return adj, white, Z, D


def check_structure(adj, white):
    # Test connectedness after each single-vertex deletion.
    n = len(adj)
    assert n >= 3 and max(map(len, adj)) == 3
    for gone in range(n):
        start = (gone + 1) % n
        seen, queue = {start}, [start]
        for x in queue:
            for y in adj[x] - seen - {gone}:
                seen.add(y)
                queue.append(y)
        assert len(seen) == n - 1
    # An edge extends to a perfect matching iff deleting both ends leaves one.
    for x, row in enumerate(adj):
        for y in row:
            assert x in adj[y] and (x in white) != (y in white)
            if x < y:
                assert perfect(adj, white, {x, y}), (x, y)


def splice_inputs():
    for p, q in product((1, 3), repeat=2):
        yield (3, p, [(1, 2, 3)], int(p == 1)), (3, q, [(1, 2, 3)], int(q == 1))
    # Keep n,p,m fixed. At X=(0,0) the first pair forces opposite values
    # of variable 3, while the second pair always permits variable 3 = 1.
    examples = [[(1, 2, 3), (1, 2, -3)], [(1, 2, 3), (-1, 2, 3)]]
    for a, b in product((0, 1), repeat=2):
        yield (3, 2, examples[a], a), (3, 2, examples[b], b)


def run_splice_checks():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    # Quantify s,t separately for each fixed tuple of five outside truth values.
    satisfying = []
    for a, b, u, v, w in product((0, 1), repeat=5):
        ok = False
        for s, t in product((0, 1), repeat=2):
            if (a or u or s) and (not s or v or t) and (not t or w or b):
                satisfying.append((a, b, u, v, w, s, t))
                ok = True
        assert ok == bool(a or b or u or v or w)
    assert all(set(col) == {0, 1} for col in zip(*satisfying))
    # These same choices work in every clause simultaneously, even with
    # shared old variables. With both flags set we can prescribe either bit.
    for u, v, w in product((0, 1), repeat=3):
        for a, b, bit in ((0, 1, 1), (1, 0, 0), (1, 1, 0), (1, 1, 1)):
            assert (a, b, u, v, w, bit, bit) in satisfying
    print("Selector truth table = 128 rows, 32 projections, both values per variable")

    cases, checked = [], 0
    fixed = []
    for (na, p, ca, da), (nb, q, cb, db) in splice_inputs():
        for n, k, clauses, delta in [(na, p, ca, da), (nb, q, cb, db)]:
            sat = [v for v in product((0, 1), repeat=n)
                   if all(any(v[abs(t)-1] == (t > 0) for t in c) for c in clauses)]
            assert all({v[i] for v in sat} == {0, 1} for i in range(n))
            assert int(len({v[:k] for v in sat}) == 2**k) == delta
        A = build(na, p, ca, False, raw=True)
        B = build(nb, q, cb, True, raw=True)
        adj, white, Z, D = splice(A, B)
        check_structure(adj, white)
        checked += sum(map(len, adj)) // 2
        frames = list(conformal(adj, white, Z))
        full = {frozenset(a | b) for a, b in frames}
        # Compare the actual cycles, in addition to their optimum costs.
        expected, g, c = set(), 0, 0
        for k, core in ((0, A), (len(A[0]), B)):
            ff = list(conformal(*core[:3]))
            g += transversal([a | b for a, b in ff])
            c += transversal(signed_requirements(ff, core[3]))
            expected.update(frozenset((k+x, k+y) for x, y in a | b) for a, b in ff)
        assert full == expected and len(full) == len(frames)
        assert transversal(full) == g == p + da + 2*q + 1
        assert transversal(signed_requirements(frames, D)) == c == q + db
        cases.append((da, db, g, c))
        if p == q == 2:
            assert len(Z) == 38 and len(D) == 16
            fixed.append((3*len(Z) + len(D) + g, 5*len(Z) + 2*len(D) + c))
    assert fixed == list(product((137, 138), (224, 225)))
    print(f"Splices (delta A, delta B, global, signed) = {cases}")
    print(f"Predictions by Lemma 1 for the fixed-size family = {fixed}")
    print(f"2-connected splices = {len(cases)}, edge extension checks = {checked}")


if __name__ == "__main__":
    run_core_checks()
    run_splice_checks()
