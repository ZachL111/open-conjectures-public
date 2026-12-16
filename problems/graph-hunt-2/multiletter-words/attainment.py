"""Word equality tests for Proposition 2. No floating point is used."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions are required")


def successors(w):
    out = {c: set() for c in w}
    for a, b in zip(w, w[1:]):
        out[a].add(b)
    return out


def assignment(w, d):
    """Return a block number for each letter, or None. Assumes K > d."""
    mult = Counter(w)
    letters = list(mult)
    K = len(letters)
    assert K > d
    if K >= 2*d:
        if K != len(w):
            return None
        return {a: i % d for i, a in enumerate(letters)}
    needed = K-d
    eligible = {a for a in letters if mult[a] == 1}
    if len(eligible) < 2*needed:
        return None
    ans = {}
    used = 0
    for a, after in successors(w).items():
        if len(after) > 2:
            return None
        if len(after) == 2:
            if used == needed or not after <= eligible:
                return None
            for b in after:
                ans[b] = used
            used += 1
            eligible -= after
    while used < needed:
        ans[eligible.pop()] = used
        ans[eligible.pop()] = used
        used += 1
    for a in letters:
        if a not in ans:
            ans[a] = used
            used += 1
    assert used == d
    return ans


def special(w, d):
    """Return (a,b) in the first case of Proposition 2 or None."""
    nxt = successors(w)
    assert len(nxt) == d
    conflicts = [a for a in nxt if len(nxt[a]) >= 2]
    if len(conflicts) != 1:
        return None
    a = conflicts[0]
    k = w.index(a)
    if k+2 >= len(w) or w[k+1] != a or w[k+2] == a:
        return None
    b = w[k+2]
    if w.count(b) != 1 or a in w[k+3:-1]:
        return None
    return a, b


def witness(w, d):
    """Build the attaining clock as a list of (letter,destination,probability) rows."""
    K = len(set(w))
    assert K >= d
    nxt = successors(w)
    if K == d:
        hit = special(w, d)
        if hit is None:
            return None
        a, b = hit
        state = {c: i for i, c in enumerate(nxt)}
        i, j = state[a], state[b]
        target = lambda c: state[next(iter(nxt[c]), c)]
        rows = [[(c, target(c), F(1))] for c in nxt]
        rows[i] = [(a, i, F(1,3)), (a, j, F(2,3))]
        rows[j] = [(a, j, F(1,3)), (b, target(b), F(2,3))]
    else:
        state = assignment(w, d)
        if state is None:
            return None
        sizes = Counter(state.values())
        rows = [[] for _ in range(d)]
        for c, i in state.items():
            possible = {state[y] for y in nxt[c]}
            assert len(possible) <= 1
            rows[i].append((c, next(iter(possible), i), F(1, sizes[i])))
    return state[w[0]], rows


def probability(clock, w):
    start, rows = clock
    assert all(sum(p for _, _, p in row) == 1 for row in rows)
    val = [F(1)] * len(rows)
    for a in reversed(w):
        val = [sum(p*val[j] for c, j, p in row if c == a) for row in rows]
    return val[start]


def strings(n, start=()):
    if len(start) == n:
        yield start
        return
    for a in range(max(start, default=-1)+2):
        yield from strings(n, start+(a,))


@lru_cache(None)
def partitions(K, d):
    m, r = divmod(K, d)
    return [v for v in strings(K) if
            sorted(Counter(v).values()) == [m]*(d-r)+[m+1]*r]


def brute_blocks(w, d):
    """Separate exhaustive partition test for a canonical alphabet."""
    mult = Counter(w)
    for v in partitions(len(mult), d):
        size = Counter(v)
        if any(size[v[c]] > 1 and mult[c] > 1 for c in mult):
            continue
        edges = {(c, v[b]) for c, b in zip(w, w[1:])}
        if len(edges) == len(set(w[:-1])):
            return True
    return False

def brute_special(d, bound):
    """Generate the normal-form clocks independently for d from 2 to 5."""
    result = set()
    # State zero emits a. State one emits a or b. Other labels are deterministic.
    for steps in product(range(d), repeat=d-1):
        rows = [[(0, 0, F(1,3)), (0, 1, F(2,3))],
                [(0, 1, F(1,3)), (1, steps[0], F(2,3))]]
        rows += [[(c, steps[c-1], F(1))] for c in range(2, d)]
        for start in range(d):
            frontier = {((), start): F(1)}
            for _ in range(bound):
                new = Counter()
                words = Counter()
                for (word, i), mass in frontier.items():
                    for c, dest, p in rows[i]:
                        key = word+(c,)
                        new[key, dest] += mass*p
                        words[key] += mass*p
                frontier = new
                for w, p in words.items():
                    if p == F(8, 27) and len(set(w)) == d and any(
                            len(v) >= 2 for v in successors(w).values()):
                        labels = {}
                        result.add(tuple(labels.setdefault(c, len(labels)) for c in w))
    return result


def check():
    for d in range(2, 6):
        examples = brute_special(d, 8)
        accepted = set()
        for n in range(d+1, 9):
            for w in strings(n):
                if max(w)+1 != d:
                    continue
                clock = witness(w, d)
                if clock is not None:
                    assert probability(clock, w) == F(8,27)
                    accepted.add(w)
        assert accepted == examples
        print('K=d', d, 'equality words through length eight', len(accepted))
    total = wins = 0
    for n in range(3, 9):
        for w in strings(n):
            K = max(w)+1
            for d in range(2, K):
                total += 1
                clock = witness(w, d)
                assert (clock is not None) == brute_blocks(w, d)
                if clock is not None:
                    m, r = divmod(K, d)
                    bound = F(1, m**(m*(d-r))*(m+1)**((m+1)*r))
                    assert probability(clock, w) == bound
                    wins += 1
    print('K>d partition comparisons through length eight', total, 'attaining clocks', wins)


if __name__ == '__main__':
    check()
