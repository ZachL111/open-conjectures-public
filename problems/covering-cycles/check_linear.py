"""Strict linear construction and consistency checks for signed crossings."""
from collections import Counter
from itertools import combinations


def stage_list(r, M):
    A, C, E = (list(range(r+j, M, 3)) for j in (3, 2, 1))
    B, D, F = (list(range(r-j, -3, -3)) for j in (4, 5, 3))
    return [r-1, r, *A, *B, r-2, *C, *D, *E, *F], [*A, *B, r-2], C, D


def make(n):
    assert n >= 5
    M = n-2
    p = stage_list(0, M)[0]
    word = p[2:]

    def step(kind):
        a, b, y = p[:3]
        if kind == 'H':
            p[:] = [b, y, *p[3:], a]
        elif kind == 'N':
            p[:] = [y, b, *p[3:], a]
        elif kind == 'I':
            p[:] = [a, b, *p[3:], y]
        else:
            raise AssertionError
        word.append(p[-1])

    for r in range(M):
        expected, first, idle, second = stage_list(r, M)
        assert p == expected
        for kind, run in [('N', first), ('I', idle), ('N', second)]:
            for x in run:
                assert p[2] == x
                step(kind)
        if r+1 < M:
            step('H')
    for z in (-2, -1):
        for _ in range(n-1):
            if p[1] == z:
                break
            step('H')
        assert p[1] == z
        for _ in range(n-2):
            step('N')
    return [x+2 for x in word]


def check_word(n, w):
    k = n-2
    masks = set()
    window = 0
    for i, x in enumerate(w):
        assert 0 <= x < n and not window >> x & 1
        window |= 1 << x
        if i+1 >= k:
            masks.add(window)
            window ^= 1 << w[i+1-k]
    assert len(masks) == n*(n-1)//2
    assert 3*len(w) <= 2*n*n+15*n


def check_lifts(n, w, reverse=False):
    # Recompute every transition in last-occurrence order.
    k, T = n-2, len(w)-n+2
    letters = range(n)
    p = sorted(set(letters) - set(w[:k]), reverse=reverse) + w[:k]
    initial = p[:]
    d, F, B = [0]*n, [0]*n, [0]*n
    swaps, net = Counter(), Counter()
    for t in range(T):
        a, b, y = p[:3]
        B[a] += 1
        B[b] += 1
        F[y] += 1
        x = w[t+k]
        assert y == w[t] and x in (a, b, y)
        for j in range(p.index(x), 0, -1):
            u, v = p[j-1], p[j]
            d[u] += 1
            d[v] -= 1
            swaps[min(u, v), max(u, v)] += 1
            net[u, v] += 1
            net[v, u] -= 1
            p[j-1], p[j] = v, u
        p.append(p.pop(0))
    assert p[2:] == w[-k:]
    D = (2*len(w)+n-1)//n-n+12
    e = [B[i]+(i in p[:2])-n+1 for i in letters]
    for i in letters:
        assert abs(d[i]-B[i]+2*F[i]) <= 2
        assert 0 <= e[i] <= D+d[i]
    final = [(p.index(i)+T) % n for i in letters]
    a = [final[i]-d[i] for i in letters]
    assert all(a[i] % n == initial.index(i) for i in letters)
    order = sorted(letters, key=a.__getitem__)
    incoming, outgoing = [0]*n, [0]*n
    for i, j in combinations(order, 2):
        z = (a[j]-a[i])//n + (final[i] > final[j])
        assert z == net[i, j] >= 0
        incoming[j] += z
        outgoing[i] += z
    assert max(incoming) <= D
    assert all(outgoing[i]-incoming[i] == d[i] for i in letters)
    for t in range(D+1):
        S = [i for i in letters if incoming[i] >= t]
        outside = set(letters) - set(S)
        for j in S:
            assert min((net[i, j] for i in outside), default=0) >= 0
            assert sum(net[i, j] for i in outside) >= t
        pairs = list(combinations(S, 2))
        internal = sum(abs(net[pair]) for pair in pairs)
        assert internal <= sum(incoming[j]-t for j in S)
        assert sum(e[j] for j in S) <= (D-t)*len(S)
        assert sum(swaps[pair] for pair in pairs) <= len(pairs)+sum(e[j] for j in S)


if __name__ == '__main__':
    for n in range(5, 161):
        w = make(n)
        check_word(n, w)
        if n <= 80:
            check_lifts(n, w)
            check_lifts(n, w[::-1], True)
        if n in [5, 6, 8, 10, 20, 40, 80, 160]:
            print(n, len(w), 'L/n²', round(len(w)/n**2, 7))
    print('Strict linear covers passed for 5 <= n <= 160')
    print('Signed crossings and level sets passed in both directions for 5 <= n <= 80')
