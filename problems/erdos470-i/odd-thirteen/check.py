"""Exact small cases of the 29-base restriction. Use python3 -IB check.py."""
from collections import Counter
from math import gcd, isqrt, prod
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


H = 1365
D = divisors(H)
S = sum(D)
B = 160 * H
PRIMES = [q for q in range(1319, 10001) if prime(q)]


def add_layer(mask, scale, limit):
    for d in D:
        if scale*d >= limit:
            break
        mask |= mask << (scale*d)
    return mask & ((1 << limit) - 1)


def constants():
    assert H == 105*13 and 16*(13**2-1) == S
    assert [sum(divisors(H*p))-2*H*p for p in (3, 5, 7)] == [546, 238, 42]
    assert [sum(d for d in divisors(H) if d < H)] == [1323]
    g = 1
    for d in D[:-1]:
        g |= g << d
    assert g == (1 << 1324) - 1 - 4 - (1 << 1321)
    assert 21*H + 160*H < H*H
    assert F(H-46,H) > F(966,1000)
    for i, limit in [(1,F(8,7)),(2,F(1153,1000)),(15,F(1536,1000))]:
        assert (25-i)/(21-(i-1)*F(H,H-46)) <= limit
    assert F(1153+1536-2*966, 1000) == F(757,1000)
    assert F(790,1000)+F(8,7) < F(1934,1000) < F(S-2,H)
    assert F(160*1000-790,966) < 166
    assert F(2*H-42,H)*2*F(966,1000) - F(320,H) > 2*F(1153,1000)**2
    assert F(24*2*H,H-46) < 50
    assert F(117*1319**2,H) > 2000
    assert F(84*22*100,95) < 2000
    assert F(320,1319*1321) < F(1,1000)
    print("base and rational margins passed")


def initial_checks():
    deltas = [j for j in range(-46, 60) if gcd(105+j, 210) == 1][:21]
    assert len(deltas) == 21 and max(map(abs, deltas)) == 46
    assert sum(deltas) == -46
    assert 67*1318 + 21*47**2 < 103*1318
    print("offsets", deltas, "sum", sum(deltas))
    clusters = max(sum(gcd(j+t, 210) == 1 for t in range(47)) for j in range(210))
    assert clusters == 12
    print("maximal count in 47 integers coprime to 210", clusters)
    assert S == 2688 and H - (S-H) == 42
    assert PRIMES[:2] == [1319, 1321]
    p, q = PRIMES[:2]
    total = S*(1+p+q)
    bits = 1
    for r in (1, p, q):
        bits = add_layer(bits, r, total+1)
    assert bits == (1 << (total+1)) - 1 - 4 - (1 << (total-2))
    print("special pair", p, q, "three-layer total", total, "only holes", 2, total-2)
    # 22 distinct new primes, with at least one of the two smallest absent.
    ps = [p] + PRIMES[2:23]
    assert len(ps) == 22 and q not in ps
    assert 100000*S*prod(ps) < 199999*H*prod(t-1 for t in ps)
    print("22-prime comparison omitting the second prime", ps[-1], "passed")


def completions(chosen, start):
    # Most favorable completion to 24 bases at the proposed next prime.
    need = 24 - len(chosen)
    assert 1 <= need <= 24
    for i in range(start, len(PRIMES)-need+1):
        ps = chosen + PRIMES[i:i+need]
        if S*prod(ps) <= 2*H*prod(p-1 for p in ps):
            return
        yield i
    raise AssertionError("The prime table ended before a failed ratio")


def search():
    calls, survivors = Counter(), Counter()
    first, second, largest = set(), set(), 0
    full = tuple(range(42, B, 84))

    def visit(chosen, start, bits, pending):
        nonlocal largest
        for i in completions(chosen, start):
            p = PRIMES[i]
            largest = max(largest, p)
            stage = len(chosen)+1
            calls[stage] += 1
            if stage == 1:
                first.add(p)
            if stage == 2:
                second.add(p)
            extended = add_layer(bits, p, pending[-1]+1)
            if stage == 1:
                missing = pending
            else:
                missing = tuple(e for e in pending if not (extended >> e) & 1)
            if missing:
                survivors[stage] += 1
                # All branches must close well before this cap.
                assert stage < 15, (chosen, p, missing)
                visit(chosen+[p], i+1, extended, missing)

    visit([], 0, add_layer(1, 1, B), full)
    assert 10*max(first | second) <= 11*H
    print("first two maxima", max(first), max(second), "largest tried", largest)
    print("depth eligible still_missing")
    for depth in sorted(calls):
        print(depth, calls[depth], survivors[depth])
    print("total eligible prefixes", sum(calls.values()))
    print("all branches closed")


if __name__ == "__main__":
    constants()
    initial_checks()
    search()
