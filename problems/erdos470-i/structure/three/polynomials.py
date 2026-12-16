"""Coefficient test for three primes above the deficiency-six cutoff."""
from itertools import combinations, product
from math import gcd
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def linear(f,c):
    # Coefficients in increasing degree. Multiply by y+c.
    return [a+c*b for a,b in zip([0]+f,f+[0])]


def difference(offsets,flags,upper):
    # Return half the excess for the minimum exponents, or the
    # numerator for the geometric ratio test, all in y=m-315.
    a,b=[1],[1]
    for d,free in zip(offsets,flags):
        p=315+d
        if not free:
            a=linear(a,p+1)
            b=linear(b,p)
        elif upper:
            a=linear(a,p)
            b=linear(b,p-1)
        else:
            a=[x+z for x,z in zip(linear(linear(a,p),p+1),a+[0,0])]
            b=linear(linear(b,p),p)
    a=linear(a,312)
    b=linear(b,315)
    assert len(a)==len(b)
    return [x-z for x,z in zip(a,b)]


def check():
    offsets=[d for d in range(-10,25,2) if gcd(d,15)==1]
    print(offsets)
    stats=Counter()
    for triple in combinations(offsets,3):
        for flags in product((0,1),repeat=3):
            f=difference(triple,flags,True)
            if max(f)<=0:
                stats['nonabundant']+=1
            else:
                g=difference(triple,flags,False)
                g[0]-=24*315
                g[1]-=24
                assert min(g)>=0,(triple,flags,g)
                stats['excess']+=1
    print(sorted(stats.items()))


if __name__=='__main__':
    check()
