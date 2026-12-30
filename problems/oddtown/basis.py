"""Exact arithmetic for Section 4 of Supersaturation for Oddtown."""
from fractions import Fraction as F
from math import comb

def logbounds(x):
    x = F(x)
    if x < 1:
        a,b = logbounds(1/x)
        return -b,-a
    if x > 2:
        a,b = logbounds(x/2)
        c,d = logbounds(2)
        return a+c,b+d
    t = (x-1)/(x+1)
    a = 2*sum(t**i/i for i in range(1,61,2))
    return a,a+2*t**61/(61*(1-t*t))

def g(x):
    p = (1-x)/2
    lo1,hi1 = logbounds(p)
    lo2,hi2 = logbounds(1-p)
    return -p*hi1-(1-p)*hi2, -p*lo1-(1-p)*lo2

def u(h):
    return F(1,5)-F(155,6*(12*max(4,2**(h-1)))**2)

def ent_check():
    assert g(F('.76')**3)[0] > F('1.61')*g(F('.76'))[1]
    assert u(8) > F('.1999')
    for h,l in ((8,F('.65')), (9,F('.5'))):
        a = F('.76')+F('.1999')/(5*l*l)
        clo,chi = (2*t/F('.72') for t in logbounds(F(25,7)))
        value_lo = F('.61')*logbounds(12*2**(h-1)*l)[0]+2*logbounds(3*l/8)[0]-chi*(1-a**3)
        derivative_lo, derivative_hi = (
            F('2.61')-c*6*a*a*(a-F('.76')) for c in (chi,clo))
        if h == 8:
            assert value_lo > F('.060') and derivative_lo > 0
        else:
            assert value_lo > F('.344')
            assert F('-.262') < derivative_lo < derivative_hi < 0
            assert value_lo + derivative_lo*logbounds(2)[1] > 0

def mass_check():
    a = F('.12')
    v = F('.66')
    d = (a-F(1,12))*(9+v/12)**2
    for c,e in (
        ((12+v)**2/10,F(5,2)),
        (12+6*v+v*v/12,3)):
        value = a*(12+v)**2 - c - (e-2+F(25,12))/16
        assert value - d > F('.037')
    for v in (F(0),F('.66')):
        assert 2*a*(12+v)-6-v/6-2*(a-F(1,12))*(9+v/12)/12 < 0
    for v in (F('.66'),F(8)):
        assert 2*(a-F('.1'))*(12+v)-2*(a-F(1,12))*(9+v/12)/12 > 0
    for v in (1/a,12):
        assert F('.28')+F('.18')*v-F('.0144')*v*v > 0


f = F(6,5)
def gap(R,B):
    return (F(11,24)*R*R - 2*R)/((R+2)*B)**2

def beats(A,b,L,V):
    assert L > 0 and b > 0 and V >= 0
    if A >= b/L**2:
        return 4*A*b > V**2
    return A*L+b/L > V

def exceeds(R,h,k,j,z,V,B=None,L=F(1),umin=None):
    B = B if B else max(4,2**(h-1))
    lo = umin if umin else f-1-gap(R,B)
    A = F(j) - f*k/R - (1-f*z)**2
    b = f*lo*z**2
    return beats(A,b,L,V)

def h_one():
    a = F(9,8)
    assert exceeds(14,1,16,2,a,F('.72'),umin=F('.171'))
    assert F('.72')>F(1,2)+F(3,16)
    for R,c4,c8 in [(11,723,741),(12,735,755),(13,745,766)]:
        r=R+2
        assert exceeds(R,1,r,2,a,F(c4,1000),B=4)
        assert F(c4,1000)>F(3,r)+F(2*r,4*r+1)
        assert exceeds(R,1,r,2,a,F(c8,1000),B=8)
        assert F(c8,1000)>F(3,r)+F(1,2)
    for k,cut,C in [(11,799,11),(12,708,10)]:
        assert exceeds(10,1,k,2,a,F(cut,1000))
        assert F(cut,1000) - F(C,24) > F(1,4)
    print("Checked h = 1 and the unit-row bounds.")

def logs():
    def lo(x): return logbounds(x)[0]
    def hi(x): return logbounds(x)[1]
    assert F('.171')>f*F('.37')**2 and hi(F(100,37))<1
    assert F('.478')*lo(F(32,3)) > 1
    for R,h,cap,base,slope in [(32,6,'4.35','4.56','.33'),(14,10,'7.26','7.33','.60')]:
        r=R+2
        term=hi(F(2*r,3))
        assert F(3,r)+2*f/R*term < F(slope)<lo(2)
        bound=F(3,2)+F(3*h-3,r)+(2*f*h/R)*term
        bound+=F(1) if R==32 else F('.001')*term
        assert bound < F(cap) < F(base) < h*lo(2)+lo(F(3,2))
    assert f-1-F(11,24*128**2)>F('.1999')
    assert F('.344')-F('.262')*hi(2)+6*F('.61')*lo(2)+F('2.61')*lo(F(13,12))-4*hi(2)>0
    print("Verified generating-function and entropy estimates.")

def large_R():
    assert exceeds(32,5,42,2,1,F('.56'),umin=F('.171'))
    assert F(36,68)<F('.53')
    lower=[585,449,305,926,836,732,610,457]
    upper=[563,313,172,876,480,262,143,77]
    for h,(lo,hi) in enumerate(zip(lower,upper),2):
        j=2 if h<=4 else 3
        umin=F('.2')-F(11,24*max(4,2**(h-1))**2)
        assert exceeds(14,h,14+2*h,j,1,F(lo,1000),umin=umin)
        for r in range(16,34):
            K=r+2*h-2
            L=K if j==2 else F((K+2)**2,4)
            assert L <= F(hi,1000)*r*2**(h-1)
        assert hi<lo
    print("Verified the eight columns for 14 <= R <= 31 and the R >= 32 comparison.")

def low_words(j,k,C):
    return sum((j-w)*sum(comb(C,i)*comb(k-C,w-i) for i in range(1,w+1,2))
               for w in range(1,j))

def enumerate_ranks():
    left=[]
    for R in range(10,14):
        rho=f/R
        count=0
        for h in range(2,9 if R==10 else 15):
            S=(R+2)*2**(h-1)
            L=F('.65') if R==10 and h==8 else F(1)
            for k in range(R+1,R+2*h+1):
                for C in range(1,k+1):
                    if C*rho<1 or (k-C)%2:
                        continue
                    count+=1
                    tests=[(j,low_words(j,k,C)) for j in range(2,8)]
                    tests.append((3-rho*(k-C),2*C))
                    if not any(exceeds(R,h,k,j,z,F(U,S),L=L)
                               for j,U in tests for z in (1,F(9,8),f,F(4,3))):
                        left.append((R,h,k,C))
        print("R =",R,"examined",count,"tuples.")
    print("Remaining tuples (R, h, k, C)",left)
    assert left==[(10,4,18,10)]
    assert exceeds(10,4,18,F('2.88'),F(9,8),F(81,96))
    cases=[(i,j) for i in range(11) for j in range(9) if
           (i+j)%2 and i*(9-j)+(10-i)*j < 19]
    assert cases==[(0,1),(1,0),(9,8)]
    assert sum(comb(10,i)*comb(8,j) for i,j in cases)==28 < 96*F('.37')
    print("Final tuple excluded by the low-weight count.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    h_one()
    mass_check()
    ent_check()
    logs()
    large_R()
    enumerate_ranks()
    print("All Section 4 arithmetic checks passed.")
