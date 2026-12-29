"""Exact finite checks for Tate classes on Hilbert schemes of K3 surfaces.
Run python3 verify.py with SymPy. No external data or network access.
Run sh verify.sh to regenerate counts.txt in a temporary directory from
the sextic. Reference values are from Elsenhans--Jahnel, Example 1.6.
"""
from itertools import product, combinations_with_replacement
from math import isqrt, comb
from fractions import Fraction
from pathlib import Path
from sympy import Poly, symbols, groebner

if not __debug__:
    raise SystemExit("Run without -O to keep the assertions enabled.")

x,y,z,Z,t=symbols('x y z Z t')
f=(x**5*y+x**4*y**2+2*x**3*y**3+x**2*y**4+x*y**5+4*y**6
   +2*x**5*z+2*x**4*z**2+4*x**3*z**3+2*x*z**5+4*z**6)
h=x*y*(2*x+y)
g0=(x*x+y*y)*Z**3+x**5+y**5+7*Z**5
g1=(-Z**5+2*Z**4*x-2*Z**4*y-Z**2*x**3+2*Z*x**4-Z*x**3*y
    +2*x**5-2*x**4*y-2*x**3*y**2-2*y**5)
g=50*g0-49*g1
F=h*h+Z*g
assert Poly(F-f.subs(z,Z+2*y),x,y,Z,modulus=5).is_zero
assert all(int(c)%49==0 for c in Poly(g-g0,x,y,Z).coeffs())
# Work over algebraic closures using ideal membership in all charts.
for coord in (x,y,Z):
    a,b=[v for v in (x,y,Z) if v!=coord]
    u=F.subs(coord,1)
    assert list(groebner([u,u.diff(a),u.diff(b)],a,b,modulus=5))==[1]
print("At 5: same sextic up to z=Z+2y, all three chart singular ideals are (1).")
u=F.subs(Z,1)
assert list(groebner([u,u.diff(x),u.diff(y)],x,y,modulus=7))==[x,y]
assert int(u.subs({x:0,y:0}))%49==7
assert Poly(u-x**2-y**2-x**5-y**5-h*h,x,y,modulus=7).is_zero
for coord,other in [(x,y),(y,x)]:
    cuts=[v.subs({coord:1,Z:0}) for v in (F,F.diff(x),F.diff(y),F.diff(Z))]
    assert list(groebner(cuts,other,modulus=7))==[1]
print("At 7: affine singular ideal (x,y), none at infinity, constant 7 mod 49.")
# X^20 + c1 X^19 + ... + c20, with two algebraic eigenvalues 5 removed.
c=[1,-5,-25,250,-250,-1875,12500,-31250,-156250,390625,5859375,
   9765625,-97656250,-488281250,4882812500,-18310546875,-61035156250,
   1525878906250,-3814697265625,-19073486328125,95367431640625]
lines=Path(__file__).with_name("counts.txt").read_text().splitlines()
assert len(lines)==11
traces=[]
for a,line in enumerate(lines[1:],1):
    j,Q,aff,inf,points,trace=map(int,line.split())
    assert (j,Q)==(a,5**a)
    assert points==Q*Q+Q+1+aff+inf==Q*Q+1+trace
    traces.append(trace)
assert traces==[15,125,0,1625,-6250,-6250,-203125,1265625,7031250,42968750]
powers=[None]+[a-2*5**j for j,a in enumerate(traces,1)]
derived=[1]
for i in range(1,11):
    v=-sum(derived[j]*powers[i-j] for j in range(i))
    assert v%i==0
    derived.append(v//i)
assert derived[10]!=0
derived.extend([25**i*derived[10-i] for i in range(1,11)])
assert derived==c and -derived[1]==5
print("At 5: recovered the polynomial from all ten counts. Normalized trace 1.")

# Irreducibility over F_103 suffices for the revised proof.
p=103
P=Poly.from_list(c,t,modulus=p)
var=Poly(t,t,modulus=p)
one=Poly(1,t,modulus=p)
def xpow(n):
    v,b=one,var
    while n:
        if n%2: v=v*b%P
        n//=2
        b=b*b%P
    return v
assert xpow(p**20)==var
for i in [4,10]:
    assert P.gcd(xpow(p**i)-var)==one
print("P irreducible mod 103.")
# Retain the root-ratio check as a cross-check of the first draft only.
q=61787838410341
assert q%2==1 and all(q%j for j in range(3,isqrt(q)+1,2))
assert pow(p,20,q)==1 and pow(p,4,q)!=1 and pow(p,10,q)!=1
w=xpow((p**20-1)//q)
assert w!=one and q-1>20*19 and int(w.nth(0))%p==72
print("Original proof cross-check: q prime, ord_q(103)=20.")
print("t^((103^20-1)/q) mod (103,P) in increasing degree:")
print([int(w.nth(i))%p for i in range(20)])

from collections import Counter
from functools import lru_cache
def tri(a): return a*(a+1)//2
def comp(d,k):
    if k==1:
        yield (d,)
    else:
        for v in range(d+1):
            for w in comp(d-v,k-1):
                yield (v,)+w

def mincost(d,ns,eps):
    if sum(eps)%2==0: return None
    best=None
    for aa in comp(d,len(ns)):
        b=[tri(a)+(a%2!=e) for a,e in zip(aa,eps)]
        if all(bi<=n for bi,n in zip(b,ns)):
            best=sum(b) if best is None else min(best,sum(b))
    return best

def middle(d,ns,eps):
    L=[(isqrt(1+8*n)-1)//2 for n in ns]
    return (sum(eps)%2==1 and
        sum(a-(tri(a)==n and a%2!=e) for a,n,e in zip(L,ns,eps))>=d)

def unrestricted(d,k,s):
    t,u=divmod(d,k)
    odd=u if t%2==0 else k-u
    return s if s>d else k*tri(t)+u*(t+1)+abs(s-odd)//2

# Use the three torus weights -1,0,1 of the vector of SO(3).
# A character has trivial multiplicity coeff[0] - coeff[1].
# Track the transcendental degree parity in each factor BEFORE multiplying.
@lru_cache(None)
def modes(n,e):
    poly=Counter({(0,0,0,0):1})
    for j in range(1,n+1):
        for hgt,z,bit in [(j-1,0,0),(j,0,0),(j+1,0,0),
                          (j,-1,1),(j,0,1),(j,1,1)]:
            out=Counter()
            for (w,r,m,b),v in poly.items():
                for a in range((n-w)//j+1):
                    out[w+a*j,r+a*hgt,m+a*z,(b+a*bit)%2]+=v
            poly=out
    return {(r,m):v for (w,r,m,b),v in poly.items() if w==n and b==e}

def check_support(ns,eps):
    prod={(0,0):1}
    for n,e in zip(ns,eps):
        out=Counter()
        for (i,m),v in prod.items():
            for (j,l),w in modes(n,e).items():
                out[i+j,m+l]+=v*w
        prod=out
    c0=mincost(3,ns,eps)
    assert middle(3,ns,eps)==(c0 is not None)
    count=0
    for r in range(2*sum(ns)+1):
        mult=prod[r,0]-prod[r,1]
        assert mult>=0
        assert (mult>0)==(c0 is not None and min(r,2*sum(ns)-r)>=c0)
        count+=1
    return count

tests=sum(check_support(ns,e) for k in range(1,4)
          for ns in product(range(1,6),repeat=k)
          for e in product(range(2),repeat=k) if sum(e)%2)
print("Independent SO(3) weight-multiplicity checks:",tests,"bidegrees.")
checked=0
for d,kmax in [(3,7),(5,6),(7,6),(21,5)]:
    for k in range(1,kmax+1):
        for s in range(1,k+1,2):
            e=(1,)*s+(0,)*(k-s)
            b=mincost(d,(tri(d),)*k,e)
            assert b==unrestricted(d,k,s)
            checked+=1
print("Unrestricted minima checked:",checked)
assert mincost(21,(28,28,28),(1,1,1))==84
assert mincost(21,(27,28,28),(1,1,1)) is None
assert mincost(21,(28,28,28),(1,0,0)) is None
assert mincost(21,(36,36,36),(1,0,0))==85
for k in (21,23,31,101):
    assert middle(21,(1,)*k,(1,)*k) and unrestricted(21,k,k)==k
print("Rank 21: three-way threshold 84, single sign relation threshold 85.")

# Count even/odd T multiplicities directly by symmetric powers, using
# a 3-dimensional trivial sector and 21-dimensional standard sector.
limit=64
dim=Counter({(0,0):1})
def series_power_step(values,j,coeffs):
    return [sum(values[i-j*a]*coeffs[a] for a in range(i//j+1))
            for i in range(limit+1)]
signed=[1]+[0]*limit
for j in range(1,limit+1):
    for size,e in [(3,0),(21,1)]:
        result=Counter()
        for (n,r),v in dim.items():
            for a in range((limit-n)//j+1):
                result[n+a*j,(r+a*e)%2]+=v*comb(size+a-1,a)
        dim=result
    factor=[comb(18,a) if j%2 else comb(2+a,a) for a in range(limit//j+1)]
    signed=series_power_step(signed,j,factor)
for i in range(limit+1):
    assert signed[i]==(-1)**i*(dim[i,0]-dim[i,1])>0
print("Theorem 9: involution trace and strict signs verified through n=64.")

# Enumerate all weights of a plane rotation and of the grading circle.
# No Hessian entries from the manuscript are used to form the weights.
U=[(0,t,0) for t in [-1,0,1]]
V=[(1,0,1),(-1,0,1)]+[(0,0,1)]*19
def moments(n,e):
    weights=U+V
    if n==2:
        weights=weights+[tuple(i+j for i,j in zip(a,b))
                         for a,b in combinations_with_replacement(weights,2)]
    w=[(g,z) for g,z,par in weights if par%2==e]
    assert len(w)==dim[n,e]
    assert all(sum(a)==0 for a in zip(*w))
    assert sum(g*z for g,z in w)==0
    # -tr_V(X^2) is 2 for the infinitesimal plane rotation.
    return (len(w),Fraction(sum(g*g for g,z in w),2*len(w)),
            Fraction(sum(z*z for g,z in w),len(w)))
table=[moments(n,e) for n in [1,2] for e in [0,1]]
assert table==[(3,0,Fraction(2,3)),(21,Fraction(1,21),0),
               (240,Fraction(23,240),Fraction(1,20)),
               (84,Fraction(1,21),Fraction(1,2))]
for a,b in [(1,2),(13,20),(7,10),(19,20)]:
    h=Fraction(a,b)
    g0,t0=[(1-h)*table[0][j]+h*table[2][j] for j in [1,2]]
    g1,t1=[(1-h)*table[1][j]+h*table[3][j] for j in [1,2]]
    assert g0/g1==161*h/80
    assert t0/t1==((1-h)*2/3+h/20)/(h/2)
assert Fraction(21,3)==7 and Fraction(84,240)==Fraction(7,20)
print("Length 1 and 2: all dimensions and Hessians match. Mixed constant checked.")
# Independent orthogonal test in *even* dimension. On SO(4), pull the
# standard representation back to 2 tensor 2 for SU(2) x SU(2). The
# other component is obtained by swapping tensor factors, which has
# determinant -1. Averaging there reduces by conjugacy to (g,1) swap
# with g Haar on SU(2), hence eigenvalues z,z^-1,1,-1. For SU(2) the
# integral is coefficient[0] - coefficient[2] in the torus character.
def orthogonal_test(cap):
    def coefficients(weights):
        poly={(0,0,0):1}
        for j in range(1,cap+1):
            for a,b,sign in weights:
                out=Counter()
                for (w,x,y),v in poly.items():
                    for l in range((cap-w)//j+1):
                        out[w+j*l,x+a*l,y+b*l]+=v*sign**l
                poly=out
        return [poly[w,0,0]-poly[w,0,2]-poly[w,2,0]+poly[w,2,2]
                for w in range(cap+1)]
    pos=coefficients([(x,y,1) for x,y in product([-1,1],repeat=2)])
    neg=coefficients([(1,0,1),(-1,0,1),(0,0,1),(0,0,-1)])
    assert all((p-m)%2==0 and p>=m for p,m in zip(pos,neg))
    det=[(p-m)//2 for p,m in zip(pos,neg)]
    assert det[:11]==[0]*10+[1]
    # Model actions only. No assertion that a K3 realizes these characters.
    # Each list gives cyclic exponents on A, including a fixed vector.
    checks=0
    for order,exponents,target,c in [
        (2,[0],0,0),(2,[0,1],1,1),(4,[0,1,3],2,2),
        (6,[0,1,5],3,3),(2,[0],1,None)]:
        poly=Counter({(0,0,0):1})
        for j in range(1,cap+1):
            for offset,e in [(-1,0),(1,0)]+[(0,a) for a in exponents]:
                out=Counter()
                for (w,r,z),v in poly.items():
                    for l in range((cap-w)//j+1):
                        out[w+j*l,r+(j+offset)*l,(z+l*e)%order]+=v
                poly=out
        for n in range(cap+1):
            for r in range(2*n+1):
                multiplicity=sum(det[j]*poly[n-j,r-j,target] for j in range(n+1))
                occurs=c is not None and min(r,2*n-r)>=10+c
                assert (multiplicity>0)==occurs
                checks+=1
    return checks
print("Theorem 1: O(4) and five model divisor actions:",orthogonal_test(16),"bidegrees.")
print("All finite checks passed.")
