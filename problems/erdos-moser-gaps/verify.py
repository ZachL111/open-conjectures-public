"""Supplementary checks of the asymptotic proof. No third-party packages."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from math import comb

def moments(a, n):
    """Sum of j^s z^j for z=a/(1+a), using falling factorials."""
    out = [a]
    # j^s expressed in the falling-factorial basis
    row = [Q(1)]
    fact = Q(1)
    fn = [Q(1)]
    for s in range(1, n + 1):
        nxt = [Q(0)] * (s + 1)
        for i, v in enumerate(row):
            nxt[i + 1] += v
            nxt[i] += i * v
        row = nxt
        fact *= s * a
        fn.append(fact)
        out.append((1 + a) * sum(v * b for v, b in zip(row, fn)))
    return out

def expansion(a, n):
    # Sparse bivariate polynomials have keys (degree in T, degree in j).
    M = moments(a, 2*n + 2)
    F = [{1: Q(1)}]
    E = [{(0, 0): Q(1)}]       # exp(jT - F J_j)
    G = [{}]                    # its exponent
    for s in range(1, n + 1):
        g = {}
        for i, poly in enumerate(F):
            for j, v in poly.items():
                g[j, s-i+1] = -v / (s-i+1)
        G.append(g)
        terms = {}
        # s E_s = sum_{r=1}^s r G_r E_{s-r}, initially with f_s=0.
        for r in range(1, s+1):
            for (i,j), u in G[r].items():
                for (k,l), v in E[s-r].items():
                    key = i+k, j+l
                    terms[key] = terms.get(key, 0) + Q(r,s)*u*v
        poly = {}
        for (i,j), v in terms.items():
            poly[i] = poly.get(i, 0) + v*M[j]/M[1]
        F.append(poly)
        for i, v in poly.items():
            G[s][i,1] = -v
            terms[i,1] = -v
        E.append(terms)
        assert all(1 <= i <= s for i in poly)
        for i in poly:
            assert sum(v*M[j] for (k,j),v in terms.items() if k==i) == 0
        # Derivative at zero after multiplication by the denominator.
        assert sum(F[s-r].get(1,0)*M[r+1]/(r+1) for r in range(s+1)) == 0
    assert F[1] == {1: -(2*a+1)/2}
    assert F[2][1] == -a*a-a-Q(1,12)
    return F

def dec(r):
    return D(r.numerator)/D(r.denominator)

def diagnostic(a, F):
    # Numerical comparison, separate from the exact checks above.
    with localcontext() as ctx:
        ctx.prec = 70
        lam = (1+1/dec(a)).ln()
        coeff = [sum(dec(c)*lam**i for i,c in p.items()) for p in F]
        for m, h in ((8192,1),(8193,2),(32770,7)):
            x = D(h)/m
            U = sum(c*x**j for j,c in enumerate(coeff))
            assert U > lam*D('0.99')
            # Omitted terms begin at 800. They are bounded by exp(-U*j).
            ratio = (-U).exp()
            assert ratio**800/(1-ratio) < D('1e-60')
            observed = sum(((1-j*x).ln()*U/x).exp() for j in range(1,800))
            assert abs(observed-dec(a)) < D('1e-36')
    return 3

def count(A, d):
    # For a monomial x^i y^j in a transformed polynomial, its T-degree
    # is <= 2*d+i+j. This follows from deg f_s <= s+1 and total degree <= d.
    rows = 0
    for j in range(-d,d+1):
        top = -j if j >= 0 else -A*j
        # Sum (2*d+1+i+j) over i=-d,...,top.
        rows += (d+top+1)*(3*d+2+top+2*j)//2
    return rows, comb(d+4,4)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Verification requires assertions")
    cases = [Q(1,5), Q(1,2),Q(2,3),Q(1),Q(3,2),Q(2),Q(3)]
    n = 12
    total = sum(diagnostic(a, expansion(a,n)) for a in cases)
    print(f"Exact expansion and derivative checks through order {n} for {len(cases)} multipliers")
    print(f"Numerical normalized-sum checks passed for {total} test points")
    for A in (2,3,4,8):
        d = 16
        while count(A,d)[0] >= count(A,d)[1]:
            d *= 2
        rows, cols = count(A,d)
        print(f"A={A}, d={d}, at most {rows} conditions on {cols} coefficients")
