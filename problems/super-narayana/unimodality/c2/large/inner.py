"""Local integral bounds in the large-l regime."""
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from core import attenuation
from local import certify, UNIT
from bounds import exp_upper, PL, PU, sqrt_upper

if not __debug__:
    raise RuntimeError('Enable assertions')


def low():
    n=1112
    assert PU**2*2*13**2/3<n
    p=[1]+[0]*n
    for i in range(2,32):
        for _ in range(2):
            for j in range(i,n+1):
                p[j]+=p[j-i]
    for j in range(130,n+1):
        assert p[j] > 4*sum(p[:j-130])+2*max(p[:j-129]),j
    print('low through',n)


def integrate(E,c,C,D,s,L,B=135):
    E,c,C,D,s,L,B=[F(t,100) for t in (E,c,C,D,s,L,B)]
    assert 2*E*s*s>=4
    # For each cell in E, extend the signed bound only as far as needed.
    best=10
    for i in range(18):
        E1=E*F(11,10)
        total=0
        for a in range(1200):
            u,v=F(a,100),F(a+1,100)
            z=max(-B,F('.95')-B*(D*v**3+L*v)**2/(4*E))
            if z>=0:
                if v<=2:total+=z*attenuation(C*v*v)[0]
            elif i==17 or u*u<=2*E1*s*s:
                total+=z*attenuation(c*u*u)[1]
        best=min(best,total/100-F(1,10**6))
        E=E1
    print('integral lower bound',float(best))
    return best


def local():
    certify(F(15,4),820,4,37,53,41,True)
    certify(F(9,2),768,5,30,53,53,True)
    certify(6,615,6,23,56,82,True)
    certify(F(15,2),461,8,23,55,110,True)
    certify(9,410,9,19,55,135,True)


if __name__=='__main__':
    low()
    local()
    for args in [(465,40,62,50,100,135),(465,37,53,41,80,160),
                 (700,30,53,53,75,160),(1000,23,56,82,60,160),
                 (1300,23,55,110,45,160),(1700,19,55,135,40,160),
                 (1700,25,75,160,40,160)]:
        assert integrate(*args)>F('.57' if args[0]==465 else '.35')
