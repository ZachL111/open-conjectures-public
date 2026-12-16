"""Exhaustive checks of the overlap reduction on short words up to relabeling.

The proof for arbitrary lengths appears in main.tex. This is supplementary.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions")


def words(n, prefix=()):
    if len(prefix) == n:
        yield prefix
    else:
        for c in range(max(prefix, default=-1)+2):
            yield from words(n, prefix+(c,))


@lru_cache(None)
def complexity(w):
    # Test each stem length and period independently.
    for d in range(1, len(w)+1):
        for start in range(d):
            if all(w[i] == w[start+(i-start) % (d-start)] for i in range(d, len(w))):
                return d
    raise ArithmeticError


def canonical(w):
    ren = {}
    return ''.join(str(ren.setdefault(c, len(ren))) for c in w)


def roles(w):
    # Maximizing states distinct across letters. At most one letter splits.
    yield None, w
    for c in set(w):
        rest = [j for j, a in enumerate(w) if a == c][1:]
        for mask in range(1, 1 << len(rest)):
            states = list(w)
            for i, j in enumerate(rest):
                if (mask >> i) & 1:
                    states[j] = -1
            yield c, tuple(states)


def classes(w, D, counts):
    n = len(w)
    for a in range(n):
        for b in range(a+4, n+1):
            t = w[a:b]
            if len(set(t)) == 2 and complexity(t) >= 4:
                counts['binary factor'] += 1
                return
            if len(t) in (5, 7) and canonical(t) in ('00112', '01012', '0110112'):
                counts['ternary factor'] += 1
                return
    mismatches = []
    for a, b in combinations(range(n), 2):
        h = next((j for j in range(n-b) if w[a+j] != w[b+j]), None)
        assert h is not None or b >= D
        if h is not None:
            mismatches.append((a,b,h))
    counts['words with no short factor'] += 1
    for special, state in roles(w):
        if any(state[a] == state[b] and h < b-a for a,b,h in mismatches):
            counts['disjoint incompatible intervals'] += 1
            continue
        pairs = []
        for a,b,h in mismatches:
            if state[a] == state[b]:
                assert b == a+1 and h == 1
                if b < D:
                    pairs.append(a)
        assert pairs
        if special is None:
            assert len(pairs) >= 2 and pairs[-1] >= pairs[0]+3
            counts['two disjoint triples'] += 1
            continue
        t = next((t for t in pairs if w[t] != special), pairs[0])
        for l in set(state) - {state[t],state[t+2]}:
            h = state.index(l)
            assert h not in (t,t+1,t+2)
            if w[h] == w[t]:
                assert h < D and h+1 < n and h+1 != t
                assert w[h+1] != w[t+2]
                counts['same letter extra charge'] += 1
        counts['one charged triple'] += 1

def equality(w):
    """Build a witness if the word has the asserted equality form."""
    for t in range(len(w)-3):
        a, b = w[t], w[t+3]
        if a == b or w[t:t+3] != (a,)*3 or w.count(b) != 1 or a in w[:t]:
            continue
        rest = w[t+4:]
        first = rest.index(a) if a in rest else len(rest)
        if rest[first:] not in [(), (a,), (a,a)]:
            continue
        outside = set(w)-{a,b}
        nxt = {c: set() for c in outside}
        for x, y in zip(w, w[1:]):
            if x in outside:
                nxt[x].add(y)
        if not all(len(s) <= 1 for s in nxt.values()):
            continue
        ix = {c: j+3 for j, c in enumerate(sorted(outside))}
        ix[a] = 0
        rows = [[(a, i, F(1,4)), (a, i+1, F(3,4))] for i in range(2)]
        rows.append([(a, 2, F(1,4)), (b, ix[rest[0]] if rest else 0, F(3,4))])
        rows += [[(c, ix[next(iter(nxt[c]),c)], F(1))] for c in sorted(outside)]
        assert len(rows) == len(set(w))+1
        value = [F(1)]*len(rows)
        for x in reversed(w):
            value = [sum(prob*value[j] for ch,j,prob in row if ch == x) for row in rows]
        assert value[ix[w[0]]] == F(81,256)
        return True
    return False


def main():
    counts = Counter()
    for n in range(4,10):
        for w in words(n):
            d = len(set(w))+1
            D = complexity(w)
            if d < 3 or D <= d:
                continue
            counts['eligible words'] += 1
            classes(w, D, counts)
            if equality(w):
                counts['equality constructions'] += 1
    for key in sorted(counts):
        print(key, counts[key])
    assert counts['one charged triple'] and counts['same letter extra charge']


if __name__ == '__main__':
    main()
