"""Exact checks for main.tex. Requires Python 3 and SymPy."""
from math import comb, prod
from random import Random
import sympy as s

if not __debug__:
    raise SystemExit("Run without -O or PYTHONOPTIMIZE. These tests use assertions.")


def g(n):
    return (-n**2+8*n-8)/(16*(n-1)**2)


def algebra():
    r = s.symbols("r1:5")
    t = s.Symbol("t")
    M = lambda k: sum(x**k for x in r)
    F = M(1)/2-t
    S = 2*F**2-M(2)/2+t**2
    shift = lambda expr: sum(s.diff(expr, x)*x*(F-x) for x in (*r,t))
    corrected = shift(S)-3*(F-t)*shift(F)
    cube = sum((x-M(1)/4)**3 for x in r)
    assert s.expand(corrected-cube) == 0
    O,I,B,b = s.symbols("O I B b")
    assert s.expand(cube.subs(dict(zip(r,(O-B,I-b,I+b,O+B))))-
                    3*(I-O)*(b**2-B**2)) == 0
    z,f,c = s.symbols("z f c")
    L = z+f*z**2/2+c*z**3/6
    jet = s.series(L**2/(1+t*L),z,0,4).removeO()
    assert s.expand(jet-z**2-(f-t)*z**3) == 0
    n,m = s.symbols("n m")
    b = (1-m)/(n-1)
    p = m**2+(n-1)*b**2
    obj = 3*p**2-2*(m**3+(n-1)*b**3)
    assert s.cancel(s.diff(obj,m)/s.diff(p,m)-3*(2*m-1)*(m-b)) == 0
    assert s.cancel(obj.subs(m,s.Rational(1,2))-g(n)) == 0


def cubic():
    """A shift with zero raw slope and strictly negative compensated slope.

    Use k*F, k^2*S, k^3*L^(4)(0), with k^2=16*c/(c+2).
    P(k*z) = 1+c*(1+z)^2*(1+2*z). The first critical
    point is z=-2/3. The second is z=-1 and its height cannot be decreased.
    """
    c, z = s.symbols("c z")
    P = 1+c*(1+z)**2*(1+2*z)
    assert s.expand(s.diff(P,z)-2*c*(z+1)*(3*z+2)) == 0
    assert P.subs(z,-1)==1 and s.expand(P.subs(z,-s.Rational(2,3)))==1-c/27
    k2 = 16*c/(c+2)
    # k*coth(a), k*P''(0)/P'(0), k^2*P'''(0)/P'(0) in the original s variable.
    C, D, E = 4*(c+1)/(c+2), s.Rational(5,2), s.Integer(3)
    t = s.Rational(3,2)
    F = C-D
    S = k2-3*D*F-E
    L4 = k2*C-(4*S+3*F**2)*D-6*F*E
    assert s.cancel(t-F-4/(c+2))==0
    assert s.cancel(F**2/k2-s.Rational(1,9)-(17*c**2-236*c+36)/(576*c*(c+2)))==0
    assert s.cancel(F**2/k2-s.Rational(9,64)+(15*c-2)/(32*c*(c+2)))==0
    assert s.cancel(L4-F*S)==0
    corrected = L4-F*S-3*(F-t)*(S-F**2)
    assert s.cancel(corrected+6*(c**2-16*c-4)/(c+2)**3)==0
    assert all(k>0 for k in s.Poly((c**2-16*c-4).subs(c,c+54),c).all_coeffs())


def finite_drive():
    """Check the midpoint identity, drive cutoff and rational estimates."""
    r,p,q,h,n = s.symbols("r p q h n")
    delta = (1-r*r)/2
    F = (1+r*r)/(2*r) - (1-p)/r
    S = 1-3*(1-p)*F/r-(1-3*p+2*q)/r**2
    assert s.cancel(p-r*F-delta)==0
    assert s.cancel(r*r*S-(3*p*p-2*q+delta*(1-3*p)))==0
    for N in range(3,12):
        x = s.Rational(4*(N-1),N**2)
        assert N*(x+x**3/3+x**5/5)/2>s.Rational(11,6)
    assert sum(s.Rational(11,3)**j/s.factorial(j) for j in range(13))>39
    P = n/(4*(n-1))
    R = (n-1)*(n*(P+(1-P)/20)-1)/(n-2)**2
    assert s.cancel(R-s.Rational(1,4)-n*(3*n-4)/(80*(n-2)**2))==0
    assert s.expand(15*(n-2)**2-n*(3*n-4)-12*(n-3)*(n-s.Rational(5,3)))==0
    B = s.cancel(8*(1-3*(r*P+delta)+2*g(n)).subs(n,1+1/h))
    assert s.cancel(B-(7-6*r-12*(1-r*r)+6*h*(1-r)-h*h))==0
    assert B.subs({r:s.Rational(19,20),h:s.Rational(1,2)})==s.Rational(3,100)
    assert B.subs({r:s.Rational(19,20),h:0})==s.Rational(13,100)


def tilted(u,w):
    """Exact eigenvalue derivatives by border inversion, fixing eigenvector[0]=1."""
    n = len(u)
    G, forward, reverse = (s.zeros(n) for _ in range(3))
    for i in range(n):
        j = (i+1) % n
        G[i,j] += u[i]
        G[j,i] += w[i]
        G[i,i] -= u[i]
        G[j,j] -= w[i]
        if i == 0:
            forward[i,j] = u[i]
            reverse[j,i] = w[i]
    one = s.ones(n,1)
    inv = G.row_join(-one).col_join(s.eye(n+1)[0,:]).inv()
    V, C = [one], [s.S.Zero]
    for k in range(1,5):
        rhs = s.zeros(n,1)
        for a in range(1,k+1):
            rhs -= comb(k,a)*(forward+(-1)**a*reverse)*V[k-a]
            if a < k:
                rhs += comb(k,a)*C[a]*V[k-a]
        sol = inv*rhs.col_join(s.zeros(1,1))
        V.append(sol[:n,:])
        C.append(sol[n])
    return G,C


def check(u,w):
    if prod(u)<prod(w):
        u,w = w[::-1],u[::-1]
    n = s.Integer(len(u))
    G,C = tilted(u,w)
    Q = G.charpoly().all_coeffs()[::-1]
    totals = prod(u)+prod(w)
    x = s.Rational(prod(u)-prod(w),totals)
    D = 2*Q[2]*totals/Q[1]**2
    E = 6*Q[3]*totals**2/Q[1]**3 if n >= 3 else 0
    S = 1-3*D+x**2*(3*D**2-E)
    assert S < 1
    if not x:
        assert C[1] == C[3] == 0 and S == C[4]/C[2]
        assert S >= 1/n**2
        return S
    F = 1/x-x*D
    assert C[1] == x*totals/Q[1] and C[1] > 0
    assert S == C[3]/C[1] and F == C[2]/C[1]
    assert F >= 1/n and S >= g(n)
    p = min(F, n/(4*(n-1)))
    m = (1+s.sqrt((n-1)*(n*p-1)))/n
    f = 3*p**2-2*(m**3+(1-m)**3/(n-1)**2)
    # The gap is rational plus a rational multiple of a square root.
    gap = s.expand(S-f)
    rational, radical = gap.as_coeff_Add()
    assert radical == 0 or radical.is_positive
    assert rational >= 0 or s.expand(radical**2) >= rational**2
    if x<1 and n>=3:
        assert F>1/n and S>g(n) and gap != 0
    return S


if __name__ == "__main__":
    algebra()
    cubic()
    finite_drive()
    print("Symbolic checks passed.")
    rng = Random(220408421)
    assert check([2,2],[1,1]) == s.Rational(1,4)
    assert check([1,1],[1,1]) == s.Rational(1,4)
    assert check([13,7],[4,2]) > s.Rational(1,4)
    count = 3
    for n in range(3,11):
        for _ in range(24):
            u = [rng.randint(1,40) for i in range(n)]
            w = [rng.randint(1,40) for i in range(n)]
            check(u,w)
            count += 1
        check(u, u[1:]+u[:1])
        assert check([2]*n,[2]*n) == s.Rational(1,n**2)
        assert check([2]*n,[1]*n) == s.Rational(1,n**2)
        assert check([1]+[n-1]*(n-1),[0]*n) == g(s.Integer(n))
        for scale in (10,100,1000):
            val = check([scale]+[(n-1)*scale]*(n-1),[1]*n)
        count += 7
        print(f"N={n:2d}  two-way sample {float(val): .10f}  infimum {g(n): .10f}")
    assert check([1000]+[6000]*6,[1]*7) < 0
    def sign_test(n,p):
        assert s.Rational(1,n)<p<s.Rational(n,4*(n-1))
        r = n*p-1
        return (n-1)*(1+3*r*r)**2 - 4*(n-2)**2*r**3
    for n,l in [(7,2568),(8,1979)]:
        assert sign_test(n,s.Rational(l,10000))>0
        assert sign_test(n,s.Rational(l+1,10000))<0
    assert sign_test(9,s.Rational(1,6)) == 0
    u,w = [60]+[270]*9,[1]*10
    S = check(u,w)
    G,C = tilted(u,w)
    F = C[2]/C[1]
    assert 1616 < 10000*F < 1617 and -42 < 10000*S < -41
    count += 1
    print(f"Ten-state example: F={float(F):.10f}, S={float(S):.10f}")
    # At N=10 hold the Fano factor at 13/81. These rational endpoints
    # bracket exact equality for four positive reverse rates by continuity.
    v = s.Rational(13,81)
    for k in range(1,5):
        eta = s.Rational(1,10**k)
        for sign in (-1,1):
            mass = s.Rational(1,3)+sign*eta
            u,w = [1/mass]+[9/(1-mass)]*9,[eta]*10
            ratio = check(u,w)
            _,C = tilted(u,w)
            assert sign*(C[2]/C[1]-v)>0
            count += 1
    print("Passed four exact Fano factor bracketing tests.")
    print(f"Passed {count} rings and all state-count assertions.")
