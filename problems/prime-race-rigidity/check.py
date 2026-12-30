"""Finite tests of the arithmetic and Gaussian identities. Python 3.10+."""
from itertools import combinations, permutations
from collections import defaultdict
from math import gcd, acos, asin, sqrt, pi
from random import Random
if not __debug__:
    raise SystemExit("Enable assertions.")


def units(q):
    return [x for x in range(1,q) if gcd(q,x)==1]


def triples():
    total = 0
    for q in range(3,71):
        seen = {}
        def inv(a):
            return pow(a,-1,q)
        for x,y in permutations(units(q)[1:],2):
            # Normalize the first coordinate to one.
            sig = tuple(min(r,inv(r)) for r in (x,y,x*inv(y)%q))
            orbit = min((x,y),(inv(x),inv(y)))
            assert seen.setdefault(sig,orbit)==orbit
            assert (len(set(sig))==1)==(pow(x,3,q)==1 and y==inv(x))
            total += 1
    print(f"Normalized triples: {total} signatures and symmetry tests.")
    squares = [x*x%7 for x in units(7)]
    assert [1-squares.count(a) for a in [1,2,3,6]]==[-1,-1,1,1]
    assert pow(2,-1,7)==3*pow(6,-1,7)%7
    print("Modulo 7: same ratio, same mean difference, opposite mean vectors.")


def powers():
    rows = 0
    for q in [128,81,125,49]:
        for v in units(q)[1:]:
            D = gcd(v-1,q)
            for X in [2,3,6,17,q-1]:
                groups = defaultdict(list)
                for y in range(1,X+1):
                    x = v*y%q
                    if x<=X:
                        assert (x-y)%D==0
                        groups[(x-y)//D].append(y)
                assert len(groups)<=1+2*(X//D)
                for ys in groups.values():
                    assert len({y%(q//D) for y in ys})==1
                    assert len(ys)<=1+X*D//q
                vals = {x*y for x in range(1,X+1) for y in range(1,X+1) if (x*y-v)%q==0}
                assert len(vals)<=1+X*X//q
                rows += 1
    print(f"Prime powers: {rows} same- and opposite-orientation counts.")


def product_bound():
    # Enumerate all ordered prime-power factor pairs with each factor <= 1024.
    # A common interval [M/8, 2M] requires weights within a factor of 16.
    from math import log
    size = 1024
    weights = {}
    for prime in range(2, size+1):
        if any(prime % t == 0 for t in range(2, 1+int(sqrt(prime)))):
            continue
        z = prime
        while z <= size:
            weights[z] = log(prime)/z
            z *= prime
    counts = defaultdict(int)
    for x, a in weights.items():
        for y, b in weights.items():
            if max(a,b) <= (16+1e-12)*min(a,b):
                counts[x*y] += 1
    assert max(counts.values()) == 5
    assert counts[64] == 5
    print(f"Selected prime powers: {len(counts)} products, maximum 5 ordered pairs.")


def fibers():
    tests = 0
    rng = Random(752)
    for q,p,k in [(576,2,6),(270,3,3),(500,5,3),(735,7,2),(143,13,1),(128,2,7)]:
        t = q//p**k
        full = [a for a in units(q) if (a-1)%t==0]
        for _ in range(16):
            A = rng.sample(full,rng.randint(3,len(full)))
            parents = []
            S = A
            for j in range(k):
                kids = defaultdict(list)
                for a in S:
                    kids[a % p**(j+1)].append(a)
                child = max(kids.values(),key=len)
                parents.append((len(S)-len(child),j,S))
                S = child
                if len(S)*2<len(A):
                    break
            loss,j,S = max(parents,key=lambda x:x[0])
            assert len(S)*2>=len(A) and 2*k*loss>=len(A)
            hits = 0
            for a,b in combinations(S,2):
                d = q//gcd(a-b,q)
                assert 1<d<=p**(k-j)
                cross = (a-b) % p**(j+1)!=0
                assert cross==(d==p**(k-j))
                hits += 2*cross
            assert hits>=len(S)*loss
            tests += 1
    print(f"Prime-coordinate fibers: {tests} branching and denominator tests.")


def angles():
    rng = Random(2377)
    for _ in range(500):
        a,b,c = (rng.uniform(-.36,.36) for i in range(3))
        assert 1+2*a*b*c-a*a-b*b-c*c>0
        probs = []
        for u,v,w in [(a,b,c),(b,c,a),(c,a,b)]:
            x,y,z = sqrt(2-2*u),sqrt(2-2*v),sqrt(2-2*w)
            angle = acos((x*x+y*y-z*z)/(2*x*y))
            rho = (1-u-v+w)/(x*y)
            middle = .5 - asin(rho)/pi
            assert abs(angle/pi - middle)<2.e-14
            probs.append(middle)
        assert abs(sum(probs)-1)<2.e-14
    print("Gaussian triangle: 1500 angles agree with the normal quadrant formula.")


if __name__ == "__main__":
    triples()
    powers()
    product_bound()
    fibers()
    angles()
    print("PASS. These finite calculations do not establish the asymptotic theorems.")
