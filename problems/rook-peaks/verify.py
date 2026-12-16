"""Reproduce the Garsia–Remmel peak checks. Run python3 -I verify.py."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import groupby
from math import ceil, comb, factorial, lcm, perm
from pathlib import Path
import runpy


def load_local(name):
    return runpy.run_path(str(Path(__file__).with_name(name)))


small = load_local("small.py")


def band_terms(bands, k):
    """(height, width) groups, shortest rows first. See audit.md."""
    def visit(j, h, above, shift, nums, dens):
        if h == k:
            yield shift, nums, tuple(sorted(dens))
            return
        if j == len(bands):
            return
        m, w = bands[j]
        above -= m
        for t in range(min(k-h, m, w-h)+1):
            extra = t*above + t*(t+1)//2
            top = tuple(m-i for i in range(t)) + tuple(w-h-i for i in range(t))
            bot = tuple(range(1, t+1)) + (1,)*t
            yield from visit(j+1, h+t, above, shift+extra, nums+top, dens+bot)
    assert k >= 0 and all(m > 0 and w > 0 for m, w in bands)
    assert all(x[1] < y[1] for x, y in zip(bands, bands[1:]))
    yield from visit(0, 0, sum(m for m, w in bands), 0, (), ())


@cache
def lift_denominator(dens):
    """Convert factors (1-q^a) to (1-q^period) with a finite numerator."""
    period = lcm(*dens)
    num = [1]
    for a in dens:
        out = [0] * (len(num)+period-a)
        for i, c in enumerate(num):
            for j in range(0, period, a):
                out[i+j] += c
        num = out
    return period, num


def reciprocal(dens, d):
    if not dens:
        return int(d == 0)
    period, num = lift_denominator(dens)
    r = len(dens)-1
    return sum(num[i] * comb((d-i)//period+r, r)
               for i in range(d % period, min(len(num), d+1), period))


def selected(bands, k, degrees):
    """Sparse evaluation by the row-subset product, including all mixed terms."""
    high = max(degrees)
    out = Counter()
    for shift, nums, dens in band_terms(bands, k):
        terms = Counter({shift: 1})
        for a in nums:
            # Counter subtraction would silently discard negative values.
            for d, c in list(terms.items()):
                if d + a <= high and c:
                    terms[d+a] -= c
        for d in degrees:
            value = sum(c * reciprocal(dens, d-j)
                        for j, c in terms.items() if j <= d and c)
            assert value >= 0
            out[d] += value
    return out


def test_sparse():
    checks = 0
    for n in range(13):
        for board in small["partitions"](n):
            direct = small["rook_direct"](board)
            bands = [(len(list(g)), w) for w, g in groupby(reversed(board))]
            for k in range(5):
                got = selected(bands, k, range(n+1))
                for d in range(n+1):
                    assert got[d] == direct[k, d], (board, k, d)
                    checks += 1
    print("Sparse coefficients vs. cell unions, area 0..12, k=0..4 =", checks)


def mul_interval(p, length):
    """Multiply by 1 + q + ... + q^(length-1) with a running sum."""
    assert length > 0
    now = 0
    result = []
    for i in range(len(p)+length-1):
        if i < len(p):
            now += p[i]
        if i >= length:
            now -= p[i-length]
        result.append(now)
    return result


def div_interval(p, length):
    """Exact division by [length]_q via (1-q)/(1-q^length)."""
    ans = []
    for i, c in enumerate(p):
        c -= p[i-1] if i else 0
        if i >= length:
            c += ans[i-length]
        assert c >= 0
        ans.append(c)
    answer = ans[:len(p)-length+1]
    assert mul_interval(answer, length) == p
    return answer


def square_counts(K):
    """Square part before adding rows 2 and 1, exponents in the full board."""
    m = 16*K*K
    out = [[1]]
    for k in range(1, K+1):
        p = mul_interval(mul_interval(out[-1], m-k+1), m-k+1)
        p = [0]*(k+2) + div_interval(p, k)
        assert sum(p) == comb(m, k)*perm(m, k)
        out.append(p)
    return out


def prepend(polys, r, width):
    out = [[1]]
    for k in range(1, len(polys)):
        t = [0]*r + mul_interval(polys[k-1], width-k+1)
        if len(t) < len(polys[k]):
            t.extend([0]*(len(polys[k])-len(t)))
        for i, c in enumerate(polys[k]):
            t[i] += c
        out.append(t)
    return out


def check_bound(k, p):
    start = k*(k+1)//2
    C = start+k
    assert not any(p[:start]) and p[start] == 1
    for i in range(start+1, len(p)):
        e = i-start
        assert e*p[i] <= (e-1+C)*p[i-1]


def test_two_rows():
    print("Two-long-row construction, full coefficient computations")
    for K in (2, 5, 12):
        m = 16*K*K
        D = 2*K*(m+2)
        L = D+K
        F = [comb(m, j)*perm(m, j) for j in range(K+1)]
        polys = prepend(prepend(square_counts(K), 2, L), 1, L)
        print(f"K={K}, m={m}, L={L}, D={D}, area={m*m+2*L}")
        for k in range(2, K+1):
            p = polys[k]
            check_bound(k, p)
            h = max(range(D), key=p.__getitem__)
            assert D*p[h] >= F[k] and 64*D*p[D] <= 57*F[k]
            assert 0 < p[D] < p[h] and p[D+1]-p[D] == F[k-2]
            if k <= 4:
                vals = selected([(m, m), (2, L)], k, [h, D, D+1])
                assert all(vals[d] == p[d] for d in (h, D, D+1))
            print(f"  k={k}, h={h}, c[h]={p[h]}, c[D]={p[D]}, c[D+1]={p[D+1]}")


def test_constants():
    total = 0
    for K in range(2, 65):
        m = 16*K*K
        D = 2*K*(m+2)
        for k in range(2, K+1):
            z = Fraction(k, (m-k+1)**2)
            assert D*(2*z+(D+1)*z*Fraction(k-1, (m-k+2)**2)) <= Fraction(57, 64)
            assert D-(k-1)*(2*m+1)-2 >= 0 and D-(k-2)*(2*m+1)-3 >= 0
            assert D+K-k >= D
            total += 1
    print("Theorem 1 arithmetic tests through K=64 =", total)
    total = 0
    for K in range(2, 17):
        for A in (Fraction(101, 100), 2, Fraction(17, 3), 100):
            bands = make_board(K, 8, A)
            for k in range(2, K+1):
                prev = 0
                last = 0
                for j, (m, w) in enumerate(bands):
                    B = m*w
                    D = 2*K*w
                    loss = comb(k, 2)*(Fraction(1, m)+Fraction(1, w)) + Fraction(prev, w)
                    assert loss < Fraction(1, 2)
                    T = Fraction(B**k, factorial(k)*D)
                    assert T >= last
                    M = sum(t for t, _ in bands[j+1:])
                    U = sum(t*v for t, v in bands[:j+1]) + M*D
                    assert 2*A*M*U**(k-1) < T*factorial(k-1)
                    prev, last = D, T
                    total += 1
    print("Theorem 2 group bounds, K=2..16, four factors, eight groups =", total)


def make_board(K, s, A):
    assert K >= 2 and s >= 2 and A > 1
    b = 4*K*K
    u = 1 + ceil(8*A*K*K)
    ms = [b*u**i for i in reversed(range(s))]
    bands = [(m, sum(ms)*u**(2*j)) for j, m in enumerate(ms)]
    assert sum(m*w for m, w in bands) <= 4*b*b*u**(3*(s-1))
    return bands


def test_peaks():
    for K, s, A in [(2, 6, 10), (4, 4, 2)]:
        bands = make_board(K, s, A)
        print(f"K={K}, peaks={s}, factor={A}, area={sum(m*w for m,w in bands)}")
        print("Groups from bottom (row count, length) =", bands)
        for k in range(2, K+1):
            # Specific candidate high indices around a single group's mean.
            points = []
            for j, (m, w) in enumerate(bands):
                offset = sum(t for t, _ in bands[j+1:])
                h = k*offset + (2*k*(m+w) - k*(k-1))//4
                points.append(h)
                if j+1 < s:
                    points.append(2*K*w)
            assert all(i < j for i, j in zip(points, points[1:]))
            vals = selected(bands, k, points)
            for i in range(1, len(points), 2):
                assert min(vals[points[i-1]], vals[points[i+1]]) > A*vals[points[i]] > 0
            print(f"  k={k}, (deleted cells, count) alternating high and low")
            for d in points:
                print(f"    {d} {vals[d]}")


def profile():
    """All rank-two coefficients from the second finite difference."""
    bands = [(64, 128), (8, 6400), (2, 320000)]
    widths = [w for m, w in reversed(bands) for _ in range(m)]
    dd = Counter()
    pairs = 0
    for r, w in enumerate(widths, 1):
        for t in range(r+1, len(widths)+1):
            a, b = w-1, widths[t-1]
            dd[r+t] += 1
            dd[r+t+a] -= 1
            dd[r+t+b] -= 1
            dd[r+t+a+b] += 1
            pairs += a*b
    pts = [212, 404, 6412, 12820, 320002]
    chosen = set(pts) | {d for d in dd if dd[d]}
    slope = val = total = 0
    values = {}
    mark = 3
    for d in range(max(dd)+1):
        slope += dd.get(d, 0)
        val += slope
        assert val >= 0
        total += val
        if d >= mark or d in chosen or d+1 in chosen:
            values[d] = val
            mark = max(d+1, 105*d//100)
    assert val == slope == 0 and pairs == total
    test = selected(bands, 2, list(values))
    assert all(test[d] == v for d, v in values.items())
    assert [values[d] for d in pts] == [305378, 99650, 369846, 131602, 438783]
    for j in (1, 3):
        assert min(values[pts[j-1]], values[pts[j+1]]) > 2*values[pts[j]]
    return "".join(f"{d} {v}\n" for d, v in values.items() if d >= 3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    small["run_rook_checks"]()
    test_sparse()
    test_two_rows()
    test_constants()
    test_peaks()
    load_local("flow.py")["run_flow_checks"]()
    load_local("corners.py")["run_corner_checks"]()
    plot = profile()
    assert Path(__file__).with_name("profile.dat").read_text() == plot
    print("Rank-two profile data points checked =", len(plot.splitlines()))
    print("Counts at 212, 404, 6412, 12820, 320002 = 305378, 99650, 369846, 131602, 438783")
    print("All checks passed.")
