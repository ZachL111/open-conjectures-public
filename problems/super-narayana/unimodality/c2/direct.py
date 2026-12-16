"""Independent checks directly from the factorials in RT (87).

See https://arxiv.org/pdf/2505.09821#page=18. The two products are built
separately over the integers, without the square recurrence, reflection,
q-binomial tables or a modulus.
"""
from collections import Counter
from math import factorial
from sys import argv


def multiply_entries(m, pairs):
    powers = Counter()
    value = 1
    degree = 0
    for k, ell in pairs:
        top = 2*m, k+ell, m+k+ell
        bottom = m, k, ell, m+k, m+ell
        assert sum(top) == sum(bottom)
        degree += m*m + 2*k*ell
        num = den = 1
        for v in top:
            powers.update(range(1, v+1))
            num *= factorial(v)
        for v in bottom:
            powers.subtract(range(1, v+1))
            den *= factorial(v)
        assert num % den == 0
        value *= num // den
    coeff = [1] + [0]*degree
    for step, exponent in sorted(powers.items()):
        for _ in range(-exponent):
            for j in range(step, degree+1):
                coeff[j] += coeff[j-step]
        for _ in range(exponent):
            for j in range(degree, step-1, -1):
                coeff[j] -= coeff[j-step]
    assert sum(coeff) == value
    assert coeff == coeff[::-1] and min(coeff) >= 0
    return coeff


def check(m, k, ell):
    square = multiply_entries(m, [(k,ell)]*2)
    neighbor = multiply_entries(m, [(k-1,ell+1),(k+1,ell-1)])
    assert len(square) == len(neighbor)+4
    assert square[:k] == neighbor[:k]
    assert square[k] > neighbor[k] if k < len(neighbor) else square[k] > 0
    for shift in range(5):
        assert all(square[i+shift] >= a for i,a in enumerate(neighbor)), (m,k,ell,shift)
    return len(square), [j for j in range(k,len(neighbor)) if square[j] == neighbor[j]]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if argv[1:] == ["--boundary"]:
        cases = [(129,1,1), (129,30,129), (129,31,129), (129,129,129),
                 (0,31,129), (1,129,129), (30,31,129), (128,129,129),
                 (130,31,130), (129,31,130), (0,31,130), (130,130,130),
                 (1,31,413), (52,31,130), (52,31,413), (130,31,413)]
    elif not argv[1:]:
        cases = [(m,k,ell) for m in range(19) for ell in range(1,19)
                 for k in range(1,ell+1)]
    else:
        raise SystemExit("usage: python3 -B direct.py [--boundary]")
    count = 0
    exceptions = []
    for m,k,ell in cases:
        size, zeros = check(m,k,ell)
        count += size
        if zeros:
            exceptions.append((m,k,ell,zeros))
        if argv[1:]:
            print("m=%d k=%d l=%d coefficients=%d" % (m,k,ell,size), flush=True)
    print("All five shifts passed on",len(cases),"triples covering",count,"square coefficients")
    print("Zero coefficients after the forced initial zeros at shift zero:",exceptions)
