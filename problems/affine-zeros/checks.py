"""Finite checks for affine correlation and the signed statistic."""
from fractions import Fraction as Q
from math import comb, sin, pi
from random import Random

def moment(a, d, j):
    # Unnormalized j-th moment of (1 - (v/a)^2)^d on [-a,a].
    return sum((-1)**i*comb(d,i)*(1+(-1)**j)*a**(j+1)/(j+2*i+1)
               for i in range(d+1))

def second_derivative_moment(a, d, j):
    return sum((-1)**i*comb(d,i)*(2*i)*(2*i-1)*(1+(-1)**j)*
               a**(j-1)/(j+2*i-1) for i in range(1,d+1))

def witness(a, d):
    # B is a normalized even bump. In units of 4*pi^2, g-hat is -B''*B.
    norm = moment(a,d,0)
    def gmoment(j):
        return -sum(comb(j,k)*second_derivative_moment(a,d,k)*
                    moment(a,d,j-k) for k in range(j+1))/norm**2
    assert gmoment(0)==0
    assert gmoment(1)==0
    assert gmoment(2)==-2
    assert gmoment(0)/4+gmoment(2)==-2

for k in range(9,15):
    for d in range(4,10):
        witness(Q(1,k),d)
print("36 exact compact polynomial bump checks: 4*pi^2 K_G(0) = -2")

def iterate(a,b,m,x):
    y=x
    for _ in range(m):
        y=a*y+b
    scale=sum(a**i for i in range(m))
    assert y==a**m*x+b*scale
    assert abs(b*scale)+100*abs(a**m-1)==scale*(abs(b)+100*abs(a-1))

for a in (Q(1),Q(99,100),Q(101,100),Q(1,2),Q(3,2)):
    for b in (Q(-3,5),Q(0),Q(7,8)):
        for m in range(1,21):
            iterate(a,b,m,Q(271,3))
print("300 exact affine iteration and displacement checks")

def sinc(t):
    return sin(pi*t)/(pi*t) if t else 1.0

def check_list(seed):
    # The Fourier multiplier of s is the convolution of two normalized
    # boxes of widths 1-2/l and 1/l. Its L^1 distance from the unit
    # box is <=4/l by the triangle inequality for translated boxes.
    rng=Random(seed)
    l=200
    def s(x):
        return sinc((1-2/l)*x)*sinc(x/l)
    a=1+rng.uniform(-0.01,0.01)
    eps=0.0002
    z=[0.,1.,1.,2.5,3.,4.,8.,11.,12.,15.,19.,21.]
    x=[]; assignment=[]
    for j,t in enumerate(z):
        for _ in range(1+rng.randrange(4)):
            x.append((t+rng.uniform(-eps,eps))/a)
            assignment.append(j)
    x.extend([7.4,10.2,16.0])
    assignment.extend([None]*3)
    n=0
    for xi,ji in zip(x,assignment):
        E=sum(s(a*xi-t)**2 for j,t in enumerate(z) if j!=ji)
        for xk,jk in zip(x,assignment):
            if jk is None:
                continue
            v=xi-xk
            if ji==jk:
                assert abs(v) <= 2*eps/a+1e-12
            else:
                bound=4/l+pi*abs(1-a)*abs(v)+pi*eps+E**0.5
                assert abs(sinc(v)) <= bound+1e-12
            n+=1
    return n

pairs=sum(check_list(seed) for seed in range(40))
print(pairs,"ordered tests with repeated targets and many-to-one assignments")
print("PASS: finite calculations only.")
