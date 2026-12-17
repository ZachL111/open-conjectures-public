"""Exact small checks for Six summands and generalized Sidon sets.

Run with Python 3.10 or later. These are finite diagnostics. The
inequalities for all sufficiently large N use the proof in main.tex.
"""
from collections import Counter
from itertools import combinations_with_replacement


def subsets(n):
    for mask in range(1 << n):
        yield {j + 1 for j in range(n) if mask >> j & 1}


def b22(values):
    counts = Counter(x + y for x, y in combinations_with_replacement(values, 2))
    return max(counts.values(), default=0) <= 2


def is_avoiding(sums, k):
    """Search for a k-clique, allowing negative, zero and positive summands."""
    if not sums:
        return True
    # For x_1 < ... < x_k with k >= 3 and sums in [1,H], we have
    # x_2 >= 1, x_2 < H, x_1 >= 1-x_2 and x_k <= H-x_2.
    high = max(sums)
    vertices = list(range(1 - high, high + 1))
    # Keep only neighbors with larger labels, to visit each tuple once.
    neighbors = [sum(1 << (i + z - 2 * x) for z in sums if z > 2 * x
                     and z - x <= high)
                 for i, x in enumerate(vertices)]

    def found(pool, need):
        while pool.bit_count() >= need:
            if need == 1:
                return True
            bit = pool & -pool
            i = bit.bit_length() - 1
            pool ^= bit
            if found(pool & neighbors[i], need - 1):
                return True
        return False

    return not found((1 << len(vertices)) - 1, k)


def check():
    if not __debug__:
        raise RuntimeError("Run without Python optimization flags.")
    equalities = 0
    for b in subsets(11):
        assert b22(b) == is_avoiding({2 * x for x in b}, 4), b
        equalities += 1
    print(f"Four-average equivalence: {equalities} subsets checked")

    for k in (6, 7):
        single = mixed = 0
        for n in range(2, 17):
            odds = set(range(1, 2 * n, 2))
            for b in subsets((n + 1) // 2):
                if is_avoiding({2 * x for x in b}, k - 2):
                    a = odds | {4 * x - 2 for x in b}
                    assert is_avoiding(a, k), (n, k, b)
                    single += 1
        # Test all subsets up to D=6 in two adjacent moduli. Include
        # every residue of N modulo 6 at the smaller sizes.
        for n in range(12, 44):
            odds = set(range(1, 2 * n, 2))
            parity = 1 - (n % 2)
            for b in subsets(n // 6 - 1):
                if b and is_avoiding({2 * x for x in b}, k - 2):
                    a = odds | {4 * x - 2 * parity for x in b} | {2 * n}
                    assert all(1 <= x <= 2 * n for x in a)
                    assert {x % 4 for x in a if x % 2 == 0} == {0, 2}
                    assert len(a) == n + len(b) + 1
                    assert is_avoiding(a, k), (n, k, b, a)
                    mixed += 1
        print(f"k={k}: {single} single-class examples, {mixed} mixed examples")


if __name__ == "__main__":
    check()
