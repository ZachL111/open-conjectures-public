"""Two obstructions to extending the nine-cycle slice argument to 76."""
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Keep Python assertions enabled")

Z = range(9)


def plane(a, b, c):
    return {(x, y, (a*x+b*y+c) % 9) for x, y in product(Z, repeat=2)}


def slices(code):
    return [{p[:i]+p[i+1:] for p in code if (p[i]-j) % 9 in (0, 1)}
            for i in range(3) for j in Z]


def check(code):
    assert len(code) == 76
    for p, q in combinations(code, 2):
        assert any((a-b) % 9 not in (0, 1, 8) for a, b in zip(p, q))


first = plane(2, 4, 0) - {(0, 0, 0), (1, 1, 6), (3, 7, 7), (5, 5, 3), (7, 3, 8)}
check(first)
assert all(len(mask) < 18 for mask in slices(first)[:18])

second = {tuple(map(int, x)) for x in """
000 012 024 043 048 051 055 063 067 075 087
104 116 128 131 136 170 182
208 211 223 243 250 255 257 262 274 276
303 315 327 330 335 378 381
407 410 422 453 458 461 465 473 485
502 514 526 534 538 541 546 577 580
606 618 621 660 664 672 684
701 713 725 733 737 740 745 752 757 776 788
805 817 820 871 883
""".split()}
check(second)
masks = slices(second)
assert all(max(map(len, masks[j:j+9])) == 18 for j in (0, 9, 18))
planes = [plane(a, b, c) for a, b, c in product((2, 4, 5, 7), (2, 4, 5, 7), Z)
          if (a in (2, 7)) != (b in (2, 7))]
assert len(planes) == 72
overlap = max(len(second & model) for model in planes)
margin = max(min(2*len(s & t)-len(s) for s, t in zip(masks, slices(model)))
             for model in planes)
assert (overlap, margin) == (59, -1)
print("C9 size 76: both obstructions verified. Best overlap 59, best margin -1.")
