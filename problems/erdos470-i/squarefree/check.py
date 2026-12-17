"""Squarefree odd weird numbers through ten prime factors.

Run with Python 3.10+ and assertions enabled. The terminal test is pairs.cpp.
Every bound is integral. No third-party Python modules are required.
"""
from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
from subprocess import Popen, PIPE

if not __debug__:
    raise RuntimeError("Enable assertions for verification.")

K = 10
H = 1155
SIG = 2304
B = 12*H
N = 3_000_000
counts = Counter()


def sieve():
    table = bytearray(b'\1') * (N + 1)
    for p in range(2, isqrt(N)+1):
        if table[p]:
            table[p*p::p] = bytes(1+(N-p*p)//p)
    return [i for i in range(3, N+1) if table[i]]


primes = sieve()


def maximal(m, S, i, r, bound=0):
    """Test if the smallest r primes starting at index i suffice."""
    assert i + r <= len(primes), (m,S,i,r,bound)
    old = m*primes[i] if bound else 1
    for j in range(i, i+r):
        p = primes[j]
        m *= p
        S *= p+1
    return (2*m - S)*old <= bound*m


def divisors(v):
    ds = [1]
    for p in v:
        ds += [d*p for d in ds]
    return sorted(ds)


def add(bits, coins, limit):
    for x in coins:
        if x < limit:
            bits |= bits << x
    return bits & ((1 << limit)-1)


def seed(v=(), m=1, S=1, i=0):
    """Stop at the first usable interval on every viable branch."""
    r = K-len(v)
    if not maximal(m,S,i,r):
        return
    if len(v) >= 3:
        ds = divisors(v)[:-1]
        L = S-m
        assert L == sum(ds) and L < 10**7
        y = add(1,ds,L+1)
        b = (((1 << (L//2+1))-1) & ~y).bit_length()
        if b*8 < L and 2*L >= m:
            G = t = 0
            for x in ds:
                G = max(G,x-t)
                t += x
            g = gcd(m,S)
            holes = [e for e in range(2*g,b,4*g) if not (y>>e)&1]
            yield v,m,S,b,G,holes
            return
    assert r > 0 and 2*m > S
    while maximal(m,S,i,r):
        p = primes[i]
        i += 1
        yield from seed(v+(p,),m*p,S*(p+1),i)


def low(m,S,last,r,bound):
    """All positive deficiencies <= bound, using at most r more primes."""
    counts["low"] += 1
    d = 2*m-S
    assert d > 0
    if 2*gcd(m,S) > bound:
        return
    if d <= bound:
        yield m,d
    if not r:
        return
    lower = max(last,S//d)
    if r == 1:
        for p in range(lower+1,(S+bound)//d+1):
            # Exact trial division on the short last interval.
            assert p <= 10**12
            if all(p%a for a in range(2,isqrt(p)+1)):
                yield m*p,d*p-S
        return
    i = bisect_right(primes,lower)
    while maximal(m,S,i,r,bound):
        p = primes[i]
        i += 1
        yield from low(m*p,S*(p+1),p,r-1,bound)


def excess(m,S,last,r,holes,base,bits,send):
    """Record every last-pair task and check all one-prime completions."""
    counts["excess"] += 1
    d = 2*m-S
    assert d > 0 and r >= 2
    for e in holes:
        p, rem = divmod(S-e,d)
        assert rem or p <= last, ("single",m,p,e)
    if r == 2:
        counts["rows"] += 1
        print(m,S,last,len(holes),*holes,file=send)
        return
    i = bisect_right(primes,max(last,S//d))
    while maximal(m,S,i,r):
        p = primes[i]
        i += 1
        M = m*p
        T = S*(p+1)
        g = gcd(M,T)
        left = [e for e in holes if e%g == 0]
        if not left:
            continue
        y = bits
        if p <= left[-1]:
            y = add(bits,(p*x for x in base),left[-1]+1)
            left = [e for e in left if not (y>>e)&1]
        if left:
            excess(M,T,p,r-1,left,base,y,send)


def ordinary(send):
    for v,m,S,b,G,holes in seed(i=int(K==16)):
        counts["seeds"] += 1
        assert 2*m>S and 4 <= len(v) <= 5 and 2 <= G <= 7
        assert b <= B and G >= 2 and m > b
        if m == H:
            assert b == 3
            continue
        length = S-m-2*b+1
        assert length*3 >= m
        bound = (2*(K-len(v))*G*m)//length
        if K == 16 and m == 5005:
            assert bound <= 165 and G == 4
            assert not list(low(m,S,v[-1],12-len(v),bound))
            assert not list(low(m,S,v[-1],14-len(v),24))
        else:
            assert not list(low(m,S,v[-1],K-2-len(v),bound)), ("low",m)
        if holes:
            counts["with holes"] += 1
            counts["ordinary values"] += len(holes)
            if K == 10: assert set(holes) <= {6,30}
            base = divisors(v)
            y = add(1,base,b)
            excess(m,S,v[-1],K-len(v),holes,base,y,send)


def jump(send):
    assert list(low(H,SIG,384,3,6)) == [(H,6),(815634435,6)]
    assert list(low(H,SIG,1150,4,52)) == [(H,6)]
    base = divisors((3,5,7,11))
    assert H == base[-1] and sum(base) == SIG
    y = add(1,base,SIG+1)
    assert SIG+1-y.bit_count() == 9
    candidate = sum(1 << e for e in range(6,B,12))
    i = bisect_right(primes,1150)
    while maximal(H,SIG,i,6):
        p = primes[i]
        i += 1
        j = i
        while maximal(H*p,SIG*(p+1),j,5):
            q = primes[j]
            j += 1
            counts["jump pairs"] += 1
            assert p <= SIG and 28*q <= 80*H and 28*q <= SIG*p
            coins = sorted(t*x for t in (1,p,q) for x in base)
            total = 0
            for x in coins:
                assert x <= total+6
                total += x
            assert total == SIG*(1+p+q)
            assert total-2*B+1 >= 2*p*q
            z = add(1,coins,80*H)
            assert (z>>B) == (1 << (80*H-B))-1
            m,S = H*p*q,SIG*(p+1)*(q+1)
            assert 20*(S-m-2*B+1) >= 19*m
            g = gcd(m,S)
            u = candidate & ~z
            holes = []
            while u:
                bit = u & -u
                e = bit.bit_length()-1
                if e%g == 0:
                    holes.append(e)
                u -= bit
            if holes:
                counts["jump with holes"] += 1
                excess(m,S,q,4,holes,base,z & ((1<<B)-1),send)


if __name__ == "__main__":
    for K in (16,10):
        counts.clear()
        with Popen([str(Path(__file__).resolve().with_name("pairs"))],
                   stdin=PIPE, text=True) as proc:
            ordinary(proc.stdin)
            print("K",K,"ordinary",dict(counts),flush=True)
            if K == 10:
                jump(proc.stdin)
                print("K",K,"combined",dict(counts),flush=True)
            print(0,counts["rows"],0,0,file=proc.stdin)
        assert proc.returncode == 0
    print("PASS")
