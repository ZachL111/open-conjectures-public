"""Exact checks of Lemma 3 and the coefficient-ratio bound in Theorem 2.

Run with Python 3.10 or later and assertions enabled. The companion small.py
supplies partition enumeration and direct counting by unions of deleted cells.
"""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import runpy


def vectors(board, k):
    """Generate (x_1,...,x_k,y_1,...,y_k) using the bounds in Lemma 3."""
    for x in combinations_with_replacement(range(len(board) - k + 1), k):
        # With zero-based i, the row index is i + x[i] and the number
        # of available columns is its length minus k - 1 - i.
        choices = [range(board[i + xi] - (k - 1 - i)) for i, xi in enumerate(x)]
        for y in product(*choices):
            yield x + y


def run_flow_checks(max_area=16):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    small = runpy.run_path(str(Path(__file__).with_name("small.py")))
    boards = states = moves = ratios = 0
    for n in range(max_area + 1):
        for board in small["partitions"](n):
            boards += 1
            counts = Counter()
            for k in range(min(len(board), max(board, default=0)) + 2):
                shift = k * (k + 1) // 2
                C = shift + k
                valid = set(vectors(board, k))
                states += len(valid)
                levels = Counter(map(sum, valid))
                for e, count in levels.items():
                    assert 0 <= e <= n - shift
                    counts[k, shift + e] = count
                if not k:
                    assert valid == {()}
                    continue
                if not valid:
                    continue
                assert set(levels) == set(range(max(levels) + 1))
                assert levels[0] == 1
                incoming = Counter()
                for v in valid:
                    sent = 0
                    for j in range(2 * k):
                        weight = v[j]
                        if j < k:
                            prev = v[j - 1] if j else 0
                            weight = (k - j) * (v[j] - prev)
                        assert weight >= 0
                        if weight == 0:
                            continue
                        target = v[:j] + (v[j] - 1,) + v[j + 1:]
                        assert target in valid and sum(target) == sum(v) - 1
                        moves += 1
                        sent += weight
                        incoming[target] += weight
                    assert sent == sum(v)

                received = Counter()
                for v in valid:
                    e = sum(v)
                    assert incoming[v] <= e + C
                    received[e] += incoming[v]
                # The product of all upward ratios dominates the product on
                # any family of disjoint low-to-high intervals of steps.
                numerator = denominator = 1
                for e in range(1, max(levels) + 1):
                    ratios += 1
                    assert received[e - 1] == e * levels[e]
                    assert e * levels[e] <= (e - 1 + C) * levels[e - 1]
                    if levels[e] > levels[e - 1]:
                        numerator *= levels[e]
                        denominator *= levels[e - 1]
                    assert numerator <= denominator * comb(e + C - 1, C - 1)
                assert numerator <= denominator * comb(n + C - 1, C - 1)
            assert counts == small["rook_direct"](board), board

    print(f"Flow checks on partitions of area 0 through {max_area} = {boards}")
    print(f"Encoded placements including empty placements = {states}")
    print(f"Positive-weight moves checked = {moves}")
    print(f"Consecutive positive coefficient ratios checked = {ratios}")


if __name__ == "__main__":
    run_flow_checks()
