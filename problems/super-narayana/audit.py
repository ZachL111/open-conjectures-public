"""Independent exact q-factorial and coefficient audit. Use Python 3.8+."""
from collections import Counter
from functools import lru_cache
from sys import argv


def add(*polys):
    v = [0] * max(map(len, polys))
    for p in polys:
        for i, c in enumerate(p):
            v[i] += c
    return tuple(v)


def mul(*polys):
    p = (1,)
    for b in polys:
        v = [0] * (len(p)+len(b)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(b):
                v[i+j] += x*y
        p = tuple(v)
    return p


def diff(a,b):
    return add(a,tuple(-v for v in b))


def shift(p,d):
    return (0,)*d + p


def qint(i):
    return (1,)*i if i else (0,)


def factorial_ratio(top, bottom):
    # Replace each [a]! by product (1-q^i). The counts of factors agree.
    factors = Counter(i for a in top for i in range(1,a+1))
    factors.subtract(i for b in bottom for i in range(1,b+1))
    assert sum(factors.values()) == 0
    p = [1]
    for i in (+factors).elements():
        p.extend([0]*i)
        for j in reversed(range(i,len(p))):
            p[j] -= p[j-i]
    for i in (-factors).elements():
        for j in range(i,len(p)):
            p[j] += p[j-i]
        assert not any(p[-i:])
        del p[-i:]
    return tuple(p)


@lru_cache(None)
def g(n,k):
    if not 0 <= k <= n:
        return (0,)
    return factorial_ratio([n],[k,n-k])


def check(limit):
    counts = Counter()
    for m in range(limit+1):
        b = g(2*m,m)
        c = factorial_ratio([2*m,1],[m,m+1])
        t1 = mul(qint(2),c)
        t2 = factorial_ratio([2*m,4],[m,2,m+2])
        prev = {}
        for r in range(limit-m+1):
            row = []
            for k in range(r+1):
                l = r-k
                p = factorial_ratio([2*m,r,m+r],[m,k,l,k+m,l+m])
                assert len(p) == m*m+2*k*l+1 and p == p[::-1]
                assert all(p[j] >= p[j-1] for j in range(1,len(p)//2+1))
                row.append(p)
                counts['C1'] += 1
            for k in range(1,r):
                square = mul(row[k],row[k])
                cross = mul(row[k-1],row[k+1])
                for d in range(5):
                    assert min(diff(square,shift(cross,d))) >= 0
                counts['C2'] += 1
            if r:
                l = r-1
                assert row[1] == mul(c,qint(r),qint(m+r))
                rhs = b if l == 0 else mul(t1,qint(m+2*l))
                if l >= 2:
                    rhs = add(rhs,shift(prev[l-2],2))
                assert row[1] == rhs
                prev[l] = row[1]
                counts['edge recurrence'] += 1
            if r >= 2:
                actual = diff(mul(row[1],row[1]),mul(row[0],row[2]))
                a = qint(r)
                e = g(r,2)
                terms = [
                    mul(b,b,diff(mul(a,a),e)),
                    shift(mul(b,t1,e,diff(add(a,a),qint(r-2))),m+1),
                    shift(mul(t1,t1,e,diff(e,g(r-2,2))),2*m+2),
                    shift(mul(g(r,4),c,t2,diff(mul(qint(2),qint(m+2)),shift(qint(m+1),2))),2*m+2)
                ]
                assert all(min(x)>=0 for x in terms)
                assert not any(diff(actual,add(*terms))), (m,r)
                counts['edge identity'] += 1
    print('n <=',limit,dict(counts))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O. These checks use assert.')
    check(int(argv[1]) if len(argv)>1 else 15)
