"""Numerical examples for the fixed-affinity winding theorem. Requires NumPy/SciPy.
The argument for the threshold and the inequality does not use this file.
"""
from math import acosh, cos, cosh, pi, sinh, tanh
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def minimum(n, affinity, nodes=False):
    """Return the scaled third cumulant, optionally with the optimizer nodes."""
    if n < 3 or affinity <= 0:
        raise ValueError("use n >= 3 and positive affinity")
    a = affinity / 2
    x = a/n
    v0 = 1/(n*tanh(x))
    t0 = sinh(x)/n/(cosh(x)-np.cos(np.arange(1, n)*pi/n))
    s0 = 1/n**2
    if cosh(x)*cos(pi/n) <= 1:
        return (s0, v0, t0) if nodes else s0
    # The first critical height increases. Other heights remain fixed.
    # These are the critical-point equations of Yioraen II, p. 12,
    # rescaled to dv/dv=1, with the winding objective appended.
    def flow(v,y):
        t, others = y[0], y[1:-1]
        r = others/(t-others)
        return np.r_[-1+r.sum()/2, -r/2, 3*(v-t)]

    def stop(v,y):
        return v-y[0]
    stop.terminal = True
    upper = 1/tanh(a)
    sol = solve_ivp(flow, (v0,upper), np.r_[t0,s0], events=stop,
                    method="DOP853", rtol=3e-12, atol=1e-15)
    if sol.status != 1:
        raise ArithmeticError(sol.message)
    v = sol.t_events[0][0]
    y = sol.y_events[0][0]
    t, s = y[:-1], y[-1]
    assert np.all(t>0) and np.all(np.diff(t)<0)
    assert abs(v+t.sum()-upper) < 1e-10
    # Recompute from P''/P' and P'''/P' in the defining implicit equation.
    s_implicit = 1-3*v*t.sum()-t.sum()**2+t@t
    assert abs(s_implicit-s) < 1e-9
    assert s <= s0-0.75*(t0[0]-v0)**2+1e-11
    return (s,v,t) if nodes else s


def crossing(n):
    if n < 7:
        raise ValueError("no sign change")
    lo = 2*n*acosh(1/cos(pi/n))
    hi = 2*lo
    while minimum(n,hi)>0:
        hi *= 2
    return brentq(lambda A: minimum(n,A), lo, hi, xtol=1e-10)


if __name__ == "__main__":
    print("  N    departure    zero of S      min S at A=10")
    for n in (3, 6, 7, 8, 10, 16, 32, 64, 128):
        zero = f"{crossing(n):.6f}" if n>=7 else "none"
        print(f"{n:3d}   {2*n*acosh(1/cos(pi/n)):10.6f}   {zero:>10}      {minimum(n,10): .9f}")
