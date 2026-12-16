"""Exact arithmetic for the prime spacing and conditional examples."""
from fractions import Fraction
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

values=[]
c=0
for x in range(211):
    c+=gcd(x,210)==1
    values.append(35*c-8*x)
assert c==48 and min(values)==values[10]==-45 and max(values)==values[199]==53
print('period', c, min(values), max(values))
for d in (9,15,21,27):
    z=[]
    x=-2*d-4
    while len(z)<=d:
        if gcd(105+x,210)==1:
            z.append(x-1)
        x+=2
    total=sum(z[:d])
    squares=sum(i*i for i in z[:d])
    assert z[d]>0 and total-Fraction(squares,48*d-5)>=Fraction(-7*d*d,16)
    print('row',d,total,squares,z[d])
assert Fraction(10,16)-Fraction(25,188)>=Fraction(259,16*33)
for e in (5,7):
    p=(13**e-1)//12
    assert all(p%i for i in range(2,isqrt(p)+1))
    print('prime',p,'bound',3*p+7)
