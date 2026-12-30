#!/usr/bin/env python3
"""Finite checks of higher even moments in a single moving cusp band.

Direct quadrature of a damped K-Bessel contour and an independent Airy
quadrature are compared on the same bounded transition window. No ODE,
large-t formula or Airy data enter the Bessel calculation. The test does
not estimate the infinite Airy tails or check a spectral limit.
Requires Python 3.9+, NumPy and SciPy.
"""

from fractions import Fraction
from itertools import accumulate
from math import comb, factorial, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import airy, roots_legendre


ORDERS = (3, 4, 5)  # Moment orders 2k = 6, 8, 10.
LEFT, RIGHT = -6.0, 5.0  # Physical coordinate u = t^(2/3) (r - 1).


def arithmetic(k):
    # Trapezoidal averages of trigonometric polynomials. The number of
    # angles exceeds the largest frequency, so there is no aliasing.
    theta = 2*pi*np.arange(64)/64
    c = np.cos(theta)
    horizontal = np.mean(c**(2*k))
    assert abs(horizontal - comb(2*k, k)/4**k) < 1e-13
    d = comb(2*k, k)//(k+1)
    st = np.mean(2*np.sin(theta)**2 * (2*c)**(2*k))
    assert abs(st - d) < 1e-11

    # The coefficients of (1-z)^(-d) are a polynomial in the index of
    # degree d-1. Recover its leading coefficient from finite differences
    # after multiplying by d copies of the geometric series.
    row = [1] + [0]*d
    for _ in range(d):
        row = list(accumulate(row))
    for _ in range(d-1):
        row = [b-a for a, b in zip(row, row[1:])]
    assert row == [1, 1]
    leading = Fraction(row[0], factorial(d-1))
    print(f"order {2*k:2d}  Catalan {d:2d}  divisor leading coefficient {leading}")
    return horizontal


def grid(a, b, count):
    x, weights = roots_legendre(count)
    return (a+b+(b-a)*x)/2, (b-a)*weights/2


def bessel_moments(t, count, horizontal):
    # Single mode, b_n=1, s_n=3/2 and constant weight on this interval.
    # Shift the K integral by i*(pi/2-a), use symmetry, then h=a*q.
    # With a=t^(-1/3), q=12 is already far into the damped tail.
    u, weights = grid(LEFT, RIGHT, count)
    q, dq = grid(0.0, 12.0, count)
    a = t**(-1/3)
    h = a*q
    sn = 1.5
    r = 1 + a*a*u[:, None]
    phase = t*(h-r*np.cos(a)*np.sinh(h))
    log_amp = t*(a-r*np.sin(a)*np.cosh(h))
    assert np.max(log_amp[:, -1]) < -60
    values = sqrt(t/(2*pi))*a*((np.exp(log_amp)*np.cos(phase)) @ dq)
    s, ds = sn*r[:, 0], sn*a*a*weights
    assert np.all((1 < s) & (s < 2))
    mode = np.sqrt(8*s/pi)*values
    return {k: horizontal[k]*(ds @ mode**(2*k))/(sn**(k+1)*t**((k-2)/3))
            for k in ORDERS}


def airy_target(k):
    # For the comparison only, change to the Airy coordinate z=2^(1/3)u.
    scale = 2**(1/3)
    integral, err = quad(lambda z: airy(z)[0]**(2*k), scale*LEFT, scale*RIGHT,
                         epsabs=1e-14, epsrel=1e-12, limit=250)
    assert err < 1e-10*integral
    return 2**((2*k-1)/3)*comb(2*k, k)*integral


def main():
    horizontal = {k: arithmetic(k) for k in ORDERS}
    target = {k: airy_target(k) for k in ORDERS}
    print(f"Window {LEFT:g} <= t^(2/3)(r-1) <= {RIGHT:g}")
    previous = {k: float('inf') for k in ORDERS}
    for t in (8000, 64000, 512000, 4096000):
        coarse = bessel_moments(t, 192, horizontal)
        fine = bessel_moments(t, 384, horizontal)
        for k in ORDERS:
            assert abs(coarse[k]/fine[k]-1) < 1e-8
            error = abs(fine[k]/target[k]-1)
            print(f"t={t:7d}  order {2*k:2d}  Bessel {fine[k]:.8f}  "
                  f"Airy {target[k]:.8f}  relative error {error:.2e}")
            assert error < previous[k]/2
            previous[k] = error
    assert max(previous.values()) < 2e-4
    print("PASS  Finite-window single-mode and arithmetic checks only.")


if __name__ == "__main__":
    main()
