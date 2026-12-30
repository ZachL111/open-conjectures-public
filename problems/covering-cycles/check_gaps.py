"""Small independent construction and exact checks. No numerical step is needed for the proof."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def marked(n, k):
    for x in combinations(range(n), k):
        gaps = [(x[i] - x[i - 1]) % n for i in range(k)]
        for i, gap in enumerate(gaps):
            if gap == max(gaps):
                yield x[i:] + x[:i]


def sequence(n, k):
    graph = defaultdict(list)
    words = list(marked(n, k))
    for w in words:
        graph[w[:-1]].append(w[1:])
    stack = [words[0][:-1]]
    path = []
    while stack:
        v = stack[-1]
        if graph[v]:
            stack.append(graph[v].pop())
        else:
            path.append(stack.pop())
    assert path[0] == path[-1]
    cycle = [v[0] for v in path[::-1][:-1]]
    assert len(cycle) == len(words)
    extended = cycle + cycle[: k - 1]
    windows = Counter(tuple(extended[i:i+k]) for i in range(len(cycle)))
    assert windows == Counter(words)
    assert len({frozenset(w) for w in windows}) == comb(n, k)
    unique = 0
    for cuts in combinations(range(1, n+1), k-1):
        points = (0,) + cuts + (n+1,)
        gaps = [b-a for a, b in zip(points, points[1:])]
        unique += gaps.count(max(gaps)) == 1
    assert len(cycle) * k == n * unique
    assert len(cycle) * (n-k+1) <= n * comb(n, k)
    return cycle


if __name__ == "__main__":
    for n in range(2, 16):
        print(n, [len(sequence(n, k)) for k in range(2, n+1)])
