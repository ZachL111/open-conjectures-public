"""Second calculation. Separate code for numerical steps in README.md."""
from collections import Counter
from math import gcd, isqrt, prod
from bisect import bisect_right, bisect_left

if not __debug__:
    raise RuntimeError('Enable assertions')

# Odd sieve, value 2*i+1 at index i.
N = 3_000_000
odd = [True]*N
for i in range(1,isqrt(2*N)//2+1):
    if odd[i]:
        p = 2*i+1
        for j in range(p*p//2,N,p):
            odd[j] = False
primes = [2*i+1 for i in range(1,N) if odd[i]]


def candidates(a,b):
    if b < a:
        return []
    if b >= 2*N:
        assert b-a <= 5000
        return [p for p in range(a|1,b+1,2) if pow(2,p-1,p)==1]
    return primes[bisect_left(primes,a):bisect_right(primes,b)]


def proper(factors):
    d = [1]
    for p,u in factors:
        powers = [1]
        while powers[-1] < u:
            powers.append(p*powers[-1])
        d = [a*b for a in d for b in powers]
    return sorted(d)[:-1]


def union(ds):
    runs = [(0,0)]
    for x in ds:
        next_runs = []
        for a,b in sorted(runs+[(l+x,r+x) for l,r in runs]):
            if next_runs and next_runs[-1][1]+1 >= a:
                c,d = next_runs.pop()
                next_runs.append((c,max(b,d)))
            else:
                next_runs.append((a,b))
        runs = next_runs
        if len(runs)>4000:
            return None
    return runs


def width(runs):
    return max([1]+[a-d for (_,d),(a,_) in zip(runs,runs[1:])])


def witness(factors,e):
    # Descending inclusion/exclusion with a lower feasibility bound.
    ds = [d for d in proper(factors) if d <= e]
    stack = [(len(ds),sum(ds),e)]
    while stack:
        i,t,y = stack.pop()
        if y == 0 or y == t:
            return True
        if y < 0 or y > t:
            continue
        x = ds[i-1]
        stack.append((i-1,t-x,y))
        stack.append((i-1,t-x,y-x))
    return False


def certify(P, active, n, sigma, r):
    if len(P) < 3 or 2*sigma <= 3*n:
        return None
    runs = union(proper(P))
    if runs is None or len(runs)%2==0:
        return None
    a,b = runs[len(runs)//2]
    assert a+b == sigma-n
    span = b-a+1
    if 2*span < n or a > 10000:
        return None
    G = width(runs)
    for j in range(1,r+1):
        k = len(P)+r-j
        if k==3:
            d = 6 if not 315%n else 18
        elif k==4:
            d = 6 if not 1155%n else 18
        else:
            assert k==5
            d = 30
        if span*d < 2*n*j*G:
            return None
    for p,v in active:
        A = n//v
        ds = proper([row for row in P if row[0]!=p])
        L = sum(ds)
        if (5 if p==3 else 3)*L < A or 2*p*L < A:
            return None
        small_runs = union(ds)
        if small_runs is None or p*v*width(small_runs)>span:
            return None
    return tuple(y for (_,h),(l,_) in zip(runs,runs[1:])
                 if h<a for y in range(h+1,l))


def run(k,K):
    log = Counter()
    deficits = set()
    # The fixed factors and the lower endpoints of the active powers
    # are stored separately. Reconstruct all interval data at every call.
    def node(fix,live,r,fixed_value,fixed_sigma,holes=None):
        log['calls']+=1
        n,s = fixed_value,fixed_sigma
        num,den = s,n
        pmin = max([1]+[p for p,u in fix])+2
        for p,v in live:
            n *= v
            s *= (v*p-1)//(p-1)
            den *= p-1
            num *= p
            pmin = max(pmin,p+2)
        d = 2*n-s
        D = 2*den-num
        if d <= 0:
            if not K and not r and d<0 and (holes is None or -d in holes):
                log['witnesses']+=1
                assert witness(fix+live,-d),(fix,live,-d)
            return
        if not r:
            if D*n > den*K or (not K and D>=0):
                return
            if K and d<=K:
                deficits.add((n,d))
            if not live:
                return
        elif D*n*pmin > den*(2*r*n+K):
            return
        if not K and holes is None:
            holes = certify(fix+live,live,n,s,r)
            if holes is not None:
                log['seeds']+=1
        if holes is not None:
            g = gcd(n,fixed_sigma)
            holes = tuple(x for x in holes if not x%g and
                          (fixed_sigma%2 or not x%2))
            if not holes:
                return
        if r and D>0:
            hi = (den*(2*r*n+K))//(D*n)
            lo = max(pmin,s//d+1)
            if holes is not None and r==1:
                lo = max(pmin,(s-holes[-1]+d-1)//d)
            if lo > hi and (r>1 or K or holes is not None):
                return
        if live:
            p,v = min(live,key=lambda pv:pv[0]*pv[1])
            if not r or D<=0 or (r==1 and hi-lo>12) or (r>1 and p*v*d < 18*n):
                remaining = tuple(pv for pv in live if pv[0]!=p)
                node(fix+((p,v),),remaining,r,fixed_value*v,
                     fixed_sigma*((p*v-1)//(p-1)),holes)
                node(fix,remaining+((p,p*v),),r,fixed_value,fixed_sigma,holes)
                return
        assert r and D>0
        if r==1 and not K and holes is None:
            for q in candidates(pmin,(s-1)//d):
                log['witnesses']+=1
                assert witness(fix+live+((q,q),),s-d*q)
        for q in candidates(lo,hi):
            node(fix,live+((q,q),),r-1,fixed_value,fixed_sigma,holes)
    node((),(),k,1,1)
    print(k,K,sorted(log.items()),sorted(deficits),flush=True)
    return deficits


def example():
    ps = (3,5,17,257,65537,2698867637)
    assert all(all(p%q for q in range(2,isqrt(p)+1)) for p in ps)
    P = tuple((p,p**a) for p,a in zip(ps,(20,14,8,4,2,1)))
    n = prod(v for p,v in P)
    s = prod((p*v-1)//(p-1) for p,v in P)
    assert n>10**57 and s>2*n
    for p,v in P:
        assert s*(v-1)//(p*v-1) < 2*(n//p)
    C = ((3,9),(5,25),(17,17))
    assert certify(C,C,3825,13*31*18,3)==(2,7,11)
    assert s-2*n>=12
    print('primitive',n,s-2*n,flush=True)


if __name__=='__main__':
    assert run(3,17)=={(315,6)}
    assert run(4,17)=={(1155,6)}
    assert run(5,29)==set()
    example()
    for k in range(1,7):
        run(k,0)
