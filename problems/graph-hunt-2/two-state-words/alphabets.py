"""Diagnostic of Section 6. Enumerate every equality pattern of symbols
through length 11. This tests the case split, not the matrix inequalities."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q
from math import comb
if not __debug__:
    raise RuntimeError('Enable assertions')


def patterns(w, symbols, n):
    if len(w) == n:
        yield w
        return
    for a in range(symbols+1):
        yield from patterns(w+bytes([a]), max(symbols, a+1), n)


def complexity(w):
    # A deterministic path is followed by a cycle. Try every path length
    # and cycle size without using the earlier-suffix criterion.
    for j in range(1,len(w)+1):
        for lead in range(j):
            if w[j:] == w[lead:len(w)-j+lead]:
                return j
    return 0


@lru_cache(None)
def J(k):
    return Q((k-1)**(k-1),k**k)


def F(d):
    return Q(8,27) if d == 3 else J((d+1)//2)


def first(w):
    # Paths of length 0 or 1 before a constant, or an alternating pair.
    if len(w) < 3:
        return
    for j in range(2,len(w)):
        if w[:j-1] != w[2:j+1] and w[1:j] != w[2:j+1]:
            return j+1


def classify(h):
    if len(set(h[:3])) == 3:
        assert len(h)==3
        return 4,0
    if len(set(h[:-1])) == 1:
        assert h[-2]!=h[-1]
        return 1,len(h)-1
    if len(set(h[1:-1])) == 1:
        assert h[0]!=h[1] and h[1]!=h[-1] and len(h)>=4
        return 2,len(h)-2
    k = (len(h)-2)//2
    a,b = h[-2],h[-3]
    assert k>0 and a!=b and h[-1]!=b
    assert h[:-1] == bytes([b])*(len(h)%2) + bytes([a,b])*k + bytes([a])
    return 3,k


def single(w, h, d):
    t = w[len(h):]
    assert complexity(t)<=2
    assert d<=len(h)+complexity(t)
    typ,n = classify(h)
    if typ == 1:
        assert any(c not in h for c in t)
        return J(3) if n==2 else J(n)
    if typ == 2:
        if n>=4 or (n==3 and d<=6):
            return J(n)
        rest = bytes([h[0]])+t
        others = [v for v in rest if v!=h[1]]
        assert any(v!=h[-1] for v in others)
        assert n==2 or (n==3 and len(others)>=2)
        return J(n+1)
    if typ == 4:
        if d<=4:
            return J(2)
        assert d==5 and len(set(t))>=2
        assert len(set(w))>=4 or sorted(Counter(w).values())[-2]>=2
        return J(3)
    k,delta = n,len(h)%2
    a,b = h[-2],h[-3]
    others = [v for v in w if v not in (a,b)]
    if len(others)>=2:
        if k>=2 or delta:
            j=max(k,2)
            assert min(w.count(a),w.count(b))>=j
            return J(j+3)
        assert len(set(w))>=4 or sorted(Counter(w).values())[-2]>=2
        return J(3)
    assert len(others)==1
    if h[-1]==a:
        assert h[-2:]==bytes([a,a]) and others[0] in t
        return J(k+2+delta)
    assert h[-1]==others[0]
    if delta or b in t:
        s=k+2 if d==2*k+5 else k+1
        assert min(w.count(a),w.count(b))>=s
        return J(s+1)
    assert t==bytes([a])*len(t)
    return J(k+1) if len(t)<=1 else J(k+2)


def check(w, stats):
    if max(w)<2:
        return
    d = complexity(w)
    assert d>2
    u=w
    heads=[]
    while (end := first(u)) is not None:
        heads.append(u[:end])
        u=u[end:]
    assert heads and complexity(u)<=2
    if len(heads)==1:
        h=heads[0]
        stats['type '+str(classify(h)[0])]+=1
        bound=single(w,h,d)
    else:
        stats['multiple']+=1
        bound=Q(1)
        for h in heads:
            classify(h)
            r=len(h)//2
            bound*=Q(8,27) if r==1 else J(r)
    assert bound<=F(d),(w,d,bound,F(d))


if __name__=='__main__':
    bell=[1]
    stats=Counter()
    for n in range(1,12):
        bell.append(sum(comb(n-1,k)*bell[k] for k in range(n)))
        for count,w in enumerate(patterns(b'',0,n),1):
            check(w,stats)
        assert count==bell[-1]
        print(n,count)
    assert sum(stats.values())==sum(bell[1:])-(2**11-1)
    print('All patterns',sum(bell[1:]))
    print('At least three symbols',sum(stats.values()))
    for k in sorted(stats):
        print(k,stats[k])
