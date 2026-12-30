"""Exact scalar certificate for the Leech type-four shell exclusion."""
from fractions import Fraction as F

N = 300


def profiles():
    for a in range(19, 25):
        for b in range(241, 253):
            for h in range(12):
                c = N - a - b - h
                r = 3 + F(N - 2*a - b + h, N)
                if r >= F(76, 25):
                    continue
                if 12 < F(25*N, 12)*(r - F(29, 10))**2:
                    continue
                yield a, b, c, h


def bound(a, b, c, h, w):
    m = 24 - a
    r = 3 + F(N - 2*a - b + h, N)
    s = r - w
    z = 2 + w - s
    budget = 12 - F(25*N, 12)*(s-F(12, 5))**2
    A, D, C = -F(9, 50), F(53, 2000), -F(2, N)
    delta = F(13, 1000)
    lam, d, f = (F(5+3*h+m), F(3), F(13*h, 10)) if h else (
        F(33, 5)+m, F(9, 2), F(0))
    u = 2*((1+A)*(3-r-delta)+A)
    dr = b*(3-r)**2 + c*(4-r)**2 + h*(5-r)**2
    assert c > N*D
    zero = F(0)

    def phi(P=zero, Q=zero, U=zero, k=zero, J=zero, M=zero, alpha=zero):
        # L cancels. Set E<p,o>^2 = P^2 after collecting nonnegative terms.
        d0 = a*z*z+8*w-4*z*U
        D3 = -a*z+2*U-c*(z+2-2*P)-h*(z+3-2*Q)
        D1 = c*(z+2-2*P)**2+h*(z+3-2*Q)**2+2*delta*D3-b*delta**2
        q0 = 2*w-2*w*U+a*w*w
        vu = q0+(D1-dr)/4+c*(P-w)+2*h*(Q-w)-(3-r)*(U-a*w)
        sm = (2*N*P-8+k-F(3*b, 4)+c*(alpha-2)+6
              +h*(2*M-F(15, 4))-N*P**2)
        sd = F(m*b, 8)+c*k/2+h*(F(m, 8)+J)
        tr = A*w+4*D+m*C
        t2 = (A*A*w*w + D*D*(3*alpha-2+F(6, c)) + C*C*m
              + 2*A*D*P**2 + D*C*k - tr*tr/24)
        F2 = 3+F(2, h) if h else 0
        gram = lam*w-2*d*P-2*f*Q-2*u*U + (
            d*d*alpha+f*f*F2+2*a*u*u+2*d*f*M+2*d*u*(8-k)
            +2*f*u*(F(a, 2)+2-J))/lam
        return (d0+D1 + 4*(A*vu+D*sm+C*sd-N*s*tr/24)
                -2*N*t2-gram-budget)

    base = out = phi()
    amax = 2+F(2, c)
    for name, lo, hi in [('k', 0, m), ('J', 0, min(m, 2)),
                         ('M', F(3, 2), F(5, 2)),
                         ('alpha', 1, amax), ('U', -5, 5)]:
        coeff = phi(**{name: F(1)}) - base
        if name == 'U':
            assert coeff == 8*(1+A)*(F(1, 2)-w) >= 0
        out += min(coeff*lo, coeff*hi)
    for name in (['P', 'Q'] if h else ['P']):
        x = phi(**{name: F(1)})-base
        y = phi(**{name: F(-1)})-base
        linear, quad = (x-y)/2, (x+y)/2
        assert quad == 4*(1+A)*((c-N*D) if name == 'P' else h) > 0
        out -= linear*linear/(4*quad)
    assert isinstance(out, F)
    return out


def bernstein(counts, lo=F(46,100), hi=F(1,2)):
    x,y,z=(bound(*counts,w) for w in (lo,(lo+hi)/2,hi))
    return min(x, 2*y-(x+z)/2, z)


def axis(j,x):
    A, D, lam = -F(9,50), F(53,2000), F(33,5)
    u = 2*(-(1+A)*F(13,1000)+A)
    v = F(9*j,48)+2*u
    center = F(67+j,2*N)-(1+A)*x*x/2-D*j/48+(A/2+4*D-F(5,2))/24
    return lam*(x-v/lam)**2/2+2*N*max(0,abs(center)-F(1,20000))**2


def check():
    special = (24,252,24,0)
    assert special in set(profiles())
    minima = [(bernstein(q),q) for q in profiles() if q!=special]
    print('ordinary profiles',len(minima),'minimum',min(minima))
    assert len(minima)==202 and min(minima)[0]>F(1,5)
    for j in range(25):
        goal = F(83*(12-j),100000) - (F(86,10000) if j==0 else 0)
        assert min(axis(j,F(i,N)) for i in range(-N,N+1))>=goal
    print('axis checks',25*(2*N+1))
    D, d, lam = F(53,2000), F(9,2), F(33,5)
    slope=F(2,24**2)*(d*d/lam+6*N*D*D-4*D*24)
    assert slope > F(6,1000)
    low = bernstein(special,hi=F(499,1000))
    high = bernstein(special,lo=F(499,1000))
    assert low > F(7,1000) and high > -F(78,1000)
    assert high + F(83*96,100000) > F(1,1000)
    print('special profile',low,high,'slope',slope)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check()
