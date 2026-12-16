"""Exact comparison of bounded-exception search and successor-table search."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod


def J(k):
    return F((k-1)**(k-1),k**k)


def complexity(w):
    for j in range(1,len(w)+1):
        if any(w[t:t+len(w)-j]==w[j:] for t in range(j)):
            return j


def orbits(d, count, f=(), starts=()):
    """Enumerate the union of the orbits of the ordered starting points."""
    if not count:
        yield f,starts
        return
    old = len(f)
    for added in range(d-old+1):
        chain = tuple(range(old+1,old+added))
        for target in range(old+added):
            # An empty new path must start directly on an old vertex.
            g = f+chain+(target,) if added else f
            x = old if added else target
            yield from orbits(d,count-1,g,starts+(x,))


@lru_cache(None)
def state_paths(d,L,budget):
    paths = set()
    for r in range(min(L,budget)+1):
        for f,starts in orbits(d,r+1):
            for cuts in combinations(range(L),r):
                indices = iter(starts)
                s = [next(indices)]
                for j in range(L):
                    s.append(next(indices) if j in cuts else f[s[-1]])
                paths.add(tuple(s))
    return paths


def optimize(w,d,fraction=F(1,2)):
    """Return the optimum and a realizing path, or None below the threshold."""
    D = complexity(w)
    if not 0<fraction<=1 or D<=d:
        raise ValueError("Require 0 < fraction <= 1 and D > d.")
    limit = fraction*J((D+d-1)//d)
    budget = 0
    while F(6*(budget+1),4**(budget+1))>=fraction:
        budget += 1
    result = None
    for s in state_paths(d,len(w),budget):
        destinations = {}
        for i,c,j in zip(s,w,s[1:]):
            if destinations.setdefault((i,c),j)!=j:
                break
        else:
            uses = Counter(s[:-1])
            labels = Counter(zip(s,w))
            p = prod(F(n,uses[i])**n for (i,c),n in labels.items())
            if p>=limit and (result is None or p>result[0]):
                result = p,s
    return result


def brute_force(w,d,letters):
    """Try all maps (state,letter) -> state, fixing the initial label to zero."""
    answer = F(0)
    for transition in product(range(d),repeat=d*letters):
        counts = [[0]*letters for i in range(d)]
        state = 0
        for c in w:
            counts[state][c] += 1
            state = transition[state*letters+c]
        numerator = prod(v**v for row in counts for v in row)
        denominator = prod(sum(row)**sum(row) for row in counts)
        answer = max(answer,F(numerator,denominator))
    return answer


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for letters,d,length in [(2,1,8),(2,2,8),(2,3,6),(3,2,5)]:
        total = top = below = 0
        for L in range(d+1,length+1):
            for w in product(range(letters),repeat=L):
                D = complexity(w)
                if D<=d:
                    continue
                k = (D-1)//d+1
                reference = brute_force(w,d,letters)
                assert reference==J(k) or reference<=J(k+1)
                test = optimize(w,d)
                if test is None:
                    assert reference < J(k)/2
                    below += 1
                else:
                    assert test[0]==reference>=J(k)/2
                total += 1
                top += int(reference==J(k))
        print("Alphabet",letters,"states",d,"tested",total,"attain",top,"below half",below)
    print("All rational comparisons passed.")
