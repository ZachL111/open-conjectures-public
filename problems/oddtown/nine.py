"""Exact checks for Appendix A. Run with assertions enabled."""
from fractions import Fraction as F
from math import comb
from runpy import run_path
from pathlib import Path

_helpers = run_path(str(Path(__file__).with_name("basis.py")))
logbounds = _helpers["logbounds"]
g = _helpers["g"]

def setup():
    def v(x):
        y = 11+x
        return y*y/8 - min(y*y/9,11+6*x+x*x/9)
    assert v(F(11,16)) > F('1.897')
    assert v(F(11,16))-F(9,64) > F('1.75')
    assert min(v(F('.5')),v(F('.75')))-F(1,64)>F('1.897')
    assert F(32,9)*(F('.75')-F(11,16))>F(9,64)
    assert F(81,4)/(11*128)**2 < F('.00002')

def odd_polynomial():
    # Q(z)=zR(z^2). Q' vanishes only at z^2=.36,.75.
    def R(z):
        return F('2.7')-F('3.7')*z+2*z*z
    for t in [F('.36'),F('.75')]:
        assert F('2.7')-F('11.1')*t+10*t*t==0
        assert t*R(t)**2 < 1
    assert R(F(1))==1
    q=[F(1),F('2.7'),0,F('-3.7'),0,F(2),0]
    poly=[(i+2)*a-F('3.98')*(q[i-1] if i>0 else 0) for i,a in enumerate(q)]
    a=F(1,4)
    vals=[sum(poly[i]*comb(i,b)*a**(i-b)*comb(6-i,j-b)
              for i in range(7) for b in range(min(i+1,j+1))) for j in range(7)]
    assert all(v>0 for v in vals[:3]) and all(v<0 for v in vals[3:])
    assert logbounds(a*a*(1+a*R(a*a))/2)[0]+F('3.98')*(1-a)>0

def entropy():
    assert g(F(3,4)**3)[0] > F('1.5959')*g(F(3,4))[1]
    for h,l in [(9,F('.449')),(8,F('.677'))]:
        x=F('.75')+2*F('.12498')/(9*l*l)
        derivative=F('2.5959')-6*F('3.98')*x*x*(x-F('.75'))
        value=F('.5959')*logbounds(11*2**(h-1)*l)[0]+2*logbounds(11*l)[0]-9*logbounds(2)[1]-F('3.98')*(1-x**3)
        if h==9:
            assert value>F('.016') and 0<derivative<F('.004')
            assert value+derivative*logbounds(F('.3')/l)[0]>0
        else:
            assert value>F('.004') and derivative>0
            a=F('1.173')
            assert 1408*((3-F(25,8)-(1-F(9,8)*a)**2)*l+F(9,8)*F('.12498')*a*a/l) > 185

def table():
    raw="""
1 11 2 1.211 1.075 7.4
1 11 3 1.498 1.075 14.1
2 12 2 1.164 1.075 12.7
2 13 2 1.111 1.075 10.5
2 13 3 1.436 1.075 25.1
2 13 2.75 1.369 1.075 21.9
2 13 2.5 1.295 1.075 18.5
3 14 2 1.094 1.052 16.4
3 15 2 1.094 .985 11.1
3 15 2.75 1.295 1.075 37
4 16 3 1.333 1.075 80.9
4 17 2.5 1.111 1.075 42
4 17 2.875 1.255 1.075 67
5 19 3 1.211 1.075 119
6 21 3 1.111 1.075 168
7 23 3 1.094 .985 178"""
    checked=[]
    for line in raw.strip().splitlines():
        h,k,j,a1,a2,target=line.split()
        h,k=int(h),int(k)
        j,target=F(j),F(target)
        for lo,hi,a,v in [(0,9,F(a1),F('1.897')),(9,12,F(a2),F('1.75'))]:
            t=target/(2**(h-1))
            A=j-F(k,8)-(1-F(9,8)*a)**2
            b=F(81,8)*a*a*v
            if A<=b/(hi*hi): assert A*hi+b/hi>t
            elif lo and A>=b/(lo*lo): assert A*lo+b/lo>t
            else: assert 4*A*b>t*t
        assert 12*2**(h-1)*(j-1-F(k-9,8))>target
        checked.append((h,k,j,target))
    left=[]
    for h in range(2,8):
        for k in range(10,10+2*h):
            for C in range(8,k+1):
                if C%2!=k%2:continue
                ok=True
                for hh,kk,j,t in checked:
                    if h!=hh or k>kk:continue
                    if j<=2 and t>=C:ok=False
                    if j<=3 and t>=C*(2+k-C):ok=False
                    if j<=3-F(k-C,8) and t>=2*C:ok=False
                if ok:left.append((h,k,C))
    assert left==[(2,13,11),(2,13,13),(4,17,9),(4,17,11)]

def ends():
    for C in (9,11):
        assert [(i,l) for i in range(C+1) for l in range(18-C) if
                (i+l)%2 and i*(18-C-l)+(C-i)*l < C*(19-C)-67]==[(0,1),(1,0),(C,17-C)]
    for y in (F(11),F(12)):
        assert F('12.55')**2/13+F('5.1')*(2*y-13)>4*(y*y/9+F(1,64))
    y=11+F(11,16)
    assert y*y/9-3*y+F(1,64)<-F('19.8')
    for b,C in ((F('1.5'),10),(F('.75'),11)):
        target=F(C,2)+3+F(1,9)-F('6.6')+F('6.6')*b
        assert 4*(1+b/3)*F('14.52')*b>target*target

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions enabled")
    setup()
    odd_polynomial()
    entropy()
    table()
    ends()
    print("All R=9 inequalities verified.")
