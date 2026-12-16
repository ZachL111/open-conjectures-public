"""Exact recurrence for minima at fixed order and leaf count. Python 3.9+."""
from functools import lru_cache
from math import isqrt


def total(*terms):
    coeff = {}
    for s in terms:
        for r,c in s:
            coeff[r] = coeff.get(r,0)+c
    return tuple(sorted((r,c) for r,c in coeff.items() if c))


def scale(m,s):
    return tuple((r,m*c) for r,c in s) if m else ()


@lru_cache(None)
def f(i,j):
    rad = i*i+i*j+j*j
    a = max(v for v in range(1,isqrt(rad)+1) if rad % (v*v)==0)
    return ((rad//(a*a),a),)


def sign(s):
    # Terms are collected by squarefree radicand before interval refinement.
    if not s:
        return 0
    bits = 32
    while True:
        lo = hi = 0
        for r,c in s:
            root = isqrt(r << (2*bits))
            lo += c*root + min(0,c)
            hi += c*root + max(0,c)
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        bits *= 2


def best(options):
    winner = None
    for option in options:
        if winner is None or sign(total(option[0],scale(-1,winner[0]))) < 0:
            winner = option
    return winner


def greedy(degrees):
    # Nonleaf degrees only, in nonincreasing order.
    a = sorted(degrees, reverse=True)
    children = a[1:] + [1]*(2+sum(d-2 for d in a))
    parents = [a[0]] + [d for d in a for _ in range(d-1)]
    assert len(children) == len(parents)
    return total(*(f(u,v) for u,v in zip(parents,children)))


def dp(p,M,prune=True):
    """Return (exact score, one labeled core). A core is (label, tuple of children)."""
    # Every tree has label at most k = M-2p+2.
    lo,hi = 2,M-2*p+2
    if prune:
        r,s = M//p,(M+p-1)//p
        lo=max(lo,min(r,(866*(r+1)-90+999)//1000))
        hi=min(hi,max(s,(1000*(s-1)+90)//866))
    def feasible(j,a):
        return lo*j <= a <= hi*j

    @lru_cache(None)
    def branch(j,a,d,top=False):
        if j<1 or not feasible(j-1,a-d):
            return None
        def options():
            for count in range(min(j-1,d-1+int(top))+1):
                h = forest(d,j-1,a-d,count)
                if h is not None:
                    yield total(scale(d,f(d,1)),h[0]), (d,h[1])
        return best(options())

    @lru_cache(None)
    def forest(d,j,a,count):
        if not count:
            return ((),()) if j==a==0 else None
        if count>j or not feasible(j,a):
            return None
        def options():
            sizes = [j] if count==1 else range(1,j-count+2)
            for size in sizes:
                first = max(size*lo,a-(j-size)*hi)
                last = min(size*hi,a-(j-size)*lo)
                for y in range(first,last+1):
                    rest = forest(d,j-size,a-y,count-1)
                    if rest is None:
                        continue
                    for u in range(lo,hi+1):
                        one = branch(size,y,u)
                        if one is None:
                            continue
                        cost = total(one[0],rest[0],f(d,u),scale(-1,f(d,1)),scale(-1,f(u,1)))
                        yield cost, (one[1],)+rest[1]
        return best(options())

    ans = best(result for d in range(lo,hi+1)
               if (result:=branch(p,M,d,True)) is not None)
    branch.cache_clear()
    forest.cache_clear()
    return ans


def low_degrees(p, M):
    """Unique optimal list for mean degree at most 16 (p nonleaves)."""
    if not 2*p <= M <= 16*p:
        raise ValueError("mean outside the explicit range")
    r = M - 15*p
    if r <= 0:
        q, rem = divmod(M, p)
        return [q+1]*rem + [q]*(p-rem)
    t = 0 if r < 15 else max(0, min((p-2)//16, (15*r+2-p)//14, (r+3)//17))
    return [17]*t + [16]*(r-2*t) + [15]*(p-r+t)


def star_degrees(p, M):
    """Return every winning degree list for q > p-2 and p >= 2."""
    def degrees(a):
        b, r = divmod(M-a, p-1)
        return [a] + [b+1]*r + [b]*(p-1-r)

    def change(a):
        return sign(total(greedy(degrees(a+1)), scale(-1, greedy(degrees(a)))))

    left, right = (M+p-1)//p, M-2*p+2
    while left < right:
        mid = (left+right)//2
        if change(mid) < 0:
            left = mid+1
        else:
            right = mid
    yield degrees(left)
    if left < M-2*p+2 and change(left) == 0:
        yield degrees(left+1)


def minimum(n,k):
    if (n,k)==(1,0):
        return ()
    if (n,k)==(2,2):
        return f(1,1)
    if n<3 or not 0<=k<=n-1 or (k==1 and n==3):
        raise ValueError("infeasible parameters")
    if k==0:
        return scale(n,f(2,2))
    if k==1:
        if n==4:
            return total(f(3,1),scale(2,f(3,2)),f(2,2))
        return total(scale(3,f(3,2)),f(2,1),scale(n-4,f(2,2)))
    p,M = n-k,2*n-2-k
    if p == 1:
        return scale(k,f(k,1))
    if M <= 16*p:
        return greedy(low_degrees(p, M))
    if M > (p-2)*p:
        return greedy(next(star_degrees(p, M)))
    return dp(p,M)[0]


if __name__ == "__main__":
    from sys import argv
    n,k = map(int,argv[1:])
    score=minimum(n,k)
    print(" + ".join(f"{c} sqrt({r})" for r,c in score) or 0)
