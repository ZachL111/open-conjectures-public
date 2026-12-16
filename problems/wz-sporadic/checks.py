"""Exact scalar certificates for the 52 dilated Bober profiles."""
from pathlib import Path
from fractions import Fraction as F
import sys
from cases import data, verify, D, profile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'super-narayana'/'unimodality'))
from bounds import PL,PU,exp_upper as ex,exp_bounds,sqrt_upper as root,integral_tail,log_upper as log,atan
from core import local
from local import certify, family, UNIT, SCALE
if not __debug__:raise RuntimeError("Enable assertions")


def low():
    assert len(data)==52
    cases=0
    for i,(a,b) in enumerate(data,1):
        verify(a,b)
        c=profile(a,b)
        A=len(c)
        cases+=1399//A
        assert 9<=A<=30 and c.count(-1)*2<=A
        n=(1399//A)+1
        d=next(j for j,v in enumerate(c) if v<=0)*n
        e=c.index(-1)*n
        cutoff=int(max(c)*PU**2*35**2/6+F(1,2))
        p=[1]+[0]*cutoff
        for j in range(2,d+1):
            for t in range(j,cutoff+1):
                p[t]+=p[t-j]
        assert d>=3 and all(p[t]>0 for t in range(2,min(e,cutoff)+1))
        cost=0
        for t in range(e+1,cutoff+1):
            cost+=p[t-e-1]
            assert p[t]>cost,(i,t)
        # untilted variance V_0/N
        alpha=F(-sum(v*((j+1)**3-j**3) for j,v in enumerate(c)),36*A**3)
        assert F('.0067')<=alpha and alpha+F(D(a,b),12*A**2*1400)<=F('.024')
    print("Profiles, strict low differences and untilted variance passed")
    print("Finite cases",cases)


def local_checks():
    for top,b in [(1,'.148'),(2,'.112')]:
        for a in range(0,top*UNIT,8):
            m,p,_=family(a,a+8,False)
            assert F(p.lo*SCALE,m.hi*m.hi)>F(b)
    assert 6*F('.148')*F('.0067')*1400>8
    assert 6*F('.112')*F('.0067')*1400>6
    assert F('.50')-F('1.20')*F('.42')**2>F('.28')
    certify(1,2048,1,45,56,10)
    certify(2,3072,2,45,62,25)
    certify(4,768,4,30,57,68,True)
    certify(1,5120,1,42,None,38)
    for args in [(8,45,56,10,True),(6,45,62,25,False),(28,30,57,68,False),(40,28,72,132,False)]:
        local(*args)
    assert sum(integral_tail(12,F('.18'),j) for j in (0,4))<F('1e-6')


def constants():
    lo=16*atan(F(1,5),14)-4*atan(F(1,239),7)
    hi=16*atan(F(1,5),15)-4*atan(F(1,239),6)
    assert F('1.644934066848')<lo*lo/6 and hi*hi/6<F('1.644934066849')
    a,b=exp_bounds(F('.001'))
    assert F('.999000499833')<a and b<F('.999000499834')
    assert 2*ex(16)/(1-ex(32))<F(1,4000000)
    # Integral of each envelope over [16,infinity).
    c=ex(16)/(1-ex(16))**2
    y2=16**2+2*16+2
    y3=16**3+3*y2
    y4=16**4+4*y3
    assert c*y2<F('.0001')
    assert c*(2*y2+y3)<F('.001')
    assert c*(6*y2+y4)<F('.02')
    assert 16**2*ex(16)/(1-ex(16))**2<1
    for M,u,e in [(700,1,25),(350,2,40),(175,4,80),(87,8,130),(43,16,180),(35,32,160)]:
        err=(F('1.05')+log(M)/2+3*log(1/(1-ex(F(u,30)))))/M
        assert err<F(e,1000),(M,float(err))
    print("Table constants and positive-axis errors passed")


def tails():
    compact=0
    for a,b,g in [(42,50,310),(50,75,440),(75,100,550),(100,150,720),
                  (150,200,680),(200,300,980),(300,500,1400),(500,6400,1600)]:
        compact+=27*ex(F(g,100))*F(b-a,100)*(1+F(101*b,10000))
    assert compact<F('.44')
    assert PU/35+F('1.01')*PU**2/2<6
    for M,c in [(700,55),(350,65),(175,130),(87,225),(43,380),(35,500)]:
        assert 6*root(10*M)*M*M*ex(F(c*M,1000))<F('.025'),(M,c)
    E=8
    assert root(E)*(integral_tail(2,F('.42')*E,0)+F('.384')*E*integral_tail(2,F('.42')*E,4))<F('.001')
    N=1400
    assert root(F('.024')*N)*PU*N*(1+F('.05')*PU*N**3)*ex(F('.038')*N)<F('.001')
    print("Contour tails passed")


if __name__=='__main__':
    low()
    local_checks()
    constants()
    tails()
