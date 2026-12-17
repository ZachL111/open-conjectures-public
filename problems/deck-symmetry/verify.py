"""Finite consistency tests for Alternating groups and graph reconstruction."""
from math import comb, factorial, isqrt, prod
from itertools import permutations, combinations_with_replacement
from collections import Counter


def integer_bounds():
    for a in range(100, 25001):
        d = isqrt(4*a-1)+1  # ceil(2 sqrt(a))
        cap = a*(a-1).bit_length()
        assert cap+a<=a*a and cap < comb(d, 3)
        assert 1 << (d-6) > a*a
        p = a // d
        assert d - max(isqrt(a), d//4) > max(8,p)
        assert 1 << (d-max(isqrt(a),d//4)-2) > a
        q = d-4
        l = q//4
        assert comb(q,l) >= 4**l and (2*l+4)**2 > a
        assert (q-l)**2 > a
    # The block-size estimates after squaring and raising to d.
    for a in range(100,2501):
        for d in range(3,isqrt(4*a-1)+1):
            assert (d+1)**(2*d)*(2*a)**2 <= d*d*4**d*(2*a)**d
    # e < 2.719 from the factorial series with geometric tail.
    assert 1000*(sum(factorial(8)//factorial(k) for k in range(9))+1) < 2719*factorial(8)
    assert 2*2719**20*2**10 < 4000**20
    assert 2**10 > 4*3**5
    print('Integer checks passed through a=25000, block estimates through a=2500.')


def partitions(n, top):
    if not n:
        yield ()
    for k in range(1, min(n, top)+1):
        for p in partitions(n-k,k):
            yield (k,)+p


def tails():
    tests = 0
    for n in range(1,25):
        for r in partitions(n,n):
            for j in range(len(r)):
                s = sum(r[j:])
                assert prod((i+1)**x for i,x in enumerate(r[j:]))*r[j]**s >= factorial(s)
                tests += 1
    print('Histogram tails checked:',tests)


def alternating_examples():
    # Products of signed permutation arrays on successive blocks.
    # Test the restricted support bound and all lowered coefficients.
    tests = 0
    for a,b in combinations_with_replacement(range(2,5),2):
        def sign(p):
            return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        F = {p+q:sign(p)*sign(q) for p in permutations(range(a)) for q in permutations(range(b))}
        target = tuple(range(a))+tuple(range(b))
        for j in range(b):
            def same(w):
                return all((x==y if x<j else y>=j) for x,y in zip(target,w))
            data = {tuple(y-j for y in w if y>=j):coef for w,coef in F.items() if same(w)}
            assert len(data)==prod(x+1 for x in next(iter(data)))
            for v in range(1,b-j):
                for u in range(v):
                    out=Counter()
                    for w,coef in data.items():
                        for k,x in enumerate(w):
                            if x==v:
                                out[w[:k]+(u,)+w[k+1:]]+=coef
                    assert not any(out.values())
            tests+=1
    print('Restricted signed arrays checked:',tests)


def extraction():
    # On degree-q words of exponents (r_1,...,r_q), bound the centered
    # multilinear functional for all partial partitions through q=24.
    tests=0
    for q in range(1,25):
        for k in range(q+1):
            for p in partitions(k,k):
                assert prod((2*i-1)**2 for i in p) <= 3**q
                tests+=1
    print('Centered coefficient estimates checked:',tests)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions are required')
    integer_bounds()
    tails()
    alternating_examples()
    extraction()
