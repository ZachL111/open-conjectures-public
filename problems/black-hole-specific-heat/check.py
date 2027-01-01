"""Numerical illustration only. Q=1. Integrate the nonlinear exterior equations.

Run with Python 3, NumPy and SciPy. No data files or network access needed.
Use --curve to also write the coordinate data for the manuscript figure.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root

A, B, C = 2.185, -3., -20.
MASS = 1.060150
PI = np.pi


def shoot(k, z, tol, start):
    """Return source / epsilon, 4 pi T, M. x=1-R/r, v=phi/epsilon."""
    def h(v):
        u = z*v*v
        return np.exp(u*(-A+u*(B+C*u)))

    def j(v):
        u = z*v*v
        return k*h(v)*v*(-A+u*(2*B+3*C*u))

    def ode(x, state):
        mu, v, w, log_e = state
        y = 1-x
        n = 1-y*mu
        return [n*z*w*w+k*h(v), w, (j(v)-(mu-y*k*h(v))*w)/n, y*z*w*w]

    # Regular Taylor data at x=start. Here w=dv/dx, E(0)=1 before normalization.
    e = start
    d = 1-k*h(1)
    w = j(1)/d
    f = -A+2*B*z+3*C*z*z
    jv = k*h(1)*(f+4*B*z+12*C*z*z+2*z*f*f)
    w1 = w*(jv-2*k*h(1)+2*z*j(1)*w)/(2*d)
    init = [1+e*k*h(1)+1.5*e**2*z*d*w*w, 1+e*w+e**2*w1/2,
            w+e*w1, e*z*w*w+e**2*z*(w*w1-w*w/2)]
    sol = solve_ivp(ode, (e, 1.), init, rtol=tol, atol=tol/10, method='DOP853')
    if not sol.success:
        raise ArithmeticError(sol.message)
    mu, v, w, log_e = sol.y[:, -1]
    assert np.all((1-(1-sol.t)*sol.y[0]).real > 0)
    return np.array([v, d*np.exp(-log_e)*np.sqrt(k), mu/(2*np.sqrt(k))])


def run(tol, start):
    def observables(k, z):
        return shoot(k, z, tol, start)

    def residual(point):
        v, _, m = observables(*point)
        return [v, m-MASS]

    rows = []
    for guess in ([.501434, .0215], [.501434, .029]):
        result = root(residual, guess, tol=1.e-10)
        k, z = result.x
        v, t, m = observables(k, z)
        assert abs(v) < 1.e-10 and abs(m-MASS) < 1.e-10
        # Complex-step tangents to the shooting equation, with the source set to zero.
        step = 1.e-12
        dk = observables(k+1j*step, z).imag/step
        dz = observables(k, z+1j*step).imag/step
        kp = -dz[0]/dk[0]
        _, tp, mp = dz+kp*dk
        S = PI/k
        Sp = -PI*kp/k**2
        assert abs(mp-t*Sp/(4*PI)) < 1.e-8
        # U normalized so that the proposed upper bound equals 1.
        scale = 4*np.sqrt(PI)*S**1.5
        response = scale*(tp/(4*PI))/Sp
        lower = -t/(2*np.sqrt(k))
        gap = S-PI*(m+np.sqrt(m*m-1))**2
        assert gap > 1.e-5 and t > 0 and 0 < k < 1
        # Independent centered secant between two source-free solutions.
        def neighbor(shift):
            u = z+shift
            p = brentq(lambda x: observables(x, u)[0], k-.0001, k+.0001,
                       xtol=1.e-14)
            return np.array([PI/p, observables(p, u)[1]/(4*PI)])
        ds, dt = neighbor(2.e-5)-neighbor(-2.e-5)
        secant = scale*dt/ds
        assert abs(response-secant) < 1.e-5
        rows.append([z, k, t, gap, lower, response, secant])
    assert 0 < rows[0][0] < rows[1][0]
    assert rows[0][5] < rows[0][4] and rows[1][5] > 1
    print(f'rtol={tol:g}, horizon offset={start:g}')
    print('z           k           4piT        S-S_RN       lower       response     secant')
    for row in rows:
        print(' '.join(f'{item: .9f}' for item in row))
    return np.array(rows)


if __name__ == '__main__':
    first = run(2.e-10, 1.e-5)
    second = run(2.e-12, 2.e-6)
    assert np.max(abs(first-second)) < 2.e-5
    print('Both inequalities violated on opposite arcs. Numerical checks passed.')
    if '--curve' in sys.argv:
        with open('curve.dat', 'w', encoding='utf-8') as out:
            print('z surplus temp mass', file=out)
            for z in np.linspace(.014, .036, 45):
                k = brentq(lambda x: shoot(x, z, 3.e-11, 5.e-6)[0], .498, .505)
                v, t, m = shoot(k, z, 3.e-11, 5.e-6)
                print(f'{z:.6f} {1.e3*(PI/k-6.26):.8f} {t:.10f} '
                      f'{1.e6*(m-MASS):.8f}', file=out)
