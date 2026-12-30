"""Exact scalar certificate for the Leech type-four shell exclusion."""
from fractions import Fraction as F

N = 301


def profiles():
    for a in range(18, 25):
        for b in range(241, 254):
            for h in range(13):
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
    if (a, b, c, h) == (24, 253, 24, 0):
        amax -= F(14, c*c)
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


def check():
    minima = []
    for counts in profiles():
        x, y, z = (bound(*counts, F(i, 100)) for i in (50, 48, 46))
        least = min(x, 2*y-(x+z)/2, z)
        assert least > F(1, 1000)
        minima.append((least, counts))
    print('profiles', len(minima))
    print('least Bernstein coefficient and profile', min(minima))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check()
