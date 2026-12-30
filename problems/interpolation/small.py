"""Exact algebraic examples for four through seven nodes (SymPy 1.14).

The resultants only suggest an algebraic point. We certify existence in
the chamber, the derivative tests, and the degree of the value by
separate exact operations. No decimal data or estimates are read.
"""
import sympy as s
from math import comb


def criterion(n):
    """Eliminate T and U and return J as a rational function of Q."""
    m = (n-2)//2
    t = s.Symbol("t")
    q = s.symbols("q:"+str(m))
    Q = t**(2*m)+sum(c*t**(2*j) for j,c in enumerate(q))
    P = s.Poly(t**(n%2)*(t**2-1)*Q, t, domain=s.QQ.frac_field(*q))
    T = s.invert(P.diff(), P)
    assert (P.diff()*T).rem(P) == 1
    B = P.diff()*T-P*T.diff()
    C = B.integrate()
    return q, s.factor(C.eval(1)-C.eval(-1))


def irreducible(f, prime):
    h = f.set_domain(s.ZZ).set_modulus(prime)
    return h.degree() == f.degree() and h.is_irreducible


def example(n, left, degree, prime):
    q, J = criterion(n)
    m = len(q)
    z = q[-1]

    def Z(expr):
        return s.Poly(expr,z,domain=s.QQ)

    dJ = [s.cancel(s.diff(J,c)).as_numer_denom() for c in q]
    if m == 1:
        f = Z(dJ[0][0]).primitive()[1]
        num, den = Z(z), Z(1)
    else:
        # Extract a candidate z polynomial and q[0] = num(z)/den(z).
        seq = s.subresultants(dJ[0][0],dJ[1][0],q[0])
        f = max((p for p,_ in Z(seq[-1]).factor_list()[1]),key=lambda p:p.degree())
        a,b = s.Poly(seq[-2],q[0]).all_coeffs()
        num, den = Z(-b), Z(a)
    assert f.degree() == degree and irreducible(f,prime)
    low,high = s.Rational(left,10**7),s.Rational(left+1,10**7)
    assert f.eval(low)*f.eval(high)<0

    # Root in the interval gives one/two distinct roots of Q in (0,1).
    assert -1 < low < high < 0
    if m==2:
        for h in (num*den, (num+den*Z(1+z))*den, (den*Z(z)**2-4*num)*den):
            translated = h.shift(low)
            bound = sum(min(0,v)*(high-low)**i
                        for (i,),v in translated.terms() if i)
            assert translated.nth(0)+bound>0
    c0 = (num*den.invert(f)).rem(f)

    def reduce(poly):
        if m==1:
            return Z(poly).rem(f)
        value = Z(0)
        for c in s.Poly(poly,q[0]).all_coeffs():
            value = (value*c0+Z(c)).rem(f)
        return value

    for a,b in dJ:
        assert reduce(a).is_zero and not reduce(b).is_zero
    a,b = J.as_numer_denom()
    j = (reduce(a)*reduce(b).invert(f)).rem(f)
    # Multiplication by J in the power basis modulo f.
    t = s.Symbol("t")
    columns = [j]
    for _ in range(1,degree):
        columns.append((columns[-1]*Z(z)).rem(f))
    V = s.Matrix([[p.nth(k) for p in columns] for k in range(degree)])
    g = s.Poly(V.charpoly(t).as_expr(), t,domain=s.QQ).primitive()[1]
    assert g.degree() == degree and irreducible(g,prime)
    assert degree<=sum(2**i*comb(m,i)*comb(n-2,m-i) for i in range(m+1))
    print(n, degree, prime)
    print("z", f.as_expr())
    print("M", g.as_expr())



if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    for case in [(4,-1854721,3,13), (5,-4049108,4,11),
                 (6,-6368269,20,103), (7,-8747894,27,29)]:
        example(*case)
