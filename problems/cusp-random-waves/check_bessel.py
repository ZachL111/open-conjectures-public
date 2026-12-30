#!/usr/bin/env python3
"""Numerical test of the fourth-power term across a Bessel turning point.

Use the integral for K at a complex contour with strictly positive damping
to initialize the differential equation. Do not use the large-t phase or
the power envelope from the paper. Check the value at the turning point
by a second contour evaluation. Requires NumPy and SciPy.
"""
from math import cos, cosh, exp, log, pi, sin, sinh, sqrt
from scipy.integrate import quad, solve_ivp


def initial(t, r, scale):
    # Shift the K integral by i*(pi/2-a), 0 < a < pi/2. Use symmetry.
    # Derivative is with respect to u=t*log(r). Thus d/du = (r/t)*d/dr.
    a = scale * t ** (-1 / 3)
    prefactor = sqrt(t / (2*pi)) * a
    def integrand(v, derivative):
        h = a*v
        c = r*sin(a)*cosh(h)
        b = r*cos(a)*sinh(h)
        phase = t*(h-b)
        value = (-c*cos(phase)+b*sin(phase)) if derivative else cos(phase)
        return exp(t*(a-c))*value
    return tuple(prefactor*quad(integrand, 0, 16, args=(flag,),
                                epsabs=1e-25, epsrel=2e-11, limit=500)[0]
                 for flag in (False, True))


def solve(t):
    # s ranges from 1 to 2 and r=2s/3. Integrate r^2 L_t(r)^4 dr,
    # multiplied by 64/pi^2 to remove the s_n^3 factor in Lemma 12.
    # Start nine transition widths above 1 where L_t is already tiny.
    top = 1+9*t**(-2/3)
    assert top < 4/3
    y, dy = initial(t, top, 3.5)
    assert abs(y) < 1e-8 and abs(dy) < 1e-8
    def rhs(u, state):
        r = exp(u/t)
        y, dy, integral = state
        return dy, (r*r-1)*y, -(64/pi**2)*r**3*y**4/t
    def run(u, v, state):
        sol = solve_ivp(rhs, (u, v), state, method="DOP853",
                        rtol=5e-11, atol=[1e-24, 1e-24, 1e-13])
        assert sol.success
        return sol.y[:, -1]
    middle = run(t*log(top), 0, [y, dy, 0.0])
    ref = initial(t, 1, 1.4)
    error = max(abs(middle[k]/ref[k]-1) for k in (0, 1))
    assert error < 5e-8
    end = run(0, t*log(2/3), middle)
    print(f"Bessel t={t:5}  scaled integral {end[2]:.7f}  "
          f"turning point relative error {error:.2e}")
    return end[2]


if __name__ == "__main__":
    t1, t2 = 2000, 8000
    v1, v2 = solve(t1), solve(t2)
    slope = (v2-v1)/log(t2/t1)
    error = abs(slope*pi**2/8-1)
    print(f"Bessel fourth-power slope {slope:.7f}  target {8/pi**2:.7f}  "
          f"relative error {error:.2e}")
    assert error < 0.01
    print("Single-mode numerical check passed. No spectral limit was tested.")
