"""Exact scalar checks for the independent table comparisons."""
from fractions import Fraction as F
from math import factorial
if not __debug__:raise RuntimeError('Enable assertions')


def atan_interval(x):
    s=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(24))
    return s,s+x**49/49


u,v=atan_interval(F(1,5))
a,b=atan_interval(F(1,239))
pl,pu=16*u-4*b,16*v-4*a
scale=10**18
assert 1644934066848226436<pl*pl*scale/6<pu*pu*scale/6<1644934066848226437
assert F('6.283')<2*pl<2*pu<F('6.284') and pu**3/3<F('10.34')
assert F('3.14159')<pl<pu<F('3.14160')
x=F(-1,1000)
w=sum(x**i/factorial(i) for i in range(6))
assert 999000499833374991<w*scale<(w+x**6/720)*scale<999000499833374992
assert 2*8**82*10**14<factorial(83)
assert 2*8**2<84*85
assert F(10**18,100000**5)/(1-F(1,100000**2))<1
print('Independent scalar constants passed')
