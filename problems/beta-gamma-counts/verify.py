"""Numerical checks for sharp beta-gamma comparisons. Python 3.9+, mpmath 1.3."""
import mpmath as mp

mp.mp.dps = 90
Z, O = mp.mpf(0), mp.mpf(1)
HALF = O / 2


def log_c(h, m, k):
    return (mp.loggamma(m) - mp.loggamma(m+k) - k + (k+h)*mp.log(k+h)
            - (h*mp.log(h) if h else Z))


def corrected(m, k):
    lo, hi = max(Z, m-HALF), m
    if log_c(lo, m, k) >= 0:
        assert lo == Z and m < HALF
        return None
    assert log_c(hi, m, k) > 0
    for _ in range(270):
        mid = (lo+hi) / 2
        if log_c(mid, m, k) > 0:
            hi = mid
        else:
            lo = mid
    assert abs(log_c(mid, m, k)) < mp.mpf('1e-75')
    return mid


def matched(h, k, q):
    # Invert the signed root by the two real branches of Lambert W.
    c = h/k
    q0 = c/(1+c)
    if abs(q-q0) < mp.mpf('1e-76'):
        return O
    div = c*mp.log(q0/q) + mp.log((1-q0)/(1-q))
    branch = -1 if q < q0 else 0
    y = -mp.lambertw(-mp.exp(-1-div), branch)
    assert y > 0 and (1-y)*(q-q0) > 0
    return y


def cdf(h, k, q, upper=False):
    y = matched(h,k,q)
    if upper:
        return mp.gammainc(k,k*y,mp.inf,regularized=True)
    return mp.gammainc(k,0,k*y,regularized=True)


def beta_tail(m, k, q, upper=False):
    if upper:
        return mp.betainc(m,k,0,q,regularized=True)
    return mp.betainc(k,m,0,1-q,regularized=True)


def compare(m, k, q, h, lower):
    # Use the complement when direct probabilities are close to 1.
    tail = beta_tail(m,k,q)
    complement = tail > HALF
    if complement:
        tail = beta_tail(m,k,q,True)
    test = cdf(h,k,q,complement)
    delta = (test-tail if complement else tail-test)/tail
    assert (delta if lower else -delta) > mp.mpf('1e-59'), (m,k,q,h,delta)


def main():
    n = lowers = uppers = failures = digits = 0
    grid = [mp.mpf(x) for x in ('0.000001','.001','.02','.2','.5','.9','.99','.999999')]
    for m in map(mp.mpf, ('.125','.375','.5','.75','1','1.5','2','5','11')):
        for k in map(mp.mpf, ('.125','.5','1','1.75','3','8','32')):
            n += 1
            best = corrected(m,k)
            # The upper endpoint always works, including nonintegral m.
            for q in grid+[m/(m+k)]:
                compare(m,k,q,m,False)
                uppers += 1
            if best is not None:
                for q in grid+[best/(best+k)]:
                    compare(m,k,q,best,True)
                    lowers += 1
                if m == 1 and k == 1:
                    print('h*(1,1) =',mp.nstr(best,20))
                trial = (best+m)/2
            else:
                failures += 1
                trial = m/2
            # Both inward shifts must fail for a sufficiently extreme scale.
            small = mp.mpf('1e-46')
            compare(m,k,1-small,trial,False)
            compare(m,k,mp.mpf('1e-900'),m-mp.mpf('.01'),True)
            digits += 2
    print(n, 'shape pairs,', failures, 'without a positive lower correction')
    print(lowers, 'checks at the optimal lower count')
    print(uppers, 'checks at the optimal upper count')
    print(digits, 'strict reversals for proposed stronger counts')
    count = 0
    for j in range(10):
        h = j + HALF
        for lam in [h]+[h*t for t in map(mp.mpf,('.001','.2','.5','1.5','5','25'))]:
            x = 2*(lam-h+h*mp.log(h/lam))
            z = mp.sign(lam-h)*mp.sqrt(x)
            if lam <= h:
                gamma = mp.gammainc(j+1,0,lam,regularized=True)
                assert 0 < gamma < mp.ncdf(z)
            else:
                tail = mp.gammainc(j+1,lam,mp.inf,regularized=True)
                assert 0 < mp.ncdf(-z) < tail
            count += 1
    print(count, 'Poisson half-step checks')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    main()
