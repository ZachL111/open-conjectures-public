"""Check the residue description, types and meander transitions against endpoint sets.

Python 3.9+, standard library. Run without -O. The height cap limits only
the exhaustive graph search. No words are sampled in that search.
"""

from collections import Counter, deque
from itertools import combinations
from math import lcm
from random import Random


def alphabet(B):
    return [s for n in range(1, B + 2)
            for s in combinations(range(-B, B + 1), n) if s[-1] - s[0] <= B]


def extend(points, s):
    """Ground truth: propagate actual walk heights, independently of deficits."""
    return frozenset(y + step for y in points for step in s if y + step >= 0)


class Check:
    def __init__(self, B):
        L = lcm(*range(1, B + 1))
        C = B * L
        K = B * (C + L)
        T = C + K + 2 * B + L
        H = T + L + B
        self.L, self.C, self.K, self.T, self.H = L, C, K, T, H
        self.count = Counter()

    def encode(self, points):
        h, x = max(points), min(points)
        D = {h - p for p in points}
        d = h - x
        assert all(i - self.L in D for i in D if i >= self.C)
        offsets = {}
        for p in points:
            r = (h - p) % self.L
            offsets[r] = min(p - x, offsets.get(r, p - x))
        assert max(offsets.values()) <= self.K
        if d < self.T:
            return x, frozenset(D), None
        fringe = frozenset(i for i in D if i < self.C)
        # For deficits >= C, membership uses only a residue and its offset.
        recovered = {h - i for i in fringe}
        recovered.update(p for p in range(x, h - self.C + 1)
                         if offsets.get((h - p) % self.L, d + 1) <= p - x)
        assert recovered == points
        # Interpret the data a second way using the two successive prunings
        # in the source paper. The masks only use d modulo L and finite data.
        j, rem = divmod(d, self.L)
        b = {(rem - r) % self.L for r in offsets}
        delta = max(b) - rem
        assert 0 <= delta < self.L and j >= self.T // self.L
        bottom = {p for r, o in offsets.items()
                  for p in range((rem - r) % self.L, o, self.L)}
        top = set(range(delta)) | {delta + a for a in range(self.C) if a not in fringe}
        base = {i * self.L + p for i in range(j + 1) for p in b}
        lo = min(base)
        base -= {lo + a for a in bottom}
        hi = max(base)
        base -= {hi - a for a in top}
        assert {p + x for p in base} == points
        return x, fringe, offsets

    def predict(self, state, s):
        """Input consists only of the minimum x, finite state and letter."""
        x, small, offsets = state
        c = max(s)
        if offsets is None:
            h = x + max(small)
            return self.encode(extend({h - i for i in small}, s))
        best = {}
        for r, offset in offsets.items():
            for step in s:
                y = x + offset + step
                if y < 0:
                    # Count differences from the incorrect rule y = max(y, 0).
                    self.count['negative candidates'] += 1
                    y %= self.L
                    self.count['nonzero wraps'] += int(y != 0)
                key = (r + c - step) % self.L
                best[key] = min(y, best.get(key, y))
        low = frozenset(i + c - step for i in small for step in s
                        if i + c - step < self.C)
        z = min(best.values())
        return z, low, {r: y - z for r, y in best.items()}

    def test(self, points, state, s):
        following = extend(points, s)
        self.count['edges'] += 1
        h = max(points)
        boundary = self.H
        # Check the independent bounded-deficit tracker used for prefixes.
        g = h + max(s)
        actual = {g - p for p in following if g - p <= boundary}
        predicted = {h - p + max(s) - a for p in points if h - p <= boundary
                     for a in s if h - p + max(s) - a <= min(g, boundary)}
        assert actual == predicted
        assert bool(following) == (g >= 0)
        if h > boundary:
            expected = self.encode(following)
            got = self.predict(state, s)
            assert got == expected, (state, s, expected, got)
            mode = 'wide' if state[2] is not None else 'narrow'
            self.count['high ' + mode] += 1
            if mode == 'wide':
                # Replacing all nonempty sets by intervals gives this wrong rule.
                wrong = max(0, min(points) + min(s))
                self.count['interval errors'] += int(wrong != min(following))
        return following


def exhaustive(B, cap):
    """All sets reachable along prefixes whose maxima never exceed cap."""
    check = Check(B)
    letters = alphabet(B)
    initial = frozenset({0})
    seen = {initial}
    queue = deque([initial])
    while queue:
        points = queue.popleft()
        state = check.encode(points)
        for s in letters:
            nxt = check.test(points, state, s)
            if nxt and max(nxt) <= cap and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    assert check.count['edges'] == len(seen) * len(letters)
    assert check.count['high narrow'] and check.count['high wide']
    if B == 2:
        assert check.count['interval errors']
    print(f'B={B}, cap={cap}, {len(letters)} letters, {len(seen)} sets',
          dict(check.count))


def mixed_residues():
    """Taller examples, including sparse progressions, holes and mixed steps."""
    check = Check(3)
    letters = alphabet(3)
    rng = Random(231103234)
    for seed in ((0, 3), (0, 2), (0, 1, 3), (0, 2, 3)):
        for extra in ((), ((0, 2),), ((0, 3),), ((-1,), (-2,))):
            points = frozenset({0})
            for s in (seed,) * 70 + extra:
                points = check.test(points, check.encode(points), s)
            for _ in range(24):
                state = check.encode(points)
                for s in letters:
                    check.test(points, state, s)
                points = extend(points, rng.choice(letters))
    assert check.count['interval errors'] and check.count['nonzero wraps']
    print('B=3, deterministic stress tests', dict(check.count))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable checks.')
    exhaustive(1, 16)
    exhaustive(2, 42)
    mixed_residues()
