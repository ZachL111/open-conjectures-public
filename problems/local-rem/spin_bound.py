"""Exact certificate for the cubic REM threshold. Standard library, Python 3."""
from array import array
from fractions import Fraction as Q

D = 10**18
H = 128
C = 2 * H**2
B = 8 * H
err = Q(1, 10**6)
lo, hi = Q(10855, 10000), Q(10856, 10000)
s, t = Q(173205080, 10**8), Q(173205081, 10**8)


def exp_table():
    x = Q(1, C)
    step = int(D * (1 - x + x*x / 2 - x**3 / 6))
    out = array('Q', [D])
    for _ in range(40 * C):
        out.append(out[-1] * step // D)
    return out


def log_plus(e):
    """Fixed-point approximation to log(1+e/D), scaled by D."""
    u = D * e // (2 * D + e)
    u2 = u*u
    p, total = u, 0
    for k in range(1, 32, 2):
        total += 2 * p // k
        p = p * u2 // (D*D)
    return total


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    assert s*s < 3 < t*t
    assert Q(120, H)**2 <= 3*lo**2/4 < 3*lo**2 <= Q(241, H)**2
    assert 3*hi**2/4 <= Q(196, H)**2 <= 3*hi**2
    assert 4*s*lo*Q(120, H) > 6
    assert Q(1, 48)*Q(481, H**2)**2 < Q(1, 50000)
    assert 16*Q(476, 45*H**4) + Q(5, 2**32) + Q(16, 10**9) < err
    assert Q(1, 24*C**4) < Q(1, D)
    assert Q(120*C, D) < Q(4, 10**12)
    assert Q(9, 4*3**33) + Q(80, D) < Q(1, 10**15)

    assert D % (H*H) == 0 and 241 < 2*H
    assert max(B*B, 4*241*(241+B)) <= 40*C
    assert 13*20 + 4*5*2 + 6*2*4 + 4*16 + 64 == 476
    assert Q(9, 4)*Q(3, 10**12) + Q(1, 10**15) < Q(1, 10**11)
    assert 20*Q(4, 10**12) + Q(2, 10**11) < Q(1, 10**9)
    assert sum(1 if abs(k) == B else 4 if k % 2 else 2
               for k in range(-B, B+1)) == 16*3*H
    for j in range(4):
        # Simpson average on a panel scaled to [-1, 1].
        assert Q((-1)**j + 4*0**j + 1, 6) == Q(1-j%2, j+1)
    E = exp_table()
    log2 = log_plus(D)
    weights = [(k, (1 if abs(k) == B else 4 if k % 2 else 2)*E[k*k])
               for k in range(-B, B+1)]
    den = Q(sum(w for k, w in weights), 3*H*D)
    assert den > err
    gaps = []
    for j in range(120, 242):
        r = Q(j, H)
        total = 0
        for k, w in weights:
            m = abs(j*(j+k))
            g = D*m//(H*H) + log_plus(E[4*m]) - log2
            total += w*g
        num = Q(total, 3*H*D*D)
        assert num > err
        upper = (num+err)/(den-err) - r*r/2
        lower = (num-err)/(den+err) - r*r/2
        gaps.append((r**3/(3*t*lo) - upper, j))
        if j == 196:
            witness = lower - r**3/(3*s*hi)

    gap, arg = min(gaps)
    assert gap >= Q(24561, 10**9) > Q(1, 50000)
    assert witness >= Q(31828, 10**9) > 0
    print('Grid nodes, minimum certified gap at j =', len(gaps), arg)
    print('Lower-bound test minimum gap x 10^9, rounded down =', int(gap*10**9))
    print('Upper-bound test witness gap x 10^9, rounded down =', int(witness*10**9))
    print('1.0855 < c3 < 1.0856')


if __name__ == '__main__':
    main()
