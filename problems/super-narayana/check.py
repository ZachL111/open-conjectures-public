"""Exact arithmetic for Rodelet–Causse and Tevlin (87), arXiv:2505.09821."""
from functools import lru_cache
from math import comb
from sys import argv


@lru_cache(None)
def gaussian(n, k):
    if k == 0 or k == n:
        return 1
    return gaussian(n - 1, k) + (gaussian(n - 1, k - 1) << (bits * (n - k)))


def decode(num, degree):
    raw = num.to_bytes((degree + 1) * (bits // 8), 'little')
    width = bits // 8
    return [int.from_bytes(raw[i:i+width], 'little') for i in range(0, len(raw), width)]


def check(n, m):
    r = n - m
    row = []
    for k in range(r // 2 + 1):
        d = m*m + 2*k*(r-k)
        p, rem = divmod(gaussian(2*m, m)*gaussian(n, k)*gaussian(n, k+m), gaussian(n, m))
        c = decode(p, d)
        if rem or c != c[::-1] or sum(c)*comb(n,m) != comb(2*m,m)*comb(n,k)*comb(n,k+m):
            raise ArithmeticError((n,m,k))
        if any(c[i] < c[i-1] for i in range(1,d//2+1)):
            raise ValueError(('C1',n,m,k))
        row.append(p)
    row.extend(row[:(r+1)//2][::-1])
    for k in range(1, r//2 + 1):
        d = m*m + 2*k*(r-k)
        sq = decode(row[k]**2, 2*d)
        cross = decode(row[k-1]*row[k+1], 2*d-4)
        for shift in range(5):
            if any(sq[j+shift] < b for j,b in enumerate(cross)):
                raise ValueError(('C2 / shifted',n,m,k,shift))
    return r+1, max(0,r-1)


if __name__ == '__main__':
    limit = int(argv[1]) if len(argv) > 1 else 20
    # Each N(1) <= 2^(2m+2n). Nonnegative coefficients give the same
    # bound on digits, even for products after doubling the bit count.
    bits = 8 * (limit + 1)
    cases = [check(n,m) for n in range(limit+1) for m in range(n+1)]
    print('Through n =',limit,'including reflected indices')
    print('C1:',sum(a for a,b in cases),'C2 (all shifts 0..4):',sum(b for a,b in cases))
