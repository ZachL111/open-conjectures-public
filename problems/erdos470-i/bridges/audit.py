"""Independent reconstruction, recomputing rational endpoints from active powers.

Unlike offsets.py, this has no terminal power equation. A ray closes when
its whole interval excludes both signs. The last base need not be prime.
"""
from math import gcd, isqrt
from bisect import bisect_left, bisect_right

if not __debug__:
    raise RuntimeError("Enable assertions")

B = 5000000
odd = [True]*(B//2)
for i in range(1,isqrt(B)//2+1):
    if odd[i]:
        x = 2*i+1
        for k in range(x*x//2, B//2, x):
            odd[k] = False
small = [2*i+1 for i in range(1,B//2) if odd[i]]


def visit(M, S, live, last, left):
    """M, S account for the fixed powers only. Live entries (q,q**e)."""
    global nodes, fixes, largest
    nodes += 1
    n, a, upper, den, weight, selected = M, S, S, 2*M, None, None
    for q, x in live:
        if not weight or q*x < weight:
            weight, selected = q*x, (q,x)
        n *= x
        a *= (x*q-1)//(q-1)
        upper *= q
        den *= q-1
    if not left:
        if a > 2*n+2 or n*(den-upper) > den:
            return
        if not live:
            if abs(S-2*M) == 2:
                found.append((M,S-2*M))
            return
        split = True
    else:
        gap = 2*n-a
        if gap <= 0:
            return
        least = max(last+2, (a-2+gap-1)//gap)
        if (den-upper)*n*least > den*(left*n+1):
            return
        if den > upper:
            greatest = den*(left*n+1)//((den-upper)*n)
            # Refine uncertainty before a very wide prime loop.
            split = live and (weight < 4*greatest or
                                (left == 1 and greatest-least > 5))
        else:
            assert live
            split = True
    if split:
        q,x = selected
        rest = tuple(z for z in live if z != selected)
        sigma = (x*q-1)//(q-1)
        if gcd(sigma,n)==1:
            fixes += 1
            visit(M*x,S*sigma,rest,last,left)
        if not cap or q not in chosen[:3] or x<q**3:
            visit(M,S,rest+((q,q*x),),last,left)
        return
    if left == 1:
        bases = range(least|1,greatest+1,2)
    else:
        assert greatest < B
        bases = small[bisect_left(small,least):bisect_right(small,greatest)]
    largest = max(largest,greatest)
    for q in bases:
        if gcd(q,n)==1 and gcd(q,S)==1:
            chosen.append(q)
            visit(M,S,live+((q,q),),q,left-1)
            chosen.pop()


found = []
chosen = []
cases = [(k,1,False) for k in range(1,7)] + [(7,1,True)]
cases += [(k,3,False) for k in range(7,10)]
for k,start,cap in cases:
    nodes = fixes = largest = 0
    visit(1,1,(),start,k)
    print(k,nodes,fixes,largest,found,flush=True)
assert found == [(3,-2)]
