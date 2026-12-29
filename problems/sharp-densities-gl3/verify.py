"""Finite checks for Sharp densities in strong multiplicity one for GL(3).

Run with Python 3.10+ without -O. No external packages or network.
The analytic estimates, automorphic inputs and compact group assertions
remain written arguments. This only checks finite identities and examples.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product, permutations
from math import isqrt

if not __debug__:
    raise SystemExit("Run without -O so that assertions are checked.")

# Q(omega), omega^2 + omega + 1 = 0. Entries are integer pairs.
zero, one = (0, 0), (1, 0)
def add(x,y): return x[0]+y[0], x[1]+y[1]
def neg(x): return -x[0], -x[1]
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d, a*d+b*c-b*d
def conj(x): return x[0]-x[1], -x[1]
def norm(x): return mul(x,conj(x))[0]
def total(xs):
    s=zero
    for x in xs: s=add(s,x)
    return s

H = list(product(range(3),repeat=3))
Z = {(0,0,k) for k in range(3)}
def group(x,y):
    a,b,c=x
    d,e,f=y
    return (a+d)%3,(b+e)%3,(c+f+b*d)%3
def rep(x):
    a,b,c=x
    return tuple(tuple((one,(0,1),(-1,-1))[(c+b*j)%3]
                       if i==(j+a)%3 else zero for j in range(3))
                 for i in range(3))
def mm(A,B):
    return tuple(tuple(total(mul(A[i][k],B[k][j]) for k in range(3))
                       for j in range(3)) for i in range(3))
def tr(A): return total(A[i][i] for i in range(3))
def op(A,f): return tuple(tuple(f(x) for x in row) for row in A)
def polynomial(A):
    # Direct Leibniz expansion of det(I-T*A).
    out=[zero]*4
    for perm in permutations(range(3)):
        parity=sum(perm[i]>perm[j] for i,j in combinations(range(3),2))%2
        coeff=[neg(one) if parity else one]
        for i,j in enumerate(perm):
            r=[zero]*(len(coeff)+1)
            for k,z in enumerate(coeff):
                if i==j: r[k]=add(r[k],z)
                r[k+1]=add(r[k+1],neg(mul(z,A[i][j])))
            coeff=r
        out=[add(x,y) for x,y in zip(out,coeff)]
    return tuple(out)

V={g:rep(g) for g in H}
assert len(set(V.values()))==27
assert {g for g in H if all(group(g,h)==group(h,g) for h in H)}==Z
for g,h in product(H,repeat=2):
    assert mm(V[g],V[h])==V[group(g,h)]
for g in H:
    assert group(g,group(g,g))==(0,0,0)
    assert polynomial(V[g])==(one,neg(tr(V[g])),conj(tr(V[g])),neg(one))
    assert (tr(V[g])==zero)==(g not in Z)
print("H: 729 products, 27 distinct matrices, center of order 3, determinant 1.")

def compare(label,pairs,expect):
    N=len(pairs)
    a=[tr(A) for A,B in pairs]
    b=[tr(B) for A,B in pairs]
    assert sum(map(norm,a))==sum(map(norm,b))==N
    assert total(mul(x,conj(y)) for x,y in zip(a,b))==zero
    d=[norm(add(x,neg(y))) for x,y in zip(a,b)]
    assert sum(d)==2*N
    p=[(polynomial(A),polynomial(B)) for A,B in pairs]
    stats=(sum(v!=0 for v in d),sum(P!=Q_ for P,Q_ in p),
           sum(P[-1]!=Q_[-1] for P,Q_ in p))
    assert stats==expect
    print(f"{label}: n={N}, trace/factor/determinant mismatches {stats}, "
          f"densities {tuple(str(Q(y,N)) for y in stats)}.")
    print(f"  Squared trace distances: {dict(sorted(Counter(d).items()))}.")
compare("V versus quadratic twist",
        [(A,op(A,neg) if j else A) for A in V.values() for j in (0,1)],
        (3,27,27))
compare("V versus conjugate",[(A,op(A,conj)) for A in V.values()],(2,2,0))

# Traces of triples of 24th roots are represented in Z[x]/(x^8-x^4+1).
# Thus even the tests involving the grid use exact algebraic arithmetic.
M=24
def reduce24(exponents):
    a=[0]*M
    for i in exponents: a[i%M]+=1
    for i in range(M-1,7,-1):
        a[i-4]+=a[i]
        a[i-8]-=a[i]
    return tuple(a[:8])
def adjoint(t):
    r=Counter((x-y)%M for x,y in product(t,t))
    r[0]-=1
    return +r
def splits(c,u):
    # Perfect matching whose pairs differ by u modulo M.
    if not c:return True
    a=min(c)
    rem=c-Counter([a])
    return any(rem[b] and splits(rem-Counter([b]),u)
               for b in {(a+u)%M,(a-u)%M})
triples=list(combinations_with_replacement(range(M),3))
even=paired=0
for t in triples:
    c=adjoint(t)
    if splits(c,0):
        even+=1
        assert len(set(t))<3 or any((i-j)%M==12 for i,j in combinations(t,2))
    for u in range(1,M//2+1):
        if splits(c,u):
            paired+=1
            assert c[u] or c[M-u]
assert (even,paired)==(600,6368)
print(f"Pairing: {len(triples)} triples, {even} equal-pair and {paired} "
      "nontrivial paired cases, including multiplicities.")
T=[t for t in triples if sum(t)%M==0]
assert len({reduce24(t) for t in T})==len(T)
maxima=0
for a,b in combinations(T,2):
    # At each extreme pair the squared trace distance is exactly 27.
    coeff=[0]*M
    for i,x in enumerate(a+b):
        for j,y in enumerate(a+b):
            coeff[(x-y)%M]+=1 if (i<3)==(j<3) else -1
    for i in range(M-1,7,-1):
        coeff[i-4]+=coeff[i]
        coeff[i-8]-=coeff[i]
    # Evaluate the real part with rational enclosures. For k=0,...,7,
    # cos(k*pi/12) uses only sqrt(2), sqrt(3) and sqrt(6).
    L=10**12
    s2,s3,s6=[isqrt(k*L*L) for k in (2,3,6)]
    tab=[4*L,s6+s2,2*s3,2*s2,2*L,s6-s2,0,s2-s6]
    val=sum(c*x for c,x in zip(coeff[:8],tab))
    err=2*sum(abs(c) for c in coeff[:8])
    if coeff[:8]==[27]+[0]*7:
        maxima+=1
        assert len(set(a))==len(set(b))==1
    else:
        assert val+err<27*4*L
assert (len(T),maxima)==(109,3)
print(f"SU(3) grid: {len(T)} unordered triples, three extremal pairs, "
      "maximum squared distance 27.")
assert Q(2,3)<(1-2*Q(2,27))**2
assert Q(398,100)>(1+Q(99,100))**2
assert Q(99,100)**2>Q(98,100)
assert Q(2,100)*(9-Q(98,100))<Q(18,100)
print("Rational comparisons for c_3 and the short-arc inequality passed.")
# Independently count orders in GL(3,2) using the action on binary vectors.
# The assignment of character values is from the character table. We do
# not check the existence of Artin lifts or the character table itself.
def action(a,b,c):
    return tuple((a if v&1 else 0) ^ (b if v&2 else 0) ^ (c if v&4 else 0)
                 for v in range(8))
elements={action(*t) for t in product(range(1,8),repeat=3)}
elements={g for g in elements if len(set(g))==8}
def order(g):
    h=tuple(range(8))
    for n in range(1,169):
        h=tuple(g[i] for i in h)
        if h==tuple(range(8)): return n
    raise AssertionError("Order missing")
counts=Counter(order(g) for g in elements)
assert len(elements)==168 and counts=={1:1,2:21,3:56,4:42,7:48}
sq={1:9,2:1,3:0,4:1,7:2}
assert sum(counts[k]*sq[k] for k in counts)==168
assert sum(counts[k]*sq[k]**2 for k in counts)==336
assert Q(counts[7],168)==Q(2,7)
print("GL(3,2) order counts:",dict(sorted(counts.items())))
print("Given the character values, the fourth moment is 2 and 48/168=2/7.")
# All 12 irreducible degree-three representations of H x C6.
# Each of the two nontrivial central characters on H gives a degree-3
# irreducible, and twisting by each C6 character gives the full list.
# Direct polynomial comparison is independent of the index/ratio tests.
def powers(z,k):
    v=one
    for _ in range(k):
        v=mul(v,z)
    return v
def scalar(A):
    z=A[0][0]
    if all(A[i][j]==(z if i==j else zero)
           for i,j in product(range(3),repeat=2)):
        return z
def twist(A,u): return op(A,lambda z:mul(z,u))
roots=[powers((1,1),i) for i in range(6)]
assert len(set(roots))==6 and powers(roots[1],6)==one
reps={}
for e,k in product((1,-1),range(6)):
    mats=[twist(A if e==1 else op(A,conj),roots[(k*j)%6])
          for A in V.values() for j in range(6)]
    reps[e,k]=[(tr(A),polynomial(A),scalar(A)) for A in mats]
outcomes=Counter()
for (e,k),(f,l) in combinations(reps,2):
    zipped=list(zip(reps[e,k],reps[f,l]))
    size=len(zipped)
    assert total(mul(a,conj(b)) for (a,_,_),(b,_,_) in zipped)==zero
    common=[mul(y,conj(x)) for (_,_,x),(_,_,y) in zipped
            if x is not None and y is not None]
    index=Q(size,len(common))
    order_ratio=len(set(common))
    td=Q(sum(a!=b for (a,_,_),(b,_,_) in zipped),size)
    fd=Q(sum(p!=q for (_,p,_),(_,q,_) in zipped),size)
    same_det=all(p[-1]==q[-1] for (_,p,_),(_,q,_) in zipped)
    assert td>=Q(1,18) and fd>=Q(2,27)
    assert (td==Q(1,18))==(index==9 and order_ratio==2)
    assert (fd==Q(2,27))==(index==9 and same_det)
    assert (td==Q(1,18))==(e==f and (k-l)%6==3)
    cubic=e==f and (k-l)%6 in (2,4)
    # A common twist of exponent m should give opposite exponents mod 6
    # and both determinants one.
    dual=e!=f and any((k+l+2*m)%6==0 and (k+m)%2==0 for m in range(6))
    assert (fd==Q(2,27))==(cubic or dual)
    outcomes['quadratic' if td==Q(1,18) else 'cubic' if cubic else
             'dual' if dual else 'neither']+=1
assert outcomes=={'quadratic':6,'cubic':12,'dual':18,'neither':30}
print("H x C6: 66 distinct pairs, endpoint counts",dict(sorted(outcomes.items())))

# Negative control 1. The two independent copies of H on H x H have
# equal determinants and joint projective order 81.
P=[polynomial(A) for A in V.values()]
assert Q(sum(p!=q for p,q in product(P,repeat=2)),27**2)>Q(2,27)
assert Q(27**2,len(Z)**2)==81
# Negative control 2. Pull V back to {(g,j) in H x C9 : g[0]=j mod 3}.
# Twist it by exp(2*pi*i*j/9). The common scalar subgroup has index
# nine and the ratio there has order three. But the determinant ratio
# exp(2*pi*i*j/3) is nontrivial, forcing many unequal full factors.
fiber=[(g,j) for g in H for j in range(9) if g[0]==j%3]
scalars=[j for g,j in fiber if scalar(V[g]) is not None]
assert len(fiber)==81 and len(scalars)==9 and set(scalars)=={0,3,6}
assert Q(sum(j%3!=0 for g,j in fiber),len(fiber))==Q(2,3)
print("Negative controls: independent copies and order-nine twist passed.")
print("All finite checks passed.")
