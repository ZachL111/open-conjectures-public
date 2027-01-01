"""Exact identities and bounds, plus rational grid tests. No floating-point data."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod
import sympy as sy

def exact():
    r,m,e,q,j,b,h,X = sy.symbols("r m e q j b h X",positive=True)
    f = 1-2*m/r+e/r**2+q*r**2
    D = 1-3*m/r+2*e/r**2
    E2 = f*(1+j/r**2)
    orbit = (m*r-e+q*r**4)/D
    def zero(expr):
        assert sy.factor(expr)==0
    zero(E2.diff(r).subs(j,orbit))
    zero(E2.subs(j,orbit)-f**2/D)
    for var,goal in [(r,(m-6*m**2/r+9*m*e/r**2-4*e**2/r**3)/(D*r**3)),
                     (m,(1+3*j/r**2)/r**2),(q,r)]:
        zero((E2.diff(r,var)/2-goal).subs(j,orbit).subs(q,0))
    den=r-2*m+e/r
    zero(((r**3-X)/den).diff(r)*den**2 -
         (2*r*(r**2-3*m*r+2*e)+X*(1-e/r**2)))
    zero((r**3-8*m**3)/(r-2*m)-24*m**2-(r**2+2*m*r-20*m**2))
    # Core derivatives in S and q.
    pi=sy.pi
    core=(h+e/h+q*h**3)/2
    def dS(x):
        return x.diff(h)/(2*pi*h)
    t0=1/(8*pi)
    for v,c in [(dS(core),t0),(dS(dS(core)),4*t0**2),(dS(core).diff(q),6*t0)]:
        zero(v.subs({h:1,e:sy.Rational(1,2),q:0})-c)
    d=sy.Symbol("d")
    jac=sy.Matrix([[1,1,1],[(sy.Rational(3,4)+(i+sy.Rational(1,2))*d)/2
                 for i in range(3)],[2,1,sy.Rational(1,2)]])*d
    zero(jac.det()-d**4/4)
    print("Symbolic orbit, Hessian inputs, core, comparison and Jacobian identities passed.")

def constants():
    lo,hi=F(9,10),F(11,10)
    D=F(17,20)
    assert lo**2/ D < hi**2 and 1/D < hi**2
    assert F(1,20)/D==F(1,17)
    assert 1-F(1,72)>F(49,50)
    assert (F(3,4)-F(6,20)-F(1,20**3))/hi>F(2,5)
    assert (1+F(9,800))/(lo*D)<F(7,5)
    assert 1/hi>lo and (1+F(3,17))/lo<F(33,25)
    assert hi/(20*lo**2)+F(33,25)**2/F(2,5)<5
    assert hi/(40*lo**2)-lo**2/F(7,5)<-F(1,2)
    assert 4*F(49,50)-F(5,20)*F(5,18)>0
    assert 6-200*F(5,22)<0
    assert F(49,50)*20**2/4==98>8
    assert (1+F(63,4))/16==F(67,64)>1 and 64**2==16**3
    for m in range(1,7):
        z=(1+F(2*m+1,m*m+m))**m
        assert z!=m+1 and (z>m+1)==(m<=2)
    print("Rational estimates, 67/64 vacuum violation and odd-dimensional switch passed.")

def grid():
    # Compare (V/V_Sch)^(D-3) to eliminate fractional powers, including T=0.
    total=0
    for D in range(4,14):
        n=(D-1)//2
        eta=n-F(D-3,2)
        c=D-2-n
        equal=(F(1,D-2)*(c+n*n/eta))**(D-3)*(eta/n)**(2*n)
        lower=F(n-1,D-2)**(D-3) if D in (5,7) else equal
        pts=sorted({F(i,8) for i in range(1,9)}|{eta/n,F(1,64),F(1,1000)})
        for u in combinations_with_replacement(pts,n):
            if sum(u)<eta:
                continue
            ratio=((c+sum(1/t for t in u))/(D-2))**(D-3)*prod(u)**2
            assert ratio>=lower
            if ratio>1:
                assert D>=6
                x=1/u[0]-1
                assert (1+x/(D-2))**(D-3)>(1+x)**2
                assert (D-2)-(D-4)*x<0
            total+=1
    print("Exact Myers-Perry grid passed for",total,"tuples in D=4,...,13.")

if __name__=="__main__":
    exact()
    constants()
    grid()
