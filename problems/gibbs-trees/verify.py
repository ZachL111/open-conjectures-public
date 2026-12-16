"""Run all checks with python3 -I verify.py (Python 3.10+)."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
import runpy


def constants():
    # Substitute u=1-x in the integral of Lemma 2, integrate u^2 log u.
    tree_rate = F(1, 2)
    order_rate = F(1, 2) - F(1, 3) - F(1, 3)**2
    assert order_rate == F(1, 18)
    assert 2*order_rate == F(1, 9)
    assert F(1, 2)*(F(1, 3)-F(1, 2)**2) == F(1, 24)
    # Power-series bounds for log(10e) < 10/3.
    assert sum(F(7, 3)**i/factorial(i) for i in range(10)) > 10
    assert F(1)-F(5, 8)-F(5, 32) == F(7, 32)
    assert F(7, 32)/4 >= F(1, 20)
    # Alternating partial sums bracket I. Independently trap pi/4
    # via 4 atan(1/5) - atan(1/239) (also check the tangent identity).
    tangent = F(1, 5)
    for _ in range(2):
        tangent = 2*tangent/(1-tangent*tangent)
    assert (tangent-F(1, 239))/(1+tangent/239) == 1

    def atan(x, n):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    p_lo = 16*atan(F(1, 5), 8)-4*atan(F(1, 239), 9)
    p_hi = 16*atan(F(1, 5), 9)-4*atan(F(1, 239), 8)
    lo = sum(F((-1)**(i-1), i*i) for i in range(1, 2001))
    hi = lo+F(1, 2001**2)
    assert F(822466, 10**6) < lo < p_lo*p_lo/12 < p_hi*p_hi/12 < hi < F(822468, 10**6)
    print("Poisson rates (tree, discovery) =", tree_rate, order_rate)
    print("Active ranks / n =", 2*order_rate)
    print("Cold integral bracket = (0.822466, 0.822468)")


def matrices(n, edge_list, mask, cap):
    deg = [0]*n
    for i, (x, y) in enumerate(edge_list):
        if mask >> i & 1:
            deg[x] += 1
            deg[y] += 1
    L = [[0]*n for _ in range(n)]
    for i, (x, y) in enumerate(edge_list):
        if mask >> i & 1 and max(deg[x], deg[y]) <= cap:
            L[x][x] += 1
            L[y][y] += 1
            L[x][y] -= 1
            L[y][x] -= 1
    power = [[int(x == y) for y in range(n)] for x in range(n)]
    for _ in range(4):
        power = [[sum(a*b for a, b in zip(row, col)) for col in L] for row in power]
        yield sum(power[x][x] for x in range(n))


def expansion(n, l, cap):
    # Finite-n counterpart of (19), at retention probability 1/2 and
    # unit retained weights. Sum all signed edge terms beginning at 0.
    total = F(0)
    for moves in product(range(2*(n-1)), repeat=l):
        x, parity, used = 0, 0, set()
        for step in moves:
            y = (x+1+step//2) % n
            used.add(tuple(sorted((x, y))))
            if step % 2:
                x = y
                parity ^= 1
        if x:
            continue
        vertices = {u for e in used for u in e}
        other = list(set(combinations(sorted(vertices), 2))-used)
        v = len(vertices)
        for mask in range(1 << len(other)):
            required = used | {e for j, e in enumerate(other) if mask >> j & 1}
            ways = 1
            for u in vertices:
                extra = cap-sum(u in e for e in required)
                ways *= sum(comb(n-v, j) for j in range(min(extra, n-v)+1))
            total += F((-1)**parity * ways, 1 << (comb(v, 2)+v*(n-v)))
    return total


def traces():
    comparisons = 0
    for n in range(2, 6):
        edges = list(combinations(range(n), 2))
        count = 1 << len(edges)
        for cap in range(1, n):
            direct = [0]*4
            for mask in range(count):
                for j, answer in enumerate(matrices(n, edges, mask, cap)):
                    direct[j] += answer
            for j, actual in enumerate(direct, 1):
                assert F(actual, n*count) == expansion(n, j, cap)
                comparisons += 1
    print("Degree-truncated trace comparisons =", comparisons)


def histories():
    # Components known before the next two ranks. All orders of the
    # remaining intercomponent edges are equally likely. At each stage
    # compare counts per target vertex conditional on all earlier choices.
    tests = cases = 0
    for sizes in ((2, 1, 1), (1, 2, 1), (1, 1, 2), (1, 2, 2),
                  (2, 1, 2), (2, 2, 1), (1, 1, 1, 1), (2, 1, 1, 1)):
        units = [i for i, size in enumerate(sizes) for _ in range(size)]
        edges = [(x, y) for x, y in combinations(range(len(units)), 2)
                 if units[x] != units[y]]
        data = defaultdict(Counter)
        for seq in permutations(edges):
            cases += 1
            seen, hist = {0}, ()
            while len(seen) < len(sizes):
                for x, y in seq:
                    if (units[x] in seen) != (units[y] in seen):
                        if units[y] in seen:
                            x, y = y, x
                        data[hist][y] += 1
                        seen.add(units[y])
                        hist += ((x, y),)
                        break
        for hist, counts in data.items():
            seen = {0} | {units[y] for _, y in hist}
            assert set(counts) == {y for y, i in enumerate(units) if i not in seen}
            assert len(set(counts.values())) == 1
            tests += 1
    print("Intercomponent orders, conditional histories =", cases, tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    constants()
    traces()
    histories()
    for name in ("exchanges.py", "discovery.py"):
        runpy.run_path(str(Path(__file__).with_name(name)), run_name="__main__")
    print("All checks passed.")
