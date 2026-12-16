"""Checks for the local variance and moment inequalities."""
from fractions import Fraction as F
from functools import lru_cache
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bounds import exp_upper, exp_bounds, PL, PU
from local import family, SCALE, UNIT, certify
if not __debug__:raise RuntimeError('Enable assertions')

@lru_cache(None)
def f(y):
    y=F(y)
    if not y:return (F(1),F(1))
    a,b=exp_bounds(y)
    return (y*y*a/(1-a)**2,y*y*b/(1-b)**2)


def minimum(u,d,goal):
    # f(t)-f(t+u) on [0,d], mesh 1/200. Improves with u.
    u,d=F(u),F(d)
    for i in range(int(200*d)):
        test=f(F(i+1,200))[0]-f(F(i,200)+u)[1]
        if test < F(goal):
            raise ArithmeticError((u,d,goal,i,float(test)))


def variance():
    # -f'(y)/y = B/A^2 in the notation of U.
    for d,c in [(1,'.150'),(F(5,4),'.139'),(2,'.112'),(3,'.065')]:
        for a in range(0,int(d*UNIT),8):
            m,p,_=family(a,a+8,False)
            assert F(p.lo*SCALE,m.hi*m.hi)>F(c)
    minimum(1,'2.5','.075')
    minimum('1.25',3,'.113')
    minimum('1.5',4,'.162')
    minimum(2,'2.5','.270')
    minimum(2,'4.5','.15')
    minimum('2.25','2.5','.31')
    minimum('2.25',5,'.12')
    minimum('2.5',3,'.365')
    minimum('2.5',6,'.07')
    minimum('2.5',4,'.22')
    minimum(3,1,'.50')
    minimum(3,2,'.40')
    minimum(4,'1.75','.60')
    minimum(7,'2.40','.60')
    print('variance checks passed')


def moments():
    assert f(3)[1]<F('.50') and f(6)[1]/f(3)[0]<F('.19')
    assert f(8)[1]/f(5)[0]<F('.15') and f(5)[1]<F('.175')
    # Integrate positive tails at 7 and sqrt(30).
    e=exp_upper(7)
    assert (1+e)/(1-e)**3*(7**3+3*7**2+6*7+6+F(7**3,13))*e < F('.53')
    # h(y)=max(0,y^4-30 y^2)*exp(-y); use lower cutoff 5 and
    # upper polynomial y^4 - 25 y^2, plus max h for the sum.
    a=F(5)
    upper=exp_upper(a)*(a**4+4*a**3+12*a**2+24*a+24-25*(a*a+2*a+2))
    assert (upper+5**4*exp_upper(5)/13)/(1-exp_upper(5))**2 < F('5.2')
    assert 2*F('5.2') < F('11.75')*12/13
    assert (6*PU**2/3+26+F(20,13)) < 48
    assert 48*F('.4')**2/(24*F('1.49')) < F('.25')
    assert F('1.65')*13-2 > 17
    certify(6,410,6,30,56,82,True)
    print('high tilt moment checks passed')


if __name__=='__main__':
    variance()
    moments()
