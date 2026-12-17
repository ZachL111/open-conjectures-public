"""Exact cap bounds. Integer and Fraction arithmetic only, Python >= 3.10."""
from fractions import Fraction as Q

A, B, g, target = Q(540, 1000), Q(460, 1000), Q(498, 1000), Q(518, 1000)


def cap_bound(N=256):
    """The largest coordinate is 1, then r and s with 0 <= s <= r <= 1.
    On each box, bound overlaps from below at the lower left corner and
    the norm from above at the upper right corner. Ignore ordering inside
    diagonal boxes. Any of the three pairs could have the better phase.
    """
    assert A + B == 1 and A > B > 0 and g*g < A*B
    # cos(3*angle) at angle 2*pi/9 and the test value 3/4.
    c = Q(3, 4)
    assert 4*c**3-3*c < -Q(1, 2)
    print("Triple angle and phase coefficient checks passed.")
    count, worst = 0, Q(1)
    # Work in units of 1/N on coordinates and 1/1000 on overlaps.
    for i in range(N):
        for j in range(i+1):
            x = (N, i, j)
            norm = N*N + (i+1)**2 + (j+1)**2
            for order in [(0, 1, 2), (0, 2, 1)]:
                pairs = list(zip(order, order[1:] + order[:1]))
                for best in pairs:
                    overlap = max(540*x[a]**2 + 460*x[b]**2 +
                                  (747 if best == (a,b) else 498)*x[a]*x[b]
                                  for a,b in pairs)
                    assert overlap > 518*norm, (i,j,order,best)
                    worst = min(worst, Q(overlap, 1000*norm))
                    count += 1
    assert worst > target
    print(f"Grid size {N}. Certified {count} boxes with order and phase choices.")
    print(f"Smallest certified squared overlap >= {worst} > {target}.")


def matrix_checks():
    """Exhaust all multiplicity patterns, using reversed common spectra."""
    patterns = [(1,1),(2,1),(1,2)]
    for u,v in [(x,y) for x in patterns for y in patterns]:
        top = set(range(u[0])) & set(range(3-v[0],3))
        bottom = set(range(3-u[1],3)) & set(range(v[1]))
        assert bool(top) == (u[0] == v[0] == 2)
        assert bool(bottom) == (u[1] == v[1] == 2)
    print("All nine multiplicity pairs passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    cap_bound()
    matrix_checks()
