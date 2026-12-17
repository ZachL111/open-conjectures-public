"""Check every deferred five-prime record independently."""
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


@lru_cache(maxsize=None)
def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p) + 1))


@lru_cache(maxsize=None)
def component(p, a):
    return (p ** (a + 1) - 1) // (p - 1)


def verify(row, e, bound):
    p, q, r, m, s, lo, hi = map(int, row.split())
    assert 5 < p < q < r and p in {11, 17, 19, 23, 29}
    assert p != e
    z = m
    total = 1
    for t in (3, 5, p, q, r):
        assert prime(t)
        a = 0
        while z % t == 0:
            z //= t
            a += 1
        assert a >= 2 and a % 2 == 0
        total *= component(t, a)
    d = 2 * m - s
    assert z == 1 and gcd(m * e, s) == 1 and s == total and d > 0
    assert lo == max(r + 2, s // d + 1)
    assert hi == (6 * m - 1) // d
    assert lo <= hi and hi > 10000 and m * lo**6 <= bound


e, digits = map(int, sys.argv[1:])
bound = 10**digits
files = [Path(prefix + str(e)) for prefix in ("boxes", "rest")]
remaining = set(files[1].read_bytes().splitlines())
count = 0
with files[0].open("rb") as src:
    for record in src:
        count += 1
        verify(record, e, bound)
        remaining.discard(record.rstrip())
assert not remaining
print("Reconstructed five-prime records", count)
for path in files:
    print("SHA256", path, sha256(path.read_bytes()).hexdigest())
