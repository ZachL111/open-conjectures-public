"""Finite checks for Exact local traces and prime zeros. Python 3.10+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from decimal import Decimal as R, getcontext

getcontext().prec = 48
TOL = R('1e-37')

def leg(a,q):
    t=pow(a,(q-1)//2,q)
    return t if t<2 else -1

def Jnum(b,q):
    return q*q+q*leg(b,q)-(b%q==0)

def count(q,a,b):
    if a==0: return 1
    if a==1: return q*q+q*leg(b,q)
    return q**(2*a-2)*Jnum(b,q)+(q**3*count(q,a-2,b//(q*q)) if b%(q*q)==0 else 0)

def depth_count(q,a,b,r):
    if b%q**min(2*r,a): return 0
    if 2*r<a:
        return q**(2*a-r-2)*Jnum(b//q**(2*r),q)
    return q**(3*(a-r))-(q**(3*(a-r-1)) if r<a else 0)

def matrix_counts():
    triples=tests=cosets=0
    for q,a in ((5,1),(5,2),(5,3),(7,2),(11,2),(13,1)):
        m=q**a
        dep=[max(r for r in range(a+1) if x%q**r==0) for x in range(m)]
        counts=[[0]*(a+1) for _ in range(m)]
        for x in range(m):
            t=x*x
            for y in range(m):
                v=min(dep[x],dep[y])
                for z in range(m):
                    counts[(t+y*z)%m][min(v,dep[z])]+=1
        triples+=m**3
        for b,row in enumerate(counts):
            assert row==[depth_count(q,a,b,r) for r in range(a+1)]
            assert sum(row)==count(q,a,b)
            tests+=len(row)
        for D in range(1,m):
            if D%q==0: continue
            total=0
            for t in range(m):
                b=(t*t*pow(4,-1,m)-D)%m
                total+=sum(counts[b])
                if t%q==0:
                    assert sum(counts[b])==q**(2*a-1)*(q+leg(-D,q))
            assert total==q**(3*a-2)*(q*q-1)
            cosets+=1
    print('Enumerated traceless triples:',triples)
    print('Depth counts and determinant cosets:',tests,cosets)

def class_checks():
    # Enumerate the determinant cosets of GL2(F_q) directly. Compare
    # Steinberg means and the action of the nontrivial center element -I.
    checked=0
    for q in (5,7,11,13):
        freq=Counter()
        st=Counter()
        odd=Counter()
        for a,b,c,d in product(range(q),repeat=4):
            D=(a*d-b*c)%q
            if not D: continue
            t=(a+d)%q
            fixed=sum((a*x+b-x*(c*x+d))%q==0 for x in range(q))+(c==0)
            freq[D,t]+=1
            st[D,t]+=fixed-1
            # Trace of the action on functions on nonzero vectors
            # with f(-v)=-f(v), via the odd eigenspace projector.
            def vectors(e):
                if b==c==0 and a==d==e%q: return q*q-1
                return q-1 if ((a-e)*(d-e)-b*c)%q==0 else 0
            odd[D,t]+=F(vectors(1)-vectors(-1),2)
        for (D,t),n in freq.items():
            delta=(t*t-4*D)%q
            assert n==q*q+q*leg(delta,q)
            assert st[D,t]==Jnum(delta,q)*leg(delta,q)+q*(delta==0)
            assert odd[D,t]==-odd[D,(-t)%q]
            checked+=1
    print('Finite trace fibres with character tests:',checked)

def projections(q,a,m,D):
    N=q**a
    units=[x for x in range(N) if x%q]
    counts={x:count(q,a,(m*m*x*x*pow(4,-1,N)-D)%N) for x in units}
    mean=R(sum(counts.values()))/len(units)
    G={x:(R(counts[x])/mean).sqrt() for x in units}
    layers=[]
    prev={x:R(0) for x in units}
    for j in range(a+1):
        vals=defaultdict(lambda:R(0))
        mult=Counter()
        for x in units:
            t=x%q**j
            vals[t]+=G[x]
            mult[t]+=1
        nxt={x:vals[x%q**j]/mult[x%q**j] for x in units}
        diff={x:nxt[x]-prev[x] for x in units}
        layers.append(diff)
        for old in layers[:-1]:
            assert abs(sum(old[x]*diff[x] for x in units))<TOL
        assert sum(v*v for v in diff.values())*q**(2*j) <= 16*len(units)
        prev=nxt
    assert max(abs(G[x]-sum(z[x] for z in layers)) for x in units)<TOL
    return layers

def projection_checks():
    cases=0
    for q,a in ((5,5),(7,4),(11,3),(13,3)):
        for D in (1,2,3,17**11):
            for m in (1,2,q):
                projections(q,a,m,D)
                cases+=1
    print('Orthogonal finite conductor decompositions:',cases)

def prime_weights():
    # Finite versions of the square-root construction on U(25) x U(49).
    p,m,M=17,6,3
    D=p**11
    q1,q2=5,7
    f,g=(projections(q,2,m,D) for q in (q1,q2))
    sites=list(product(f[0],g[0]))
    terms={(q1**i)*(q2**j):[a[u]*b[v] for u,v in sites]
           for i,a in enumerate(f) for j,b in enumerate(g)}
    def trunc(L):
        return [sum(term[i] for e,term in terms.items() if e<=L)
                for i in range(len(sites))]
    G=trunc(1225)
    assert abs(sum(v*v for v in G)/len(sites)-1)<TOL
    for L in (1,5,7,25,35,49,175,245,1225):
        P=trunc(L)
        tail=sum((x-y)**2 for x,y in zip(G,P))/len(P)
        assert abs(sum(t*t for t in P)/len(P)+tail-1)<TOL
        diff=sum(abs(x*x-y*y) for x,y in zip(G,P))/len(P)
        assert diff <= 2*tail.sqrt()+TOL
    weights={s:t*t for s,t in zip(sites,trunc(35))}
    # This example checks the positive weights and exact lifts.
    # It cannot verify the GRH estimate for long sums.
    primes=[h for h in range(10001,20001) if h%M==1
            and all(h%k for k in range(2,isqrt(h)+1))]
    mass=[R(k).ln()*weights[k%25,k%49] for k in primes]
    den=sum(mass)
    assert den>0 and min(mass)>=0
    assert abs(sum(w/den for w in mass)-1)<TOL
    checks=0
    for k in primes:
        t=m*k
        assert t%M==m%M and abs(t)**2<=4*D
        for q in (5,7,11,13,k):
            mod=q**4
            B=t*t//4-D
            for r in (0,1,2):
                if B%q**(2*r): continue
                a,d=t//2,t//2
                b,c=B//q**r,q**r
                assert (a*d-b*c-D)%mod==0 and (a+d-t)%mod==0
                checks+=1
    print('Positive truncations tested:',9)
    print('Prime multiplier sites:',len(primes))
    print('Exact local representative checks:',checks)

if __name__=='__main__':
    if not __debug__: raise SystemExit('Python assertions must be enabled')
    matrix_counts()
    class_checks()
    projection_checks()
    prime_weights()
    print('All finite checks passed.')
