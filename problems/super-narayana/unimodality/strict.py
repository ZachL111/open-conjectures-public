"""Strict increase for the small triangular region and one exceptional lift.

Expand the original factorial quotient via formal series at zero, using
unbounded integers. Only coefficients through the midpoint are needed.
"""
from collections import Counter


def initial_coefficients(m, k, ell, degree):
    numerator = (2*m, k+ell, m+k+ell)
    denominator = (m, k, ell, m+k, m+ell)
    exponents = Counter(j for a in numerator for j in range(1, a+1))
    exponents.subtract(j for a in denominator for j in range(1, a+1))
    assert sum(exponents.values()) == 0
    coeffs = [1] + [0]*degree
    for j, count in exponents.items():
        for _ in range(count):
            for t in range(degree, j-1, -1):
                coeffs[t] -= coeffs[t-j]
        for _ in range(-count):
            for t in range(j, degree+1):
                coeffs[t] += coeffs[t-j]
    return coeffs


def certify():
    assert initial_coefficients(3, 1, 1, 11) == [1,2,3,5,7,7,7,7,5,3,2,1]
    region = [(m,k,ell) for m in range(1,20) for ell in range(1,8)
              for k in range(max(m,ell), m+ell+1)]
    for m,k,ell in region+[(3,5,1)]:
        coeffs = initial_coefficients(m, k, ell, (m*m+2*k*ell)//2)
        assert all(x < y for x,y in zip(coeffs, coeffs[1:])), (m,k,ell)
    print(len(region), "small triangular triples and (3,5,1) passed strict increase")
    print("Confirmed the central plateau of (3,1,1)")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    certify()
