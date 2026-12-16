"""Rigorous local ratio inequalities via scaled integers."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

SCALE = 10**14
UNIT = 1024

class I:
    def __init__(self, lo, hi):
        if lo > hi:
            raise ArithmeticError('bad interval')
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        return I(self.lo + other.lo, self.hi + other.hi)

    def __mul__(self, other):
        if min(self.lo,other.lo) < 0:
            raise ArithmeticError('requires nonnegative factors')
        return I(self.lo*other.lo//SCALE, -(-self.hi*other.hi//SCALE))

    def __truediv__(self, other):
        if self.lo < 0 or other.lo <= 0:
            raise ArithmeticError('nonpositive divisor')
        return I(self.lo*SCALE//other.hi, -(-self.hi*SCALE//other.lo))

    def __repr__(self):
        return str((self.lo/SCALE,self.hi/SCALE))


def powers(a,b):
    return I(a*a*SCALE//UNIT**2,-(-b*b*SCALE//UNIT**2))


@lru_cache(None)
def values(i, trig):
    # The three Taylor series with either alternating or positive signs.
    # From term 41 onwards the geometric ratio in absolute value is < 1/2.
    if abs(i)>10*UNIT:
        raise ValueError(i)
    out=[]
    for series, offset in enumerate((2,4,5)):
        v=0
        for j in reversed(range(41)):
            mult=(1 if series==0 else j+1)
            v=F(mult,factorial(2*j+offset)*(3 if series==2 else 1)) + v*F((-1 if trig else 1)*i*i, UNIT**2)
        out.append((v*SCALE).__floor__())
    return out


def family(a,b,trig):
    lo=values(a,trig)
    hi=values(b,trig)
    res=[]
    for j in range(3):
        if trig:
            r=-(-(b-a)*SCALE//(2*UNIT*(6,80,1440)[j]))
            res.append(I(max(0,min(lo[j],hi[j])-r-1), max(lo[j],hi[j])+r+2))
        else:
            res.append(I(lo[j]-1,hi[j]+2))
    return res


def certify(ymax,tmax,vmax,lower,upper=None,phase=None,linked=False):
    # linked means t=y*s, and the second variable is s instead of t.
    stack=[(0,ymax*UNIT,0,tmax)]
    count=0
    while stack:
        a,b,c,d=stack.pop()
        m,p,f=family(a,b,False)
        if linked:
            u,r,z=family(a*c//UNIT, -(-b*d//UNIT),True)
            y=I(SCALE,SCALE)
            v=powers(a,b)
        else:
            u,r,z=family(c,d,True)
            y=powers(a,b)
            # vmax is a length bound, while powers expects grid indices.
            v=powers(vmax*UNIT,vmax*UNIT)
            if not (v.lo <= vmax*vmax*SCALE <= v.hi):
                raise ArithmeticError('unlinked length scale')
        t=powers(c,d)
        den=p*(y*m+t*u)
        if den.lo:
            C=m*(y*p*u+t*m*r)/den
            D=v*m*(y*f*u+t*m*z)/den
        elif u.lo:
            r1=m*m*r/(p*u)
            C=I(min(u.lo,r1.lo),max(u.hi,r1.hi))
            D=I(0,max((v*f*u/p).hi,(v*m*m*z/(p*u)).hi))
        else:
            C=D=I(0,10*SCALE)
        if C.lo*100>=lower*SCALE and (not upper or C.hi*100<=upper*SCALE) and (not phase or D.hi*100<=phase*SCALE):
            count+=1
        elif max(b-a,d-c)==1:
            raise ArithmeticError((a,b,c,d,C,D))
        elif (b-a)*tmax>=(d-c)*ymax*UNIT and b-a>1 or d-c==1:
            i=(a+b)//2
            stack.extend([(a,i,c,d),(i,b,c,d)])
        else:
            i=(c+d)//2
            stack.extend([(a,b,c,i),(a,b,i,d)])
    print('Ratio bounds',lower,upper,phase,'verified in',count,'boxes')


if __name__=='__main__':
    certify(3,3*UNIT,3,40,62,50)
    certify(1,9*UNIT//2,3,42,None,150)
    certify(2,3*UNIT,2,45)
    certify(2,5*UNIT,2,30)
    certify(F(3,2),5*UNIT,2,42)
    certify(6,615,6,23,56,82,True)
    certify(9,359,9,18,56,135,True)
