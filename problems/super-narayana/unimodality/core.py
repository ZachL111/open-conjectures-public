"""Exact lower bounds for the rescaled local integrals and low-index test."""
from fractions import Fraction as F

def attenuation(x):
    # Bound exp(-x) by powers of 1-x/N and (1+x/N)^-1.
    n=4096
    scale=10**14
    lo=(scale*(1-x/n)).__floor__()
    hi=(scale/(1+x/n)).__ceil__()
    if lo<0:
        raise ArithmeticError(x)
    for _ in range(12):
        lo=lo*lo//scale
        hi=-(-hi*hi//scale)
    return F(lo,scale),F(hi,scale)


def local(E,c,C,d,small):
    c=F(c,100)
    C=F(C,100)
    d=F(d,100)
    total=0
    for j in range(1200):
        a,b=F(j,100),F(j+1,100)
        v=F(999,1000)-d*d*b**6/(2*E)-F(101,100)*d*b**4/E
        if v>=0:
            t=v*attenuation(C*b*b)[0] if b<=2 else 0
        else:
            alt=1+F(101,100)*(d*b**4/E if small else F(51,100)*b*b/E)
            t=max(v,-alt)*attenuation(c*a*a)[1]
        total+=t
    # Beyond 12 bound by the tangent exponential and (t/12)^4.
    lower=total/100-F(1,10**6)
    if lower<=F(54,100):
        raise ArithmeticError(float(lower))
    print('normalized local lower bound',E,float(lower))


def low():
    p=[1]+[0]*2057
    for a in range(1,len(p)):
        for i in range(a,len(p)):
            p[i]+=p[i-a]
    for j in range(1,len(p)):
        if p[j]-p[j-1] < int(j>=2)+(3*p[j-201] if j>=201 else 0):
            raise ArithmeticError(j)
    print('low coefficients through',len(p)-1)


if __name__=='__main__':
    low()
    local(28,40,62,50,True)
    local(25,23,56,82,False)
    local(60,18,56,135,False)
    local(67,27,73,210,False)
