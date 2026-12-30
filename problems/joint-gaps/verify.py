"""Outward-rounded arithmetic with integer endpoints. Standard Python 3.10+."""
from fractions import Fraction as F
from math import isqrt
if not __debug__:
    raise ValueError("Run with assertions enabled")
S=10**24
def ceildiv(a,b):
    return -((-a)//b)
def box(x):
    return x if isinstance(x,I) else I(x)

class I:
    """Integer endpoints in units 1/S."""
    def __init__(self,a,b=None):
        if b is None:
            x=F(a)*S
            a,b=x.numerator//x.denominator,ceildiv(x.numerator,x.denominator)
        assert a<=b
        self.a,self.b=a,b
    def __add__(self,y):
        y=box(y)
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):
        return I(-self.b,-self.a)
    def __sub__(self,y):
        return self+(-box(y))
    def __rsub__(self,y):
        return box(y)+(-self)
    def __mul__(self,y):
        y=box(y)
        p=(self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b)
        return I(min(p)//S,ceildiv(max(p),S))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=box(y)
        assert y.a>0
        return self*I(S*S//y.b,ceildiv(S*S,y.a))
    def __rtruediv__(self,y):
        return box(y)/self
    def sq(self):
        return self*self
    def root(self):
        assert self.a>=0
        x=isqrt(self.b*S)
        return I(isqrt(self.a*S),x+int(x*x!=self.b*S))
    def bounds(self,d=10):
        t=10**d
        def fmt(x):
            return ('-' if x<0 else '')+str(abs(x)//t)+'.'+str(abs(x)%t).zfill(d)
        return '['+fmt((self.a*t)//S)+', '+fmt(ceildiv(self.b*t,S))+']'

# Alternating arctangent bounds and Machin's identity.
def atan(n):
    x=F(1,n)
    a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(22))
    return I(I(a).a,I(a+x**45/45).b)
pi=16*atan(5)-4*atan(239)
assert 3*S<pi.a<pi.b<4*S

def sinc(z):
    t=(pi*z).sq()
    assert 0<=t.a<=t.b<S
    y=term=I(1)
    for k in range(1,13):
        term=-term*t/((2*k)*(2*k+1))
        y=y+term
        if k==11: lower=y.a
    return I(lower,y.b)

def verify(radius,den,lo,hi,quad,margin):
    m=256
    r,p=I(radius),I(F(1,den))
    d=[I(F(m-i,m)) for i in range(m)]
    b=[sinc(x*r) for x in d]
    a=b[0]
    v=[I(F(4*i-2,m*m)) for i in range(m)]
    c=[None]+[1/(4/d[i]-2-2*b[i].sq()+(I(lo) if 2*i<=m else I(hi)))
               for i in range(1,m)]
    J=I(2)
    low=high=quadvar=loss=I(0)
    for i in range(1,m):
        J+=v[i]*((4/d[i]-2)*c[i].sq()-2*c[i])
        h=v[i]*(b[i]*c[i]).sq()
        if 2*i<=m: low+=h
        else: high+=h
        loss+=v[i]*c[i].sq()*(1-a*d[i].sq()).sq()
    if quad is not None:
        pairs=0
        for i in range(1,m//4+1):
            for j in range(i,m//2-i+1):
                k=i+j
                pairs+=1
                w=v[i]*v[j]/(1+int(i==j))
                f=c[i]/d[i]+c[j]/d[j]
                g=f/(4/d[k]-2-2*b[k].sq()+I(quad))
                J+=w*((4/d[k]-2)*g.sq()-2*f*g)
                quadvar+=w*(g*b[k]).sq()
                loss+=w*g.sq()*(1-a*d[k].sq()).sq()
                assert k<=m//2 and 2*k+2*(m-k)==2*m
        assert pairs==4096
    V=low+high+quadvar
    L=(1/a-1)*loss
    U=(((p+(2*p*(1-p)).root())*low).root()+high.root()
       +((p+(14*p*(1-p)).root())*quadvar).root()).sq()
    H=2*(p*a.sq()+2*a*(p*(1-p)*V).root()+U)
    gap=2*a.sq()+2*V-L-H-J
    print('radius',radius,'lower proportion 1/'+str(den))
    for key,x in [('J',J),('V',V),('L',L),('U',U),('margin',gap)]:
        print('  '+key.ljust(7),x.bounds())
    assert gap.a>I(margin).b
    assert gap.b-gap.a < S//10**12
for row in [('1/10',40,'5/2',6,None,'.0122'),
            ('3/20',100,'3/2','11/2',None,'.0208'),
            ('1/5',400,'9/20',5,6,'.0024'),
            ('1/4',100000,0,3,'1/5','.0012')]:
    verify(*row)
print('All margins are strictly positive.')
