"""Exhaustively test the small-union lemma on groups of small order. Python 3.10+."""
from collections import defaultdict, deque
from itertools import permutations


def check(name, elements, product):
    number = {g: i for i, g in enumerate(elements)}
    table = [[number[product(x, y)] for y in elements] for x in elements]
    n = len(elements)
    assert table[0] == list(range(n))
    assert all(len(set(row)) == n for row in table)
    # Enumerate subgroups by adjoining every element and closing under products.
    subs = {frozenset([0])}
    todo = deque(subs)
    while todo:
        h = todo.popleft()
        for g in set(range(n)) - h:
            gens = h | {g}
            seen = {0}
            stack = [0]
            while stack:
                x = stack.pop()
                for y in gens:
                    z = table[x][y]
                    if z not in seen:
                        stack.append(z)
                        seen.add(z)
            b = frozenset(seen)
            if b not in subs:
                subs.add(b)
                todo.append(b)
    # Every union below the cutoff is reachable by adjoining single cosets
    # without crossing it. Deduplicate sets, retaining all possible sizes L.
    by_size = defaultdict(set)
    for h in subs:
        for row in table:
            by_size[len(h)].add(sum(1 << row[x] for x in h))
    tested = 0
    values = set()
    for size, cosets in by_size.items():
        seen = set(cosets)
        stack = list(seen)
        while stack:
            u = stack.pop()
            deficit = 2 * size - u.bit_count()
            m, remainder = divmod(2 * size, deficit)
            assert m >= 2 and remainder == 0, (name, size, u, deficit)
            values.add(m)
            for v in cosets:
                w = u | v
                if w.bit_count() < 2 * size and w not in seen:
                    stack.append(w)
                    seen.add(w)
        tested += len(seen)
    print(name, 'subgroups', len(subs), 'unions by size', tested, 'M', sorted(values))
    return tested


def main():
    total = 0
    for k in [3, 4]:
        total += check(f'S{k}', list(permutations(range(k))), lambda x, y: tuple(x[j] for j in y))
    for k in [4, 6, 8, 12]:
        total += check(f'D{2*k}', [(a,b) for a in range(k) for b in range(2)],
                       lambda x, y: ((x[0]+(-1)**x[1]*y[0]) % k, x[1]^y[1]))
    total += check('C2^4', list(range(16)), lambda x, y: x ^ y)
    total += check('C3^2', list(range(9)), lambda x, y: (x+y)%3+3*((x//3+y//3)%3))
    print('Distinct (L, union) tests across all eight groups:', total)


if __name__ == '__main__':
    main()
