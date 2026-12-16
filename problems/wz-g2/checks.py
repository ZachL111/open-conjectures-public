"""Exact small-index, variance, contour and tail certificates for G2.
Adapted from ../wz-dixon/checks.py."""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'super-narayana'/'unimodality'))
from core import local
from local import certify, family, UNIT, SCALE
from bounds import PU, exp_upper as ex, exp_bounds, log_upper as log, sqrt_upper as root, atan, integral_tail, tail
if not __debug__:raise RuntimeError('Enable assertions')


def low():
    assert PU**2*625/3+F(1,2)<2057
    for n in range(82):
        if n==81:
            parts=[*range(1,81),*range(2,81)]
            cutoff=120
        else:
            parts=[*range(1,n+1),*range(3*n+1,241)]
            cutoff=240
        p=[1]+[0]*2057
        for r in parts:
            for t in range(r,len(p)):
                p[t]+=p[t-r]
        s=0
        for t in range(len(p)):
            if t>cutoff:
                s+=p[t-cutoff-1]
            assert p[t]>s,(n,t)
    print("Strict low coefficients passed for 82 denominator lists")


def constants():
    lo=16*atan(F(1,5),14)-4*atan(F(1,239),7)
    hi=16*atan(F(1,5),15)-4*atan(F(1,239),6)
    assert F('1.644934066848')<lo*lo/6 and hi*hi/6<F('1.644934066849')
    a,b=exp_bounds(F('.001'))
    assert F('.999000499833')<a and b<F('.999000499834')
    assert 2*ex(16)/(1-ex(32))<F(1,4000000)
    assert sum(integral_tail(12,F('.18'),j) for j in (0,4))<F('1e-6')
    assert tail(16)[1]<F(1,10000)
    for m,e in [(240,32),(120,58),(60,104),(25,213)]:
        assert (F('2.08')+log(m))/m<F(e,1000)
    assert F(2,3)+F(1,4*240)<F('.668')
    assert F(2,3)-F(13,36)>F('.30')
    assert 6*F('.07')*F('.30')*240>28
    for i in range(384):
        A,B,_=family(8*i,8*i+8,False)
        assert (B/(A*A)).lo*100>=7*SCALE
    for c,m,y in [(226,120,25),(950,80,60),(1700,60,67),(2400,40,67),(3400,25,67)]:
        assert F(c,1000)*m-2 >= y
        if y==67:
            assert F(c,1000)-F(2,m)>=F('1.6')
    assert 2*PU**2/6 < F("2.10")*F("1.6")
    assert 6*PU**2/3+26+F(20,25)<F("46.6")
    assert 24*PU**4/90<26
    assert 2*F("46.6")*F(".30")**2/(24*F("1.6"))<F(".23")
    print("Radius, variance, moments and table constants passed")


def local_checks():
    certify(3,3*UNIT,3,40,62,50)
    certify(6,615,6,23,56,82,True)
    certify(9,359,9,18,56,135,True)
    certify(3,9*UNIT//2,3,27,None,100)
    certify(3,21*UNIT//4,3,15,None,340)
    local(28,40,62,50,True)
    local(25,23,56,82,False)
    local(60,18,56,135,False)
    local(67,27,73,210,False)


def tails():
    compact=0
    for a,b,g in [(30,35,305),(35,40,380),(40,50,480),(50,60,740),(60,70,420),
                  (70,80,590),(80,100,740),(100,150,1000),(150,300,1150),(300,1600,1400)]:
        compact+=22*ex(F(g,100))*F(b-a,100)*(1+F(101*b,10000))
    assert compact<F('.22')
    assert PU/25+F('1.01')*PU**2/2<F('5.2')
    for M,g in [(120,250),(60,400),(25,700)]:
        assert F('5.2')*root(F('6.6')*M)*M*M*ex(F(g*M,1000))<F('.01')
    E=28
    for a,c,d in [(1,27,100),(F(3,2),15,340)]:
        x=F(c*E,100)
        result=root(E)*(integral_tail(a,x,0)+F(101*d*E,10000)*integral_tail(a,x,4))
        assert result<F('.04'),(a,float(result))
    l=240
    assert F('.455')-F('.334')>F('.120')
    assert root(F('.668')*l)*PU*l*(1+F('1.35')*PU*l**3)*ex(F('.120')*l)<F('.20')
    print("Small tilt and outer costs passed")


if __name__=='__main__':
    low()
    constants()
    tails()
    local_checks()
