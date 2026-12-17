"""Finite checks for Multisets and components in graph reconstruction."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial, prod


def bounds():
    for a in range(3, 17):
        assert factorial(a-1)**(a*(a-1)+2) > (2*factorial(a))**((a-1)*(a-2))
    print("All 14 factorial comparisons passed (3 through 16).")
    for a in range(8, 17):
        assert factorial(a-1)**2 > (2*a)**(a-2)
    for a, expected in [(5, 288), (6, 2880), (7, 17280)]:
        dp = [1]
        for i in range(1, comb(a, 2)+1):
            dp.append(min(factorial(k)*dp[i-comb(k, 2)]
                          for k in range(2, a) if comb(k, 2) <= i))
        assert dp[-1] == expected > 2*factorial(a)
    print("Boundary comparisons passed for a=5..16.")
    # Dynamic programming over sums of triangular numbers, minimizing
    # products of factorials. Independently check the extremal argument.
    maximum = 64
    n = comb(maximum, 2)+3
    best = [1]
    for i in range(1, n+1):
        best.append(min(factorial(k)*best[i-comb(k, 2)]
                        for k in range(2, maximum+2) if comb(k, 2) <= i))
    for a in range(2, maximum+1):
        t = comb(a, 2)+1
        assert best[t] == 2*factorial(a) < best[t+1]
    print("Exact minimum products at the threshold and one above for a=2..64 passed.")


def lowering(F):
    for j in range(1, max(max(w) for w in F)+1):
        output = Counter()
        for w, coeff in F.items():
            for i, x in enumerate(w):
                if x == j:
                    output[w[:i]+(j-1,)+w[i+1:]] += coeff
        assert not any(output.values())


def extremals():
    for a in range(2, 8):
        F = {}
        for p in permutations(range(a)):
            parity = sum(x > y for i, x in enumerate(p) for y in p[i+1:]) % 2
            for b in (0, 1):
                F[p+(b, 1-b)] = (-1)**(parity+b)
        assert len(F) == factorial(a)*2
        lowering(F)
    print("Equality constructions and signed lowering equations passed for a=2..7.")


def subgroups(n):
    ident = tuple(range(n))
    elements = tuple(permutations(ident))

    def close(H, p):
        generators = H | {p}
        queue = [ident]
        group = {ident}
        while queue:
            current = queue.pop()
            for q in generators:
                r = tuple(current[i] for i in q)
                if r not in group:
                    group.add(r)
                    queue.append(r)
        return frozenset(group)
    triv = frozenset([ident])
    queue = [triv]
    seen = set(queue)
    while queue:
        H = queue.pop()
        yield H
        for p in elements:
            if p not in H:
                K = close(H, p)
                if K not in seen:
                    queue.append(K)
                    seen.add(K)


def words(t, n):
    if n == 1:
        yield (t,)
    else:
        for k in range(t+1):
            for w in words(t-k, n-1):
                yield (k,)+w


def group_checks():
    num = orbits = collisions = 0
    for n in range(1, 5):
        for H in subgroups(n):
            num += 1
            def orbit(w):
                return {tuple(w[i] for i in p) for p in H}

            @lru_cache(None)
            def canon(w):
                return min(orbit(w))

            a = next(k for k in range(2, n+2) if factorial(k) >= len(H))
            for t in range(3, 11):
                by_deck = defaultdict(list)
                for w in words(t, n):
                    if w != canon(w):
                        continue
                    orbits += 1
                    deck = tuple(sorted(canon(w[:i]+(x-1,)+w[i+1:])
                                        for i, x in enumerate(w) for _ in range(x)))
                    for u in by_deck[deck]:
                        collisions += 1
                        assert sorted(w) == sorted(u)
                        assert all(w.count(j) >= w.count(j+1) for j in range(max(w)))
                        assert prod(x+1 for x in w) <= len(orbit(w))+len(orbit(u))
                        assert t <= comb(a, 2)+1
                        if t == comb(a, 2)+1:
                            assert any(len({p[i] for p in H}) == 2 for i in range(n))
                    by_deck[deck].append(w)
    assert num == 1+2+6+30 and collisions
    print(f"Checked {num} subgroups on up to four points, {orbits} multiset orbits"
          f" of sizes 3..10 and {collisions} colliding pairs.")


def bipartite_checks():
    # Enumerate all neighbourhood multisets on a labelled side, then quotient
    # by all permutations of that side. The test uses only larger-side cards.
    # No connectivity or minimum-degree filter is applied.
    for a, b in [(3, 4), (3, 5), (4, 6), (4, 7)]:
        q = 1 << a
        maps = [tuple(sum(1 << p[i] for i in range(a) if x >> i & 1)
                      for x in range(q)) for p in permutations(range(a))]
        @lru_cache(None)
        def canon(word):
            return min(tuple(word[i] for i in p) for p in maps)
        seen = set()
        for word in words(b, q):
            if word != canon(word):
                continue
            deck = tuple(sorted(canon(word[:i]+(x-1,)+word[i+1:])
                                for i, x in enumerate(word) for _ in range(x)))
            assert deck not in seen
            seen.add(deck)
        print(f"Separate-side decks for a={a}, b={b}: {len(seen)} types, no collisions.")
        canon.cache_clear()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    bounds()
    extremals()
    group_checks()
    bipartite_checks()
