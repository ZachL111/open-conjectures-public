"""Independent rational integration checks for the common WZ local estimates."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
if not __debug__:raise RuntimeError("Enable assertions")
S=10**25


@lru_cache(None)
def attenuation(v):
    x=v/1024
    assert 0<=x<=F(1,4)
    # Alternating Taylor through degrees 9 and 10, then exact power enclosures.
    z=sum((-x)**i/factorial(i) for i in range(10))
    a=(z*S).__floor__()
    b=((z+x**10/factorial(10))*S).__ceil__()
    assert a>0
    for _ in range(10):
        a=a*a//S
        b=(b*b+S-1)//S
    return F(a,S),F(b,S)


def tail():
    # At t=12+r the integrand is bounded below by -(1+t^4) exp(-.18 t^2).
    w=F(18,100)
    v=24*w
    cost=attenuation(144*w)[1]*(1/v+sum(
        F(factorial(4),factorial(4-j))*12**(4-j)/v**(1+j) for j in range(5)))
    assert cost<F('1e-6')
    return cost


def run(E,s,c,C,D,small=False):
    s,c,C,D=[F(z,100) for z in [s,c,C,D]]
    assert s*s*E>=4
    assert c>=F('.18') and F('1.01')*D<=E
    # Use half the production mesh. Drop positive pieces beyond 2 and
    # retain a possible negative contribution from every later interval.
    total=-tail()
    for i in range(2400):
        t=F(i+1,200)
        coeff=F(999,1000)-D*D*t**6/(2*E)-F(101,100)*D*t**4/E
        if coeff>=0:
            if t<=2:total+=coeff*attenuation(C*t*t)[0]/200
        else:
            if small:
                coeff=max(coeff,-1-F('1.01')*D*t**4/E)
            else:
                coeff=max(coeff,-1-F('1.01')*F('.51')*t**2/E)
            total+=coeff*attenuation(c*F(i,200)**2)[1]/200
    assert total>F('.54'),(E,s,total)
    print('E',E,'s',s,'local lower millionths',int(total*10**6))


if __name__=='__main__':
    for row in [
        (18,100,40,62,50,True),(18,60,32,56,65),(38,50,27,56,100),
        (34,40,33,67,120),(60,30,27,73,210),
        (28,100,40,62,50,True),(25,60,23,56,82),(60,35,18,56,135),(67,30,27,73,210),
        (8,200,45,56,10,True),(6,150,45,62,25),(28,75,30,57,68),(40,42,28,72,132),
        (F('3.8'),200,45,56,10,True),(F('2.9'),150,45,62,25),
        (10,75,30,57,68),(32,50,27,56,100),(35,40,27,73,155)]:
        run(*row)
