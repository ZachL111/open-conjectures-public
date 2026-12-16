"""Exact small-index, variance, contour and tail certificates for Dixon."""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'super-narayana'/'unimodality'))
from core import local
from local import certify
from bounds import PU, exp_upper as ex, exp_bounds, log_upper as log, sqrt_upper as root, atan, integral_tail, variance
if not __debug__:raise RuntimeError('Enable assertions')


def low():
    assert PU**2*625/3+F(1,2)<2057
    for m in range(1,101):
        p=[1]+[0]*2057
        for r in [*range(1,m+1),*range(2*m+1,201)]:
            for t in range(r,len(p)):p[t]+=p[t-r]
        s=0
        for t in range(201,len(p)):
            s+=2*p[t-201]
            assert p[t]>s
    print("Strict low-index checks passed")


def constants():
    lo=16*atan(F(1,5),14)-4*atan(F(1,239),7)
    hi=16*atan(F(1,5),15)-4*atan(F(1,239),6)
    assert F('1.644934066848')<lo*lo/6 and hi*hi/6<F('1.644934066849')
    a,b=exp_bounds(F('.001'))
    assert F('.999000499833')<a and b<F('.999000499834')
    assert 2*ex(16)/(1-ex(32))<F(1,4000000)
    assert sum(integral_tail(12,F('.18'),j) for j in (0,4))<F('1e-6')
    for m,e in [(307,13),(200,19),(100,34),(50,61),(25,107)]:
        assert (F('1.04')+log(m)/2)/m<F(e,1000)
    print("Table and harmonic correction constants passed")


def local_checks():
    variance()
    certify(3,3*1024,3,40,62,50)
    certify(6,615,6,23,56,82,True)
    certify(9,359,9,18,56,135,True)
    certify(1,9*1024//2,3,42,None,150)
    certify(1,6144,3,20,None,2700)
    certify(3,4608,3,27)
    local(28,40,62,50,True)
    local(25,23,56,82,False)
    local(60,18,56,135,False)
    local(67,27,73,210,False)


def tails():
    compact=0
    for a,b,g in [(30,35,305),(35,40,380),(40,50,480),(50,60,740),(60,70,420),
                  (70,80,590),(80,100,740),(100,150,1000),(150,300,1150),(300,1600,1400)]:
        compact+=20*ex(F(g,100))*F(b-a,100)*(1+F(101*b,10000))
    assert compact<F('.20')
    assert PU/25+F('1.01')*PU**2/2<F('5.2')
    for M,g in [(100,250),(50,400),(25,700)]:
        assert F('5.2')*root(F('6.6')*M)*M*M*ex(F(g*M,1000))<F('.01')
    E=28
    assert root(E)*(integral_tail(1,F('.42')*E,0)+F('1.515')*E*integral_tail(1,F('.42')*E,4))<F('.002')
    assert root(E)*(integral_tail(F('1.5'),F('.20')*E,0)+
        F('27.27')*E*integral_tail(F('1.5'),F('.20')*E,4))<F('.01')
    assert root(E)*(1+F('4.545'))*ex(F('.27')*E)/2<F('.01')
    L=200
    upper=F('.668')
    assert F(2,3)+F(1,4*L)<upper
    assert F('.184')/F('.65')-upper*F('.65')**2/2>F('.141')
    assert root(upper*L)*PU*L*(1+F('1.6')*PU*L)*ex(F('.12')*L)<F('.001')
    assert root(upper*L)*PU*L*(1+F('1.35')*PU*L**3)*ex(F('.141')*L)<F('.20')
    assert root(upper*L)*(1+F('6.06'))*ex(F('.12')*L)/2<F('.001')
    print("Tail and sector checks passed")


if __name__=='__main__':
    low()
    constants()
    local_checks()
    tails()
