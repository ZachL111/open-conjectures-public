"""Rational cross-checks for the numerical inequalities in full.md.

Pi is enclosed by Machin's identity. Exponentials are bounded by alternating
series at small argument followed by directed squaring. No floating-point
arithmetic enters a comparison.
"""
from fractions import Fraction as F
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

S = 10**32


def sqrt_upper(y):
    y = F(y)
    return F(isqrt(y.numerator*S*S//y.denominator)+1, S)


def atan(x, n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))


PL, PU = F("3.14159265"), F("3.14159266")
assert PL < 16*atan(F(1, 5), 10)-4*atan(F(1, 239), 5)
assert PU > 16*atan(F(1, 5), 11)-4*atan(F(1, 239), 4)
assert F("1.6449") < PL**2/6 and PU**2/6 < F("1.645")


def exp_bounds(x):
    """Enclose exp(-x) for nonnegative rational x."""
    x, power = F(x), 0
    assert x >= 0
    while 2*x > 1:
        x /= 2
        power += 1
    a = sum((-x)**j/factorial(j) for j in range(28))
    lo = (a*S).__floor__()
    hi = ((a+x**28/factorial(28))*S).__ceil__()
    for _ in range(power):
        lo = lo*lo//S
        hi = -(-hi*hi//S)
    return F(lo,S), F(hi,S)


def exp_upper(x):
    return exp_bounds(x)[1]


def log_upper(y):
    """Enclose log(y) from above using a range-reduced atanh series."""
    def part(z):
        t = (z-1)/(z+1)
        assert 0 <= t <= F(1,3)
        return 2*(sum(t**(2*i+1)/(2*i+1) for i in range(15))
                  + t**31/(31*(1-t*t)))
    y, k = F(y), 0
    while y > 2:
        y /= 2
        k += 1
    return part(y)+k*part(F(2))


def tail(v):
    """Integral from v to infinity of f, by summing positive terms."""
    v = F(v)
    lo = hi = 0
    for b in range(1,31):
        l,h = exp_bounds(b*v)
        coeff = v*v+2*v/b+F(2,b*b)
        lo += l*coeff
        hi += h*coeff
    hi += (v*v+2*v+2)*exp_upper(31*v)/(1-exp_upper(v))
    return lo,hi


def variance():
    assert PU**2*625/3+F(1,2)<2057
    assert ((2+F(1,200))**5-1)/1200 < F(".0262")
    # The cubic in the untilted variance has derivative 6z^2-2z-1.
    a,b = F(".6076"), F(".6077")
    assert 6*a*a-2*a-1 < 0 < 6*b*b-2*b-1
    assert (2+2*a**3-b-b*b)/12 > F(".12")
    assert F(2,12) + F(1,2400) < F(".168")
    rows = [("1",".144"),("1.04",".160"),("1.15",".210"),
            ("1.4",".348"),("2",".796"),("2.5","1.23"),
            ("3","1.65"),("4","2.35"),("6","3.04")]
    for i,(v,c) in enumerate(rows):
        v,c = F(v),F(c)
        K = PL**2/3-2*tail(v)[1]+tail(2*v)[0]
        assert K > c
        M = max(25,200/F(rows[i+1][0])) if i+1 < len(rows) else F(25)
        assert c*M-2 >= (25 if v<2 else 60 if v<3 else 67)
        if v>=3:
            assert c-2/F(M) >= F("1.6")
    assert tail(4)[1] < F(".484") and tail(5)[1] < F(".251")
    assert 2*(PU**2/6) < F("2.10")*F("1.6")
    assert 6*PU**2/3+26+F(20,25) < F("46.6")
    assert 24*PU**4/90 < 26
    assert 2*F("46.6")*F(".30")**2/(24*F("1.6")) < F(".23")
    print("Variance, third and fourth moment bounds passed")


def integral_tail(a, b, j):
    """Bound integral_{a}^infty t^j exp(-b t^2) by the tangent exponential."""
    a,b = F(a), F(b)
    return exp_upper(b*a*a)*sum(
        F(factorial(j),factorial(j-i))*a**(j-i)/(2*b*a)**(i+1)
        for i in range(j+1))


def intermediate():
    assert sum(integral_tail(12, ".18", j) for j in (0,4)) < F("1e-6")
    a = F("5.29")
    assert a*a < 28
    assert (integral_tail(a, ".42", 0)
            + F("1.515")*integral_tail(a, ".42", 4)/28) < F(".002")
    w = exp_upper(2*PL)
    assert 4*w/((1-w)*(1-w*w)) < F(".01")
    for M,c,t in [(40,".54",".484"),(25,".86",".251")]:
        assert (PL**2/6/F("1.25") - F("1.5")*F(t)
                -(F(1,2)+PU/(8*F(".30")))/M) > F(c)
    for a,b,c in [(".5",1,".18"),("1",2,".64"),("2",16,".83")]:
        a = F(a)
        assert (PL**2/6*a*a/(1+a*a) -
                (log_upper(1+b*b)/2+PU*b/8)/25 -
                6*exp_upper(4)/(1-exp_upper(8))) > F(c)
    print("Local integration tails and large-tilt compact bounds passed")


def outer():
    for M, low, high, c in [
            (200,".620",".456",".145"),(100,".750",".480",".23"),
            (50,"1.080",".520",".49"),(25,"1.250",".590",".55")]:
        assert F(low)-F(high)-(F("1.04")+log_upper(M)/2)/M > F(c)
    assert (min(F(".205"),F(".145")/F(".75"),F(".42")/10*F("2.5")**2)
            - F(".168")*F(".75")**2/2) > F(".142")
    m = 200
    h = F("1.01")
    assert (PU/m**3+h*F("2.02")*PU**2/2)*sqrt_upper(h) < 12
    assert 12*m**4*sqrt_upper(m)*exp_upper(F(".142")*m) < F(".13")
    bound = sqrt_upper(h*m)*(
        F(".5")*(1+6*h)*exp_upper(F(".45")*F(".09")*m)+
        (1+10*h)*exp_upper(F(".30")*F(".09")*F("1.5")**2*m))
    assert bound < F(".02")
    bound = (sqrt_upper(h*m)*(1+h*F("2.5")*F("2.02")*m*m)*
             exp_upper(F(".42")*F(".10")*F("1.5")**2*m))
    assert bound < F(".02")
    assert PU/25+h*PU**2/2 < F("5.2")
    for M,c,b in [(100,".23",".001"), (50,".49",".001"), (25,".55",".045")]:
        assert F("5.2")*sqrt_upper(F("6.6")*M)*M*M*exp_upper(F(c)*M) < F(b)
    assert (4*h*m<=29**2 and F("6.6")*m/2<=26**2 and F("6.6")*m/3<=21**2)
    for b, first, cap in [
            (29,[(".60",".038")],".43"), (26,[(".35",".10")],".34"),
            (21,[(".30",".14"),(".65",".108")],".22")]:
        bound = sum(F("2.01")*exp_upper(F(c)*m*F(a)**2)/(2*F(c)*m*F(a))
                    for a,c in first)
        bound += (F(".5")*F("2.515")*exp_upper(F(".043")*m)
                  + F("14.5")*F("17.16")*exp_upper(F(".080")*m))
        assert b*bound < F(cap)
    for M,c in [(40,".54"),(25,".86")]:
        assert (F("1.51")*sqrt_upper(F("6.6")*M)*exp_upper(F(".09")*F(c)*M)
                /(F(".60")*F(c)*M)) < F(".28")
    assert sum((b-F(a))*sqrt_upper(F("6.6")*25)*(1+h*b)*exp_upper(F(c)*25)
               for a,b,c in [(".5",1,".18"),("1",2,".64"),("2",16,".83")]) < F(".15")
    print("Trapezoid correction, sector and all four outer integral estimates passed")


if __name__ == "__main__":
    variance()
    intermediate()
    outer()
