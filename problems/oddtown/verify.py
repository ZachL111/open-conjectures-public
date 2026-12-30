"""Finite checks for the Oddtown manuscript. Standard library only."""
from itertools import combinations
from math import comb


def edge(x,y):
    return bin(x & y).count('1') & 1


def edges(f):
    return sum(edge(x,y) for x,y in combinations(f,2))


def T(k,m):
    j = m // k
    return j*m - k*comb(j+1,2)


def classification(n):
    p = [x for x in range(1 << n) if edge(x,x)]
    target = {m:set() for m in range(n+1,2*n-3)}
    for f in combinations(p,n-2):
        if edges(f):
            continue
        for w in range(1,1 << n):
            if edge(w,w) or any(edge(x,w) for x in f):
                continue
            for m in target:
                for J in combinations(f,m-n+2):
                    target[m].add(tuple(sorted(f + tuple(x^w for x in J))))
    for f in combinations(p,n):
        if not edges(f):
            for x,y,z in combinations(f,3):
                target[n+1].add(tuple(sorted(f+(x^y^z,))))
    total = 0
    for m in range(n+1,len(p)+1):
        actual = set()
        for f in combinations(p,m):
            total += 1
            e = edges(f)
            assert e >= m-n+2
            if e == m-n+2:
                actual.add(f)
        assert actual == target.get(m,set())
        assert bool(actual) == (m <= 2*n-4)
    print("n=%d checked %d families. Equality counts %s."%
          (n,total,{m:len(target[m]) for m in target}))


def constructions():
    trials = 0
    for R in range(9,34):
        for D in range(1,5):
            B, r, n = 2**(D-1), R+2, R+2*D
            triple = [(15^(1<<j))<<i for i in range(0,r-3,4) for j in range(4)]
            if r%4 == 3:
                triple.append(7<<(r-3))
            p = 4*(r//4)+int(r%4 == 3)
            assert len(triple)==p and edges(triple)==0
            def coset(rep,d):
                return [rep | sum(3*((mask>>j)&1) << (n-2*d+2*j) for j in range(d))
                        for mask in range(1<<d)]
            standard = [coset(1<<j,D) for j in range(R)]
            full = [x for j in range(r) for x in coset(1<<j,D-1)]
            triples = [coset(x,D-1) for x in triple]
            def balanced(cs,m):
                return [cs[i%len(cs)][i//len(cs)] for i in range(m)]
            for t in sorted(set([1,B,2*B,max(B//2,1),(R-2)*B])):
                M = r*B+t
                assert max((n-2*j)*2**j for j in range(D)) < M <= R*2**D
                for f,expected in [(balanced(standard,M),T(R,M)),
                                    (full+balanced(triples,t),r*comb(B,2)+3*B*t+T(p,t))]:
                    assert len(f)==len(set(f))==M
                    assert all(0<x<2**n and edge(x,x) for x in f)
                    assert edges(f) == expected
                    trials += 1
    print("Verified %d explicit families by direct pair counts."%trials)


def symplectic(x,y):
    return (bin(((x>>1)&y ^ (y>>1)&x) & 0x55555555).count("1") & 1)


def check_eigenvectors():
    for d in range(2,7):
        q = 1 << d
        for j in range(1,d//2+1):
            Q = 1 << (2*j)
            b = q//Q
            # A and B are consecutive symplectic summands. The other factor
            # uses the first coordinate of each hyperbolic plane.
            f = {}
            for m in range(b):
                z = sum(((m>>i)&1) << (4*j+2*i) for i in range(d-2*j))
                for x in range(1,Q):
                    f[x|z] = 1
                    f[Q*x|z] = -1
            assert len(f)==2*q-2*b
            for y in range(q*q):
                assert sum(a*(-1)**symplectic(x,y) for x,a in f.items()) == -q*f.get(y,0)
    print("Verified all listed small negative eigenvector constructions for q=4,8,16,32,64.")


def check_intervals():
    def phi(k,x):
        return x+2*T(k,x)
    def small(n,x):
        if x<=n:
            return x
        D=next(i for i in range(n//2) if x <= (n-2*i)*(1<<i))
        R=n-2*D
        assert R>=9
        r=R+2
        B=1<<(D-1)
        t=x-r*B
        p=4*(r//4)+int(r%4==3)
        return min(phi(R,x),r*B*B+6*B*t+phi(p,t))
    total=0
    for d in range(5,16):
        n,q = 2*d+2,1<<d
        endpoints=[2*q-2*(q//4**j) for j in range(1,d//2+1)]+[2*q]
        last=0
        for M in range((6*q+4)//5,2*q+1):
            if M <= endpoints[0]:
                a=endpoints[0]-M
                E=q*a-a*a+2*phi(6,a)
                assert E == 2*phi(6,M)-M*M+q*M
            else:
                j = next(j for j in range(1,len(endpoints)) if M<=endpoints[j])
                m,a=M-endpoints[j-1],endpoints[j]-M
                rem=q*a-a*a+2*(a if endpoints[j]==2*q else phi(4*j+6,a))
                assert m<=3*q//8
                E=min(rem,q*m-m*m+2*small(n,m))
            assert 0<=4*E<q*q
            assert (E==0) == (M in endpoints)
            numerator = E+M*M-(q+2)*M
            assert numerator%4==0 and numerator>=last
            last=numerator
            total+=1
    print("Verified integrality, monotonicity, endpoints, and strict threshold at %d critical sizes."%total)

def verify_ovoid():
    # F_16 defined by z^4+z+1. F_4 is the fixed field under the fourth power.
    def mul(x,y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 16:
                x ^= 19
        return z
    def square(x):
        return mul(x,x)
    def fourth(x):
        return square(square(x))
    little = [x for x in range(16) if fourth(x) == x]
    assert len(little) == 4
    generators = [(1,x,mul(x,fourth(x))) for x in range(16)] + [(0,0,1)]
    lines = [tuple(mul(t,z) for z in X) for X in generators for t in little if t]
    assert len(lines)==len(set(lines))==51
    def pair(X,Y):
        a,x,b = X
        c,y,d = Y
        z = mul(a,d)^mul(b,c)^mul(x,fourth(y))^mul(fourth(x),y)
        assert z in little
        return z ^ square(z)
    for X in lines:
        assert sum((-1)**pair(X,Y) for Y in lines) == -13
    print("Checked the first symplectic factor at Q=4. All 51 row sums are -13.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    classification(5)
    constructions()
    verify_ovoid()
    check_eigenvectors()
    check_intervals()
    print("All checks passed. They supplement the proof and do not establish novelty.")
