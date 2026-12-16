"""Exact certificate for the empirical recurrences in OEIS A183304–6.
All code local. The coefficient data below specify the claims under test.
"""
from collections import Counter
from itertools import product

# First n of validity, then coefficients in order a(n-1),...,a(n-d).
CLAIMS = {
    3: (4, (2,0,1)),
    4: (16, (5,-6,1,1,-9,4,1,28,-16,-3,2,-6,2,-1)),
    5: (32, (9,-26,24,47,-157,-43,641,-643,-952,3460,-2021,-2111,2715,
             -1249,-4657,-1514,1961,-1230,6713,8832,10212,1971,-6552,
             -2819,-2898,-973,302,433,286)),
}


def profile(w):
    # Horizontal equality flags h determine a row up to complementation.
    # The other component records which columns forbid equality below.
    starts = Counter()
    deg = [1] + [2]*(w-2) + [1]
    def loads(h):
        return [x+y for x,y in zip((0,)+h,h+(0,))]
    single = 0
    for h in product(range(2), repeat=w-1):
        a = loads(h)
        single += all(2*x <= d for x,d in zip(a,deg))
        if max(a) <= 1:
            starts[h,tuple(a)] += 1
    states = list(starts)
    seen = set(states)
    edges, ends = {}, {}
    for s in states:
        h, forbidden = s
        edges[s], ends[s] = Counter(), 0
        for v in product(*(range(2-x) for x in forbidden)):
            g = tuple(x^y^z for x,y,z in zip(h,v,v[1:]))
            b = [x+y for x,y in zip(loads(g),v)]
            ends[s] += max(b) <= 1
            if all(x <= d for x,d in zip(b,deg)):
                t = g, tuple(int(x==d) for x,d in zip(b,deg))
                edges[s][t] += 1
                if t not in seen:
                    states.append(t)
                    seen.add(t)
    return single, starts, states, edges, ends


def count(w):
    single, starts, states, edges, ends = profile(w)
    begin, coeff = CLAIMS[w]
    # All residuals with indices >= len(coeff)+2 have a common matrix.
    base = max(begin, len(coeff)+2)
    a = [0,single]
    v = starts
    for _ in range(2, base+len(states)):
        a.append(sum(v[s]*ends[s] for s in states))
        nxt = Counter()
        for s in states:
            for t,k in edges[s].items():
                nxt[t] += v[s]*k
        v = nxt
    for i in range(begin,len(a)):
        diff = a[i] - sum(k*a[i-j] for j,k in enumerate(coeff,1))
        if diff:
            raise ArithmeticError((w,i,diff))
    print('width', w, 'states', len(states), 'residuals', begin, 'to', len(a)-1,
          'zero. First terms', a[1:8])
    return a

if __name__ == '__main__':
    for width in CLAIMS:
        count(width)
