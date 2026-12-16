"""Independent southeast-corner recurrence in deletion order.

This is the two-case decomposition of Lewis and Morales (2024), equation (4).
Nothing from the row-choice calculation is used in this recursion.
"""
from functools import cache
from pathlib import Path
import runpy


@cache
def polynomials(board):
    if not board:
        return ((1,),)
    r, w = len(board), board[-1]
    no = polynomials(board[:-1] + ((w-1,) if w > 1 else ()))
    yes = polynomials(tuple(x-1 for x in board[:-1] if x > 1))
    offset = r+w-1
    result = [list(p) for p in no]
    for k, smaller in enumerate(yes, 1):
        if k == len(result):
            result.append([])
        dst = result[k]
        if len(dst) < offset+len(smaller):
            dst.extend([0]*(offset+len(smaller)-len(dst)))
        for i, value in enumerate(smaller, offset):
            dst[i] += value
    return tuple(tuple(p) for p in result)


def run_corner_checks(max_area=31):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    small = runpy.run_path(str(Path(__file__).with_name("small.py")))
    boards = nonzero = equalities = 0
    for n in range(max_area+1):
        for board in small["partitions"](n):
            boards += 1
            seq = polynomials(board)
            assert seq[0] == (1,)
            if n <= 20:
                direct = small["rook_recurrence"](board)
                assert {(k, d): v for k, p in enumerate(seq)
                        for d, v in enumerate(p) if v} == direct
            for k, p in enumerate(seq[1:], 1):
                shift = k*(k+1)//2
                C = shift+k
                assert len(p) <= n+1 and not any(p[:shift]) and p[shift] == 1
                for d in range(shift, len(p)):
                    assert p[d] > 0
                    nonzero += 1
                    if d > shift:
                        e = d-shift
                        gap = (e-1+C)*p[d-1] - e*p[d]
                        assert gap >= 0, (board, k, d)
                        equalities += gap == 0
    assert polynomials((4,)*4)[2][3:6] == (1, 3, 7)
    polynomials.cache_clear()
    print(f"Corner recurrence, partitions of area 0 through {max_area} = {boards}")
    print("Positive coefficients at positive ranks =", nonzero)
    print("Equalities in (6) at e > 0 on positive support =", equalities)
    print("4 x 4 square, k=2, first three supported terms = 1, 3, 7")


if __name__ == "__main__":
    run_corner_checks()
