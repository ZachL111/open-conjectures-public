"""Independent exact local contour ratio checks via Bernstein coefficients."""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

LAST = 19
SCALE = 3*factorial(2*LAST+5)
assert LAST % 2 == 1 and 4*81 < (2*LAST+3)*(2*LAST+4)


def series(sign, upper, j):
    # Series for A, B, L when sign=1, and U, R, Z when sign=-1.
    out = []
    for i in range(LAST+1):
        den = factorial(2*i+(2,4,5)[j]) * (3 if j == 2 else 1)
        assert SCALE % den == 0
        num = (1 if j == 0 else i+1)*sign**i
        if i == LAST:
            num *= (2*upper if sign == 1 else 1-upper)
        out.append(num*(SCALE//den))
    return out


def product(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def polynomial(*terms):
    total = {}
    for multiplier, poly in terms:
        for index, value in poly.items():
            total[index] = total.get(index,0) + multiplier*value
    return {key:value for key,value in total.items() if value}


def term(a, b=(1,), di=0, dj=0):
    return {(i+di,j+dj):x*y for i,x in enumerate(a) for j,y in enumerate(b) if x*y}


def expressions(upper):
    a,b,l = [series(1,upper,j) for j in range(3)]
    u,r,z = [series(-1,upper,j) for j in range(3)]
    ab,aa,al = product(a,b),product(a,a),product(a,l)
    den = polynomial((SCALE,term(ab,di=1)),(SCALE,term(b,u,dj=1)))
    mag = polynomial((1,term(ab,u,di=1)),(1,term(aa,r,dj=1)))
    phase = polynomial((1,term(al,u,di=1)),(1,term(aa,z,dj=1)))
    return den,mag,phase


@lru_cache(None)
def transform(degree, endpoint):
    # Substitute endpoint*p/(1+p) and clear denominators.
    n, d = F(endpoint).numerator,F(endpoint).denominator
    return [[n**j*d**(degree-j)*comb(degree-j,i-j) for j in range(i+1)]
            for i in range(degree+1)]


def axis(table, endpoint):
    basis = transform(len(table[0])-1,endpoint)
    return [[sum(a*b for a,b in zip(row,v)) for v in basis] for row in table]


def prove(poly,y,t,linked=False,strict=False):
    if linked:
        # T=YS, and S uses t as its square-root endpoint.
        poly = {(i+j,j):a for (i,j),a in poly.items()}
    h,w=max(i for i,j in poly),max(j for i,j in poly)
    table=[[poly.get((i,j),0) for j in range(w+1)] for i in range(h+1)]
    table=axis(table,F(t)**2)
    table=axis(list(zip(*table)),F(y)**2)
    if any(min(row)<int(strict) for row in table):
        raise ArithmeticError("Negative or insufficient Bernstein coefficient")
    return (h+1)*(w+1)


def check_series():
    for j,name in enumerate(('U','R','Z')):
        entries=prove(term(series(-1,False,j)),6,0,strict=True)
        print('Positive lower polynomial',name,entries)
    a=series(1,True,0)
    b=series(1,False,1)
    for y,goal in [(1,150),(F(5,4),139),(2,112),(3,70)]:
        bound=polynomial((1000*SCALE,term(b)),(-goal,term(product(a,a))))
        entries=prove(bound,y,0,strict=True)
        print('Variance',y,F(goal,1000),entries)


dl,ml,pl = expressions(False)
du,mu,pu = expressions(True)


def ratio(y,t,v,c,C=None,D=None,linked=False):
    assert 0<y<=9 and 0<t and (t*y if linked else t)<=6
    c=F(c)
    tests=[polynomial((100*c.denominator,ml),(-c.numerator,du))]
    if C is not None:
        tests.append(polynomial((C,dl),(-100,mu)))
    if D is not None:
        if linked:
            upper_phase={(i+1,j):a for (i,j),a in pu.items()}
        else:
            upper_phase=polynomial((v*v,pu))
        tests.append(polynomial((D,dl),(-100,upper_phase)))
    count=sum(prove(p,y,t,linked) for p in tests)
    print('Linked' if linked else 'Box',y,t,v,c,C,D,'entries',count,flush=True)


def check_ratios():
    for row in [
        (1,2,1,45,56,10), (2,3,2,45,62,25), (3,3,3,40,62,50),
        (1,5,1,42,None,38), (1,5,2,42,None,150), (1,F(9,2),3,42,None,150),
        (1,6,2,20,None,1200), (1,6,3,20,None,2700),
        (2,5,2,30), (2,6,2,F(15,2)), (F(3,2),5,2,42),
        (3,F(9,2),3,27,None,100), (3,F(21,4),3,15,None,340),
        (3,F(15,4),3,35), (3,F(5069,1024),3,20), (3,F(5530,1024),3,13)]:
        ratio(*row)
    for y,s,c,C,D in [
        (4,615,32,56,65), (4,768,30,57,68), (6,512,27,56,100),
        (6,615,23,56,82), (9,359,18,56,135),
        (F(15,4),820,37,53,41), (F(9,2),768,30,53,53),
        (F(15,2),461,23,55,110), (9,410,19,55,135),
        (6,410,30,56,82)]:
        ratio(y,F(s,1024),'y',c,C,D,True)


if __name__=='__main__':
    check_series()
    check_ratios()
