"""Finite algebra, normalization and numerical tests. These do not prove an asymptotic."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import sympy as s
import mpmath as mp

x, z = s.symbols("x z", real=True)
a = [s.Integer(1), x]
for j in range(2, 21):
    a.append(s.expand(x*a[-1]-a[-2]))
for j in range(11):
    assert s.expand(a[j]**2-sum(a[2*i] for i in range(j+1))) == 0
w = a[2]
assert s.expand(w**2-1-w-a[4]) == 0
assert s.expand(w**3-1-3*w-2*a[4]-a[6]) == 0
bf = (1+z)/(1-(x*x-2)*z+z*z)
assert s.expand(s.series(bf,z,0,11).removeO()-sum(a[2*j]*z**j for j in range(11))) == 0
assert s.cancel(1-(1-z)/bf+(1/z-1)*z/bf-1) == 0
print("PASS  Hecke recurrences, local generating function, prime moments and local probability sum")

# Check the CRT discrepancy and the elementary bound in the sieve proof.
D = 127
tau = [0]+[sum(n%d==0 for d in range(1,n+1)) for n in range(1,D+1)]
count = 0
for r in [1, 3, 7, 15, 35]:
    for h in range(r):
        for left,H in [(1,1),(1,53),(97,31),(2,21),(12,91),(1,127)]:
            energy = Q(0)
            for d in range(1,D+1):
                true = sum(1 for n in range(left,left+H) if n%d==0 and n%r==h)
                g = gcd(r,d)
                expected = Q(H*g,d*r) if h%g==0 else Q(0)
                assert abs(true-expected)<=1
                energy += (true-expected)**2
            assert energy <= 3*H+2*sum(tau[left:left+H])
            count += 1
print("PASS  exact arithmetic for", count, "interval/modulus/residue configurations")

theta=Q(7,64)
assert 1/(3*(1-2*theta)) == Q(32,75)
assert 1/(6*(Q(3,4)-2*theta)) == Q(16,51)
assert 8*theta < 1 and 4*theta+Q(1,2)<1
print("PASS  critical exponents and prime-power margins")
mp.mp.dps = 50
pi=mp.pi
for a0,b0 in [(0,0),(3,4),(-1,3),(7,-2),(0,9),(12,0),(1,1)]:
    actual = 2/pi*mp.quad(lambda t:mp.cos(a0*mp.cos(t))*mp.cos(b0*mp.sin(t)), [0,pi/2])
    assert abs(actual-mp.besselj(0,mp.hypot(a0,b0))) < mp.mpf("1e-45")
print("PASS  J0 angular integral in seven cases, absolute error below 1e-45")
def g(x):
    return mp.acosh(1/x)-mp.sqrt(1-x*x)
for p,q,X,m in [(13,11,153,10),(101,97,4567,26),(3,2,500,10)]:
    actual=mp.diff(lambda u:g(p*u/X)-g(q*u/X),mp.mpf(m),2)
    rhs=((1-(mp.mpf(p)*m/X)**2)**(-mp.mpf("0.5"))-(1-(mp.mpf(q)*m/X)**2)**(-mp.mpf("0.5")))/m**2
    assert abs(actual-rhs) < mp.mpf("1e-46")
    assert all(mp.diff(lambda u:g(p*u/X)-g(q*u/X),mp.mpf(m),k)>0 for k in range(2,10))
print("PASS  phase derivative identity and positivity, orders 2 to 9")
B = mp.root(6,3)*mp.gamma(mp.mpf(1)/3)*mp.cos(pi/6)/3
assert abs(B-mp.root(2,3)*pi*mp.airyai(0)) < mp.mpf("1e-48")
print("B0 =",mp.nstr(B,22), "   d =", mp.nstr(B**2/(4*pi**2),18))
errors=[]
for T in [10,40,160,640]:
    y=mp.root(T,3)*mp.exp(pi*T/2)*mp.besselk(1j*T,T).real
    errors.append(abs(y-B))
    print("T =",T,"  scaled K =",mp.nstr(y,20),"  error =",mp.nstr(errors[-1],6))
assert all(a>b for a,b in zip(errors,errors[1:])) and errors[-1]<mp.mpf('0.0001')
print("PASS  turning-point constant. These tests are not a verification of QUE.")

# Exact prime-power Hecke multiplicities used in the 26th-moment bound.
for power in (1, 2, 3):
    coeff = {0: 1}
    polys = [s.Integer(1),x]
    for k in range(2,13*power+1):
        polys.append(s.expand(x*polys[-1]-polys[-2]))
    for j in range(1,14):
        nxt = {}
        for k, mult in coeff.items():
            for l in range(min(k,power)+1):
                ix = k+power-2*l
                nxt[ix] = nxt.get(ix,0)+mult
        coeff=nxt
        assert max(coeff)==j*power and sum(coeff.values())<=(power+1)**(j-1)
        assert s.expand(polys[power]**j-sum(mult*polys[k] for k,mult in coeff.items()))==0
print("PASS  exact Hecke expansions through power 13 for three local indices")

for r in [Q(j,10) for j in range(21,131)]:
    threshold=(r-2)/(3*(r-1))
    assert threshold < Q(4,13)
    def exponent(gamma):
        return (r-2)/3-gamma*(r-1)+max(0,r*(gamma/2-Q(2,13)))
    assert exponent(threshold)==0
    assert exponent(Q(4,13))==(r-14)/39 < 0
    assert exponent(1)<exponent(Q(4,13))
    assert (r-2)/3-(r-1)*threshold==0
print("PASS  exact moment exponents for 110 rational orders up to 13")
# Scaled Bessel profiles at fixed rescaled offsets from both sides of the peak.
for v in (-2,-1,0,1,2):
    expected=mp.root(2,3)*pi*mp.airyai(-mp.root(2,3)*v)
    errs=[]
    for T in (80,320,640):
        arg=T/(1+v/mp.root(T*T,3))
        actual=mp.root(T,3)*mp.exp(pi*T/2)*mp.besselk(1j*T,arg).real
        errs.append(abs(actual-expected))
    assert errs[2]<errs[1]<errs[0] and errs[2]<mp.mpf("0.13")
    print("Airy offset", v, " absolute errors", " ".join(mp.nstr(d,5) for d in errs))
print("PASS  Airy profile checks. No spectral limit is certified by this script.")
