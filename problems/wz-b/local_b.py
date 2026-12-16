"""Small coefficients, variances and local integral checks for WZ family B."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import sys
# Shared exact enclosures developed in the companion super Narayana work.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'super-narayana'/'unimodality'))
from core import local
from bounds import exp_bounds,exp_upper,tail,PL,PU
from local import certify
if not __debug__:raise RuntimeError('Enable assertions')


def low():
    assert PU**2*40**2/3<5264
    p=[1]+[0]*5264
    for j in range(2,51):
        for i in range(j,len(p)):p[i]+=p[i-j]
    for i in range(601,len(p)):
        assert p[i]>=sum(p[:i-600])
    print('low through 5264')


@lru_cache(None)
def f(x):
    if x==0:return F(1),F(1)
    a,b=exp_bounds(x)
    return x*x*a/(1-a)**2,x*x*b/(1-b)**2


def variance():
    # u <= 1, elementary derivative via -f'/y = B/A^2
    from local import family, UNIT, SCALE
    for a in range(0,2*UNIT,8):
        m,p,_=family(a,a+8,False)
        assert F(p.lo*SCALE,m.hi*m.hi)>F('.112')
    for b in (F(1,12),F(1)):
        assert F('.056')*600*b*(7-7*b+2*b*b)>18
    # 1 <= u <= 3, beta=k/M and gamma=n/M, nu=k/m <= .5.
    for start,end,E in [(100,200,18),(200,300,38)]:
        for u in range(start,end,5):
            for b in range(50):
                a=F(u+5,100)*F(b+1,100)
                g=F(u,100)*F(99-b,100)
                t=exp_upper(g)
                test=f(a)[0]-max(0,8*t/(1+t)**2-1)*f(g)[1]-F('.005')
                assert test*max(50,b*6)>=E,(u,b,float(test*max(50,b*6)))
        print('variance lower',E)
    # nu >= .5 via K; high tilt and beta >=2 via a prefix of the odd product.
    for x,c in [(1,'.144'),(2,'.796'),(3,'1.65')]:
        assert PL**2/3-2*tail(x)[1]+tail(2*x)[0] > F(c)
    assert PL**2/3-tail(2)[1]-tail(4)[1]/2-F(1,40)>F('1.5')
    # u >=3, nu <= .5, beta <= 2. Odd-term displacement <= .01.
    # -f' <= .4 follows from y/6 for y<=2.4, and a simple mesh.
    for i in range(240,1000):
        a,b=F(i,100),F(i+1,100)
        t=exp_upper(a)
        assert f(a)[1]*((1+t)/(1-t)-2/b)<F('.4')
    assert f(10)[1]*(1+exp_upper(10))/(1-exp_upper(10)) < F('.4')
    t=exp_upper(F('1.5'))
    bound=1-F(4,72)*F('1.02')*F('2.02')-F('.01')-(8*t/(1+t)**2-1)*f(F('1.5'))[1]
    assert bound>=F('.68'),float(bound)
    for i in range(400):
        a,b=F(i,100),F(i+1,100)
        assert 6*f(a)[1]**2+b*b*f(a)[1]<7
    assert 6*f(4)[1]**2+16*f(4)[1]<7
    assert 14*F('.4')**2/(24*F('.68'))<F('.17')
    assert F(4,6)/F('.68')<F('1.20')
    assert 6*PU**2/3+26+F(20,40)<47
    assert 2*47*F('.3')**2/(24*F('1.6'))<F('.23')
    assert 2*PU**2/6 / F('1.6')<F('2.10')
    print('high variance and moment checks passed')


if __name__=='__main__':
    low()
    variance()
    certify(3,3*1024,3,40,62,50)
    certify(4,615,4,32,56,65,True)
    certify(6,512,6,27,56,100,True)
    for args in [(18,40,62,50,True),(18,32,56,65,False),(38,27,56,100,False),
                 (34,33,67,120,False),(60,27,73,210,False)]:
        local(*args)
