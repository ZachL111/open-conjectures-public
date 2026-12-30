"""Rational scalar estimates and the ten entries of the moment table."""
from fractions import Fraction as F
from math import factorial
from functools import reduce
from operator import mul


def require(b):
    if not b:
        raise ArithmeticError('rational verification failed')


def log_upper(x):
    z = (x-1)/(x+1)
    return 2*sum(z**j/j for j in range(1, 15, 2))+2*abs(z)**15/(15*(1-z*z))


def f(x):
    return -x-log_upper(1-x)


th = F(289, 250)
c = F(87, 125)
require(f(-F(12, 5)) > th)
require(f(-c)+2*f(c) > th)
require(f(-1/c)+2*f(-1) > th)
require(f(-F(2))+2*f(F(7, 16)) > F(11769, 10000))
require(F(135, 1000)*(sum(F(2**j, factorial(j)) for j in range(8))+
                       F(9*2**8, 7*factorial(8))) < 1)
require(F(135, 1000)+sum(F(39, 125)**j/factorial(j) for j in range(4)) > F(3, 2))


class Poly(tuple):
    def __new__(cls, p):
        if isinstance(p, (int, F)):
            p = [p]
        return super().__new__(cls, tuple(map(F, p)))

    def __add__(self, other):
        other = Poly(other)
        return Poly([self[i]+other[i] for i in range(max(len(self), len(other)))])

    __radd__ = __add__

    def __getitem__(self, i):
        return super().__getitem__(i) if i < len(self) else F(0)

    def __neg__(self):
        return Poly([-x for x in self])

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = Poly(other)
        return Poly([sum(self[j]*other[i-j] for j in range(i+1))
                     for i in range(len(self)+len(other)-1)])

    __rmul__ = __mul__

    def __pow__(self, n):
        return reduce(mul, [self]*n, Poly([1]))


y = Poly([0, 1])
A = F(1, 20)*(9+13*y)
xlo = F(5, 12)
xhi = F(299, 100)-F(7, 3)*y


def positive(p, lo, hi):
    require(all(v == 0 for v in tuple(p)[6:]))
    q = sum(p[i]*(lo+hi*y)**i*(1+y)**(5-i) for i in range(6))
    require(len(q)==6 and min(q)>0)
    entry = (1000*min(q))//1
    require(entry == next(expected))
    print(tag, 'a=y' if a==y else 'a=A', lo, hi, entry)


expected = iter((347, 430, 2000, 52, 52, 24, 24, 717, 185, 185))
for a in (y, A):
    for r, tag in [(xlo, 'low'), (y, 'mid'), (1, 'one'), (xhi, 'max')]:
        M = 1+r*r+2*y*y
        L = 2*(r*r+2*(1+r*r)*y*y+y**4)
        P = r**3-1-2*y**3
        V = (2*a-y)*L-a*a*(a+2*y)*M
        if tag in ('one', 'max'):
            V -= (a-y)*M
        if tag == 'max':
            V -= ((2*a+y)*a-2*(a-y))*P
        if a == y:
            require(V[0] == 0)
            V = Poly(tuple(V)[1:])
        lo = xlo if tag == 'mid' else F(0)
        hi = xlo if tag == 'low' else F(7, 10)
        if tag == 'max':
            k = F(3, 7) if a == y else F(1, 2)
            positive(V, lo, k)
            positive(V, k, hi)
        else:
            positive(V, lo, hi)
