"""Interval comparisons for the Wang-Jahanbani conjecture. Python 3.9+."""
from collections import Counter
from functools import lru_cache
from math import isqrt

S = 10**16


@lru_cache(None)
def edge(d, k):
    """Lower endpoint in units of 1/S. The upper endpoint is one unit more."""
    return isqrt((d**4 + k**4)*S**2)//(d*k)


def score(g):
    return sum(edge(len(row), len(g[v])) for u, row in enumerate(g)
               for v in row if u < v)


def graph(t):
    g = []
    def grow(t):
        u = len(g)
        g.append([])
        for child in t:
            v = grow(child)
            g[u].append(v)
            g[v].append(u)
        return u
    grow(t)
    return g


def path(k):
    assert k >= 1
    t = ()
    for _ in range(1, k):
        t = (t,)
    return t


def spider(n, d):
    a, b = divmod(n-1, d)
    return tuple(path(a + (i < b)) for i in range(d))


def witness(n, d, j):
    """j forked branches at a hub with d branches. Extend a terminal path."""
    pad = n-1-2*d-3*j
    assert 1 <= j <= d and pad >= 0
    p = path(2)
    return ((p, path(2+pad)),) + ((p,p),)*(j-1) + (p,)*(d-j)


def smaller(g, h):
    """True iff q < h/S. Child labels exceed parent labels.
    A positive pivot a/b represents S times a Schur complement diagonal.
    A failed pivot implies the full matrix is not positive definite.
    """
    piv = {}
    for u in reversed(range(len(g))):
        a, b = h-S*len(g[u]), 1
        for v in g[u]:
            if v > u:
                x, y = piv[v]
                a, b = a*x-S*S*b*y, b*x
        if a <= 0:
            return False
        piv[u] = a, b
    return True


def bounds(g):
    lo = 0
    hi = (1+2*max(map(len,g)))*S
    while hi-lo > 1:
        mid = (hi+lo)//2
        if smaller(g, mid):
            hi = mid
        else:
            lo = mid
    index = score(g)
    return lo*S//(index+len(g)-1), hi*S//index+1


# Multisets of rooted subtrees, adapted from ../triplet-sombor/check.py.
@lru_cache(None)
def rooted(n):
    return tuple(groups(n-1,n-1))


def groups(size, cap):
    choices = [(k, t) for k in range(1, cap+1) for t in rooted(k)]
    def extend(left, start):
        if not left:
            yield ()
            return
        for i in range(start,len(choices)):
            k,t = choices[i]
            if k > left:
                break
            for tail in extend(left-k,i):
                yield (t,)+tail
    yield from extend(size,0)


def canonical(g, u=0, p=-1):
    return tuple(sorted(canonical(g,v,u) for v in g[u] if v != p))


def extremum(n):
    # Optimize first among balanced spiders, including the path.
    candidates = [(bounds(graph(spider(n,d))),d) for d in range(2,n)]
    (lo, hi), d = max(candidates)
    assert all(up < lo for (_, up), k in candidates if k != d)
    champion = graph(spider(n,d))
    forms = {canonical(champion,u) for u in range(n)}
    count = hits = 0
    failures = []
    for t in groups(n-1,n//2):
        count += 1
        g = graph(t)
        if canonical(g) in forms:
            hits += 1
            continue
        if not smaller(g, lo*score(g)//S):
            lb, ub = bounds(g)
            assert lb > hi
            failures.append((lb, t))
    assert hits
    return d, count, hits, failures


def family(n):
    if n <= 16:
        p = path(2)
        return ((p,p),) + (path(3),)*(n-14) + (p,)*(18-n)
    if n <= 100:
        d = next(d for d,h in enumerate((25,37,50,64,79,97,100),6) if n<=h)
        return witness(n,d,min(d,(n-1-2*d)//3))
    d = isqrt(4*(n-1))
    return witness(n,d,d)


def compare_spiders(n):
    g = graph(family(n))
    assert len(g) == n and sum(len(row)>2 for row in g)>=2
    lo, hi = bounds(g)
    for d in range(2,n):
        b = graph(spider(n,d))
        assert smaller(b,lo*score(b)//S)
    return lo, hi


def normalized(terms):
    """For degrees <= 12, remove the common sqrt(2) per edge and
    group by degree pairs. Bracket each excess by integer intervals."""
    terms = Counter(terms)
    terms = {tuple(sorted(k)):v for k,v in terms.items() if k[0] != k[1] and v}
    lo = sum((edge(d,k)-edge(1,1)-1)*v for (d,k),v in terms.items())
    return lo,lo+2*sum(terms.values()),terms


def branch_checks():
    cap = 12
    table = {1: normalized({})}
    size = {1: 1}
    for d in range(2,cap+1):
        values = []
        for k in range(1,d):
            terms = Counter({key:(k-1)*v for key,v in table[k][2].items()})
            terms[k,d] += 1
            values.append((normalized(terms),k))
        best,k = min(values, key=lambda t:t[0][0])
        assert all(op[0]>best[1] for op,j in values if j!=k)
        table[d],size[d] = best,1+(k-1)*size[k]
    count = hits = 0
    for n in range(3,cap+2):
        for t in groups(n-1,n//2):
            g = graph(t)
            d = max(map(len,g))
            actual = normalized(tuple(sorted((len(row),len(g[v]))))
                                for u,row in enumerate(g) for v in row if u<v)
            target = normalized({key:d*v for key,v in table[d][2].items()})
            count += 1
            if actual[2] == target[2]:
                hits += 1
                assert n >= 1+d*size[d]
            else:
                assert actual[0] > target[1]
    print("excess bound through 13 vertices:",count,"rooted cases,",hits,"equalities")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("n best_spider_degree centroid_rooted_cases champion_hits superior_cases")
    for n in range(3,16):
        d,count,hits,failures = extremum(n)
        assert d == 2+(n>=7)+(n>=9)+(n>=13)
        assert len(failures) == int(n==15)
        if failures:
            assert canonical(graph(failures[0][1])) == canonical(graph(family(15)))
        print(n,d,count,hits,len(failures))
    print("ratio at n=15 in units of 1/S with S =",S)
    print("witness",bounds(graph(family(15))))
    print("spider",bounds(graph(spider(15,5))))
    for n in range(15,102):
        compare_spiders(n)
    print("witness beats all balanced spiders and paths for 15 <= n <= 101")
    g = graph(family(101))
    assert score(g)+100 < 282*S
    print("order 101 index below 282")
    branch_checks()
