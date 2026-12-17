"""Independent finite classification of the first separating counterexamples."""
from itertools import combinations, permutations, product


def uc(rows):
    return all((a | b) in rows for a, b in combinations(rows, 2))


def reduced(rows, n):
    columns = {tuple(x for x in rows if x & (1 << i)) for i in range(n)}
    return () not in columns and len(columns) == n and max(map(len, columns)) == 4


def order(rows):
    """Canonical comparison matrix, independent of the order of listing."""
    return min(tuple((x | y) == y for x in listed for y in listed)
               for listed in permutations(rows))


def relabel(rows, p):
    return tuple(sorted(sum(1 << p[i] for i in range(4) if x & (1 << i)) for x in rows))


def classify():
    small = {order(rows) for rows in combinations(range(8), 5)}
    nonempty = {order(rows) for rows in combinations(range(1, 8), 5)}
    closed = {order(rows) for rows in combinations(range(1, 8), 5) if uc(rows)}
    seen = set()
    reps = []
    for rows in combinations(range(1, 16), 5):
        if not uc(rows) or not reduced(rows, 4) or rows in seen:
            continue
        orbit = {relabel(rows, p) for p in permutations(range(4))}
        assert not seen.intersection(orbit)
        seen.update(orbit)
        code = order(rows)
        reps.append((rows, len(orbit), code in small, code in nonempty, code in closed))
    # Directly enumerate the six-set problem, allowing omission of the empty set.
    six = {rows for rows in combinations(range(16), 6) if uc(rows) and reduced(rows, 4)}
    assert six == {(0, *rows) for rows in seen}
    print("representative, orbit size, embeds in cube, embeds without empty, UC without empty")
    for r in reps:
        print(*r)
    print("Labelled families per convention:", len(seen))
    print("Orbits per convention:", len(reps))
    print("No order embedding in the 3-cube:", sum(not r[2] for r in reps))


def sizes():
    # Verify the number-of-failures bound for all binary increment strings.
    checked = 0
    for steps in product(range(2), repeat=14):
        phi = 1
        total = 0
        for n, jump in enumerate(steps, start=3):
            phi += jump
            total += bool(jump or 2 * phi < n)
            assert 2 * total >= n - 2
            checked += 1
    print("Prefix count checks:", checked)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    classify()
    sizes()
