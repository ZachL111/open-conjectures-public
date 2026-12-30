"""Standard-library exact replay for all type-three certificates.

Run with Python 3.9 or later and assertions enabled. No solver is used.
"""
import json
from pathlib import Path

from model import System, CASES, Q


def combine(m, cert):
    eq, le, factors = cert
    assert len(eq) == len(m.eq) and len(le) == len(m.le)
    assert len(factors) == len(m.psd)
    assert all(type(z) is int for z in eq+le)
    assert min(le) >= 0
    c = [Q(0)]*m.d
    def add(R, z):
        if z:
            for i, v in R.items():
                c[i] += z*v
    for R, z in zip(m.eq, eq):
        add(R, z)
    for R, z in zip(m.le, le):
        add(R, z)
    for (M, tag), rows in zip(m.psd, factors):
        k = len(M)
        assert all(len(r) == k and all(type(v) is int for v in r) for r in rows)
        for a in range(k):
            for b in range(a+1):
                assert M[a][b] == M[b][a]
                z = sum(r[a]*r[b] for r in rows)
                add(M[a][b], -z if a == b else -2*z)
    return c


def verify(m, cert):
    c = combine(m, cert)
    # Every nonempty flag has positive orbit multiplicity, hence their
    # probabilities sum to at most 2+4+8+16 = 30.
    assert c[0] > 0
    result = c[0] + 30*min(0, min(c[1:]))
    assert result > 0
    z = 10**6*result // c[0]
    print(m.size, m.low, m.high, 'residual margin in ppm', z, flush=True)


def main():
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled.')
    for k, case in enumerate(CASES):
        m = System(*case)
        path = Path(__file__).with_name('certificate%d.json' % k)
        verify(m, json.loads(path.read_text()))
    print('All type-three inequalities certified.')


if __name__ == '__main__':
    main()
