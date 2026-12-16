"""Independent finite checks of reversed Garsia–Remmel rook polynomials.

A board is a tuple of positive row lengths in weakly decreasing order,
starting at the top. The empty tuple is allowed. Each returned Counter
maps (rank, number of deleted cells) to the number of placements.
"""
from collections import Counter
from math import comb, factorial


def partitions(area, limit=None):
    if area == 0:
        yield ()
        return
    for width in range(min(area, limit or area), 0, -1):
        for rest in partitions(area - width, width):
            yield (width,) + rest


def rook_direct(board):
    """Place rooks top down. Combine their actual sets of deleted cells."""
    cells = [(i, j) for i, width in enumerate(board) for j in range(width)]
    attacks = {(i, j): frozenset((r, c) for r, c in cells
                                 if (r == i and c <= j) or (c == j and r <= i))
               for i, j in cells}
    counts = Counter()

    def search(i, columns, deleted):
        if i == len(board):
            counts[len(columns), len(deleted)] += 1
            return
        search(i + 1, columns, deleted)
        for j in range(board[i]):
            if j not in columns:
                search(i + 1, columns | {j}, deleted | attacks[i, j])

    search(0, set(), frozenset())
    return counts


def rook_recurrence(board):
    """Add rows bottom up, numbering the top row 1."""
    counts = Counter({(0, 0): 1})
    for r in range(len(board), 0, -1):
        new = counts.copy()  # Leave the new row without a rook.
        for (rank, degree), value in counts.items():
            free = board[r - 1] - rank
            assert free >= 0
            for shift in range(r, r + free):
                new[rank + 1, degree + shift] += value
        counts = new
    return counts


def run_rook_checks(max_area=20):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    total = placements = monomials = impossible = 0
    for area in range(max_area + 1):
        for board in partitions(area):
            exact = rook_direct(board)
            dp = rook_recurrence(board)
            assert exact == dp, (board, exact - dp, dp - exact)
            assert exact[0, 0] == 1
            height, width = len(board), max(board, default=0)
            sizes = Counter()
            for (rank, degree), count in exact.items():
                assert 0 <= rank <= min(height, width)
                assert rank <= degree <= area and count > 0
                assert rank or degree == 0
                sizes[rank] += count
            assert sizes[1] == area
            assert sizes[min(height, width) + 1] == 0
            assert set(sizes) == set(range(max(sizes) + 1))
            if height * width == area:
                for k in range(min(height, width) + 2):
                    assert sizes[k] == comb(height, k) * comb(width, k) * factorial(k)
            impossible += min(height, width) + 1 - max(sizes)
            total += 1
            placements += exact.total()
            monomials += len(exact)
    print(f"Partitions of area 0 through {max_area} = {total}")
    print(f"Rook placements including empty placements = {placements}")
    print(f"Nonzero coefficients checked = {monomials}")
    print(f"Zero polynomials through rank min(height, width) + 1 = {impossible}")


if __name__ == "__main__":
    run_rook_checks()
