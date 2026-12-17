"""Independently reconstruct the fixed powers, bounds, partitions and obstructions."""
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")


@lru_cache(maxsize=None)
def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p) + 1))


@lru_cache(maxsize=None)
def component(p, a):
    return (p ** (a + 1) - 1) // (p - 1)


def verify(row):
    p, q, r, m, s, lo, hi = map(int, row.split())
    assert 5 < p < q < r and p in {17, 19}
    z = m
    total = 1
    for t in (3, 5, p, q, r):
        assert prime(t)
        a = 0
        while z % t == 0:
            z //= t
            a += 1
        assert a >= (16 if t == 3 else 2) and a % 2 == 0
        total *= component(t, a)
    d = 2 * m - s
    assert z == 1 and gcd(m * 11, s) == 1 and s == total and d > 0
    assert lo == max(r + 2, s // d + 1)
    assert hi == (6 * m - 1) // d
    assert 3000 <= lo <= hi and hi > 10000 and m * lo**6 <= 10**90


def witness(line):
    tag, m, s, q, x, j, test, w = line.split()
    assert tag == 'divisibility' and test == 'obstruction'
    m, s, q, x, j, w = map(int, (m, s, q, x, j, w))
    assert 0 < m*x*x <= 10**90 and prime(q)
    assert j > 0 and x % q**j == 0 and x % q**(j+1) != 0
    assert (2*m*x*x+11) % (s*component(q,2*j)) == 0
    assert 1 < w < q and x % w == 0


for a, v in zip(range(4, 16, 2), (11, 1093, 757, 3851, 797161, 11)):
    assert component(3, a) % v == 0
    assert v == 11 or (prime(v) and pow(-22, (v-1)//2, v) == v-1)
assert 3**16 == 43046721 and component(3, 16) == 64570081

original = Path('boxes11')
count = 0
hits = 0
with original.open('rb') as stream:
    for folder in map(Path, ('a','b','c')):
        file = folder/'boxes11'
        n = 0
        with file.open('rb') as rows:
            for row in rows:
                assert stream.readline() == row
                verify(row)
                n += 1
        assert n > 0 and not (folder/'rest11').read_bytes()
        text = (folder/'res').read_text().splitlines()
        main, = [line for line in text if line.startswith('E ')]
        assert main.startswith(f'E 11 rows {n} ') and main.endswith('residual 0')
        assert text[-1].startswith('progression bound ')
        for line in text:
            if line.startswith('divisibility '):
                witness(line)
                hits += 1
        count += n
        print(folder, n, sha256(file.read_bytes()).hexdigest())
    assert not stream.readline()
print('Reconstructed five-prime records', count)
print('Verified obstructions', hits)
print('SHA256 boxes11', sha256(original.read_bytes()).hexdigest())
