"""Exact arithmetic for the shifted-prime estimate and list thresholds."""
from fractions import Fraction as Q
from math import prod
if not __debug__: raise RuntimeError('Enable assertions.')

a=Q(11,100)
c=Q(21,10)
w=Q(13,20)
b=2*c*(1-a-w)
u=(1-c*(1-a-w)**2-b*w)/2

def f(y):
    return max(1-c*(1-y-a)**2,u+b*y)
assert c*(1-a)**2>1 and f(Q(1,4))>Q(1,3)
assert b>0 and 1-a>Q(1,2)
N=20000
# Increasing f, decreasing 1/x. Ceiling after each rational division.
D=10**14
upper=0
for i in range(N//4,N//2):
    v=f(Q(i+1,N))*D/i
    upper+=-(-v.numerator//v.denominator)
v=c*(Q(3,32)-a/2+a*a)+Q(upper,D)
assert v<Q(443,1000)
print('Shifted-prime majorant at most', v)
A=Q(14712,10000)
assert A**1000<2**557
for k,lam,C in [(3,1,Q(178,100)),(8,Q(23,10),Q(19,10)),(16,3,Q(196,100)),
                (32,3,Q(2)),(64,3,Q(201,100)),(128,3,Q(202,100)),
                (256,3,Q(2027,1000))]:
    t=Q(lam,k-1)
    def G(l):
        return l+t*l*(l-1)+min(m*(1-t*(l+1))+2*t*m*m for m in range(l+1))
    sequence=[G(i) for i in range(k+1)]
    J=[y-x for x,y in zip(sequence,sequence[1:])]
    assert J[0]==1 and J==sorted(J)
    assert A**k*prod(J)>(C*(1+Q(lam,2)))**k
    print('k',k,'lambda',lam,'threshold exceeds',C)
