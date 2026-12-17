"""Exact checks of the bounded-rival construction in Sections 2 and 3.

Python 3.9+, standard library only. No search bound is part of the proof.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from random import Random

# Bits at positions W+d indicate strict rivals at offset d. The equal
# prefix always exists and always has offset zero, so omit it.
START = (0, 0)


def window(M):
    return 3 * M * M + M


@lru_cache(maxsize=8192)
def advance(after, pairs, s, u, W):
    """after = new guessed height. None means signed bridge mode."""
    smaller, larger = pairs
    lo = hi = 0
    for v in s:
        shift = v - u
        if shift >= 0:
            lo |= smaller << shift
            hi |= larger << shift
        else:
            lo |= smaller >> -shift
            hi |= larger >> -shift
        # A first difference from the identical prefix.
        if v > u:
            hi |= 1 << (W + shift)
        if v < u:
            lo |= 1 << (W + shift)
    first = 0 if after is None else max(0, W - after)
    mask = (1 << (2 * W + 1)) - (1 << first)
    return lo & mask, hi & mask


def win(pairs, W, bridge=False):
    smaller, larger = pairs
    zero = 1 << W
    return not (larger & zero) and (bridge or not ((smaller | larger) & (zero - 1)))


def selected(word, path, W, bridge=False):
    h = 0
    pairs = START
    for s, u in zip(word, path):
        h += u
        if h < 0 and not bridge:
            return False
        pairs = advance(None if bridge else h, pairs, s, u, W)
    return (not bridge or h == 0) and win(pairs, W, bridge)


def brute(word):
    """No merging or pruning. Sort by final height and full tuple."""
    nonnegative, bridges = [], []
    for path in product(*word):
        h = low = 0
        for u in path:
            h += u
            low = min(low, h)
        if low == 0:
            nonnegative.append((-h, path))
        if h == 0:
            bridges.append(path)
    return max(nonnegative, default=None), max(bridges, default=None)


def exhaustive(alphabet, depth):
    M = max(1, max(s[-1] - s[0] for s in alphabet))
    W = window(M)
    totals = Counter()
    for n in range(depth + 1):
        for word in product(alphabet, repeat=n):
            expected, bridge = brute(word)
            kept, returned = [], []
            for path in product(*word):
                totals['choices'] += 1
                if selected(word, path, W):
                    kept.append((-sum(path), path))
                if selected(word, path, W, True):
                    returned.append(path)
            assert kept == ([] if expected is None else [expected]), word
            assert returned == ([] if bridge is None else [bridge]), word
            totals['words'] += 1
            totals['meanders'] += len(kept)
            totals['excursions'] += int(bool(kept) and kept[0][0] == 0)
            totals['bridges'] += len(returned)
    print(f'{len(alphabet)} letters, lengths 0..{depth}', dict(totals))


def lower_bound():
    # An improvement requires the full peak, by coprimality. Check both
    # sides of the exact boundary, including a deliberately too-small band.
    for M in range(2, 41):
        word = ((0, M),) * (M - 1) + ((1 - M, 0),) * M
        zero = (0,) * len(word)
        best = (M,) * (M - 1) + (1 - M,) * M
        peak = M * (M - 1)
        for bridge in (False, True):
            assert not selected(word, zero, window(M), bridge)
            assert not selected(word, zero, peak, bridge)
            assert selected(word, zero, peak - 1, bridge)
            assert selected(word, best, window(M), bridge)
    print('39 quadratic examples in each of two modes, 78 short-band errors detected')


def long_words():
    rng = Random(607)
    total = feasible = 0
    for _ in range(100):
        word = [(8,)] * 4
        for _ in range(36):
            base = rng.randrange(-5, 4)
            word.append(tuple(sorted({base, base + rng.randrange(5), base + 4})))
        # Exact, unrestricted DP: keep the lexicographically largest
        # realization of each height. Never apply a window here.
        choices = {0: ()}
        for s in word:
            nxt = {}
            for h, path in choices.items():
                for u in s:
                    if h + u >= 0:
                        nxt[h + u] = max(nxt.get(h + u, ()), path + (u,))
            choices = nxt
        if choices:
            feasible += 1
            for h, path in choices.items():
                assert selected(word, path, window(4)) == (h == min(choices))
                total += 1
    assert total > 1000
    print(f'100 length-40 words, {feasible} feasible, {total} endpoint representatives')


def series(alphabet, N):
    """Count guesses with multiplicities, compared against endpoint sets.

    Use distinct prime weights on letters. Compare ALL coefficients in
    the minimum and maximum markers x,y through t^N after this weighting.
    """
    W = window(max(1, max(s[-1] - s[0] for s in alphabet)))
    weights = list(zip(alphabet, (2, 3, 5, 7, 11, 13, 17)))
    assert len(weights) == len(alphabet)
    sets = {frozenset([0]): 1}
    guesses = {(0, 0, START): 1}
    checked = 0
    for n in range(N + 1):
        a, b = Counter(), Counter()
        for points, count in sets.items():
            a[min(points), max(points)] += count
        for (h, top, pairs), count in guesses.items():
            if win(pairs, W):
                b[h, top] += count
        assert a == b, (n, a - b, b - a)
        checked += len(a)
        if n == N:
            break
        out = defaultdict(int)
        for points, count in sets.items():
            for s, p in weights:
                new = frozenset(h + u for h in points for u in s if h + u >= 0)
                if new:
                    out[new] += count * p
        sets = out
        out = defaultdict(int)
        for (h, top, pairs), count in guesses.items():
            for s, p in weights:
                for u in s:
                    if h + u >= 0:
                        key = (h + u, top + max(s), advance(h + u, pairs, s, u, W))
                        out[key] += count * p
        guesses = out
    print(f'{len(alphabet)} letters, t^0..t^{N}, {checked} nonzero weighted coefficients')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Checks require assertions. Run without -O.')
    motzkin = tuple(s for k in (1, 2, 3) for s in combinations((-1, 0, 1), k))
    sparse = ((-3, 1), (-2, 0, 2), (1, 4), (3,), (-5,))
    exhaustive(motzkin, 5)
    exhaustive(sparse, 5)
    lower_bound()
    long_words()
    series(motzkin, 15)
    series(sparse, 9)
