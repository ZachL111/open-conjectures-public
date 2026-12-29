"""Exact finite checks for prime zeros and projective character bounds."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

def multiply(A, B, m):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)%m,(a*f+b*h)%m,(c*e+d*g)%m,(c*f+d*h)%m)

def project(A, q, m):
    s=pow(next(x for x in A if x%q), -1, m)
    return tuple(v*s%m for v in A)

def det(A):
    a,b,c,d=A
    return a*d-b*c

def formula(q,a):
    return F(q**(2*a)+1, q**(a-1)*(q+1))

def matrices(q,a):
    m=q**a
    for j in range(4):
        for left in product(range(0,m,q), repeat=j):
            for right in product(range(m), repeat=3-j):
                A=left+(1,)+right
                if det(A)%q: yield A

def exact_norm(q,a):
    # Regular trace of a central convolution. No character table is used.
    m=q**a
    G=list(matrices(q,a))
    I=(1,0,0,1)
    C=[g for g in G if (g[0]+g[3])%m==0]
    assert len(G)==q**(3*a-2)*(q*q-1) and len(C)==q**(2*a)
    assert all(project(multiply(g,g,m),q,m)==I for g in C)
    primitive=next(b for b in range(2,q)
                   if len({pow(b,i,q) for i in range(1,q)})==q-1)
    # Any subgroup of conjugations works to compress the convolution.
    gen=[(1,1,0,1),(1,0,1,1),(primitive,0,0,1)]
    moves=[(g,(g[3],-g[1],-g[2],g[0])) for g in gen]
    index={}
    reps=[]
    for g in G:
        if g in index: continue
        j=len(reps)
        reps.append(g)
        index[g]=j
        stack=[g]
        while stack:
            u=stack.pop()
            for B,Bi in moves:
                v=project(multiply(multiply(B,u,m),Bi,m),q,m)
                if v not in index:
                    stack.append(v)
                    index[v]=j
                assert index[v]==j
    rows=[Counter(index[project(multiply(c,g,m),q,m)] for c in C)
          for g in reps]
    def act(v):
        return [sum(v[i]*k for i,k in row.items()) for row in rows]
    # A = sum of left translations by C. Check an annihilator on the
    # identity vector. The right translates span the regular module.
    nodes=sorted({0,len(C),*(len(C)//q**i for i in range(1,max(a,2)+1))})
    assert len(C)%q**max(a,2)==0
    vec=[int(g==I) for g in reps]
    basis=[]
    for t in nodes:
        basis.append(vec)
        vec=[x-t*t*y for x,y in zip(act(act(vec)),vec)]
    assert not any(vec)
    # Interpolate sqrt(z) at squared nodes by Newton differences.
    val=list(map(F,nodes))
    coeff=[]
    for k in range(len(nodes)):
        coeff.append(val[0])
        val=[(v-u)/(nodes[i+k+1]**2-nodes[i]**2)
             for i,(u,v) in enumerate(zip(val,val[1:]))]
    # tr |A| / |G| is its identity diagonal, the Littlewood norm.
    norm=sum(t*v[index[I]] for t,v in zip(coeff,basis))
    assert norm==formula(q,a)
    print(f'q={q:2}, a={a}: order={len(G):6}, trace zeros={len(C):4}, direct norm={norm}')

def valuation(n,q):
    if not n: return 1000  # above every level tested
    v=0
    while n%q==0:
        n//=q
        v+=1
    return v

def power_c(q,a,n):
    v=valuation(n,q)
    return q**(a-1)*((q-1) if v>=a else (-1 if v==a-1 else 0))

def local_checks():
    count=0
    for q in (5,7,11,13,17,19,23,29,31,37):
        p=F(q,q*q-1)
        tab=[(1,1,1),(1,1,F(1,q)),(1,q,F(1,q*q)),(1,q,F(1,q)),
             ((q-3)//2,q+1,F(1,q)),((q-1)//2,q-1,F(1,q))]
        assert sum(n*d*d for n,d,b in tab)==q*(q*q-1)
        assert p*sum(n*d*d*b for n,d,b in tab)==formula(q,1)
        for a in range(1,13):
            if a>=2:
                assert formula(q,a)==formula(q,a-1)/q+q**(a-1)*(q-1)
                size=q**(3*a-2)*(q*q-1)
                assert F(q**(a-2)*(q-1),1)/p==F(size*(q-1),q**(2*a+1))
            for n in [0,-1,1,2]+[q**t for t in range(1,a+2)]:
                v=valuation(n,q)
                x=1 if v>=a else (0 if v<a-1 else
                        (-p/(1-p) if a==1 else -F(1,q-1)))
                W=1+F(power_c(q,1,n),(q-1)*(q*q-1))
                assert x*W==F(q*q,q*q-1)*F(power_c(q,a,n),q**(a-1)*(q-1))
                count+=1
    print(f'Weighted primitive character checks: {count}')

def cayley_checks():
    count=0
    for q in (5,7,11,13):
        for r in (1,2,3):
            m=q**(2*r+1)
            I=(1,0,0,1)
            def mul(A,B): return multiply(A,B,m)
            def plus(A,B,c=1): return tuple((x+c*y)%m for x,y in zip(A,B))
            def inv(A):
                a,b,c,d=A
                return tuple(t*pow(det(A),-1,m)%m for t in (d,-b,-c,a))
            def lift(Y):
                k=q**r*pow(2,-1,m)
                return mul(plus(I,Y,k),inv(plus(I,Y,-k)))
            for D in range(1,q):
                H=(0,D,1,0)
                Y=(1,0,0,m-1)
                Z=mul(Y,H)
                U,V=lift(Y),lift(Z)
                assert mul(mul(H,U),inv(H))==inv(U)
                Uq=I
                for _ in range(q): Uq=mul(Uq,U)
                assert Uq==plus(I,Y,q**(r+1))
                assert mul(mul(U,V),mul(inv(U),inv(V)))==plus(I,H,2*q**(2*r))
                count+=1
    print(f'Odd-level Cayley checks: {count}')

def product_checks():
    p=L=F(1)
    m=phi=1
    for q in range(5,1000):
        if any(q%r==0 for r in range(2,int(q**0.5)+1)): continue
        m*=q
        phi*=q-1
        p*=F(q,q*q-1)
        L*=formula(q,1)
        assert 1<=m*p<=2 and 1<=L/phi<=2
        if q in (5,13,31,97,997):
            print(f'Through {q:3}   m*P={float(m*p):.8f}   L/phi={float(L/phi):.8f}   P*L={float(p*L):.8f}')

def determinant_checks():
    from math import prod, gcd
    def symbol(x,q):
        a=pow(x,(q-1)//2,q)
        return -1 if a==q-1 else a
    # Count the conditional signs, including exact valuation zero.
    count=0
    for q,a in ((5,1),(7,1),(11,1),(13,1),(5,2),(7,2)):
        buckets=Counter()
        for A in matrices(q,a):
            v=min(valuation(A[0]+A[3],q),a)
            buckets[v,symbol(det(A),q)]+=1
        for v in range(a+1):
            plus,minus=buckets[v,1],buckets[v,-1]
            assert plus>0 and minus>0
            target=F(symbol(-1,q),q) if v else -F(symbol(-1,q),q*q-q-1)
            assert F(plus-minus,plus+minus)==target
            count+=1
    print(f'Direct determinant sign averages: {count}')
    qs=(5,7,11,13,17,19)
    divisors=[prod(q for i,q in enumerate(qs) if mask>>i&1)
              for mask in range(1<<len(qs))]
    def eps(p,r):
        return prod(symbol(p,q) for q in qs if r%q==0)
    count=0
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        for shape in product((-1,1),repeat=len(qs)):
            lhs=prod(1+symbol(p,q)*e for q,e in zip(qs,shape))
            rhs=sum(eps(p,r)*prod(e for q,e in zip(qs,shape) if r%q==0)
                    for r in divisors)
            assert lhs==rhs
            count+=1
        lhs=prod(1+F(symbol(-p,q),q) for q in qs)
        assert lhs==sum(F(eps(-p,r),r) for r in divisors)
        for b in divisors:
            if b%p==0: continue
            for r in divisors:
                assert eps(p,b)*eps(p,r)==eps(p,b*r//gcd(b,r)**2)
    print(f'Determinant filter expansions: {count} (plus zero masses and twist products)')

def residue_checks():
    from math import gcd
    count=0
    for p in (11,13,17,19):
        for n in (0,1,-1,2,5,-7,25,-35,49,125,175,343,1225):
            for c in (1,6):
                for v1,v2 in ((1,1),(2,1),(3,2),(1,3)):
                    # Use distinct target units in the two local factors.
                    b,m=1,6
                    targets=[]
                    for q,a,u in ((5,v1,2),(7,v2,3)):
                        power=q**a
                        t=n*u % power
                        lift=(t,-p**11,1,0)
                        assert det(lift)==p**11
                        v=min(a,valuation(n,q))
                        residue=1 if v==a else ((t//q**v)*pow(c*n//q**v,-1,q**(a-v)))%q**(a-v)
                        b+=m*((residue-b)*pow(m,-1,power)%power)
                        m*=power
                        targets.append((power,t))
                    assert gcd(b,m)==1
                    for k in (b,b+m,b+2*m):
                        A=c*k*n
                        assert k%6==1 and A%6==(n%6 if c==1 else 0)
                        assert (A==0)==(n==0)
                        for power,t in targets:
                            assert (A-t)%power==0
                        count+=1
    print(f'Trace congruence and determinant lifts: {count}')

def placement_checks():
    cases=0
    for n in range(1,46):
        for b in range(2,19):
            # Zeros on every b-th site. Test the exact affine
            # shift of the expectation and the interval discrepancy.
            baseline=F(1,23)
            atom=F(-1,7)
            rest=(b*baseline-atom)/(b-1)
            sums=[F(0)]
            for i in range(1,n+1):
                forced=int(i%b==0)
                chosen=atom if forced else rest
                assert chosen==F(b*(1-forced),b-1)*baseline+F(b*forced-1,b-1)*atom
                sums.append(sums[-1]+forced-F(1,b))
            assert max(sums)-min(sums)<1
            cases+=1
    print(f'Interval placement checks: {cases}')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions must be enabled')
    for pair in ((5,1),(7,1),(11,1),(13,1),(5,2),(7,2),(5,3)):
        exact_norm(*pair)
    local_checks()
    cayley_checks()
    product_checks()
    determinant_checks()
    residue_checks()
    placement_checks()
    print('All finite checks passed.')

