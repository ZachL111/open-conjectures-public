"""Independent check using a boundary-value solver and variations of ADM mass.

No numerical outputs of check.py are read. Charge is one. The independent
variable is x=1-R/r. E is normalized at infinity. The scalar itself, its
x derivative, mu=2m/R and log E are solved for on the mesh. The free parameter
is R. A nonzero horizon offset avoids evaluating a zero denominator.
"""
from math import pi
import numpy as np
from scipy.integrate import solve_bvp

M0 = 1.060150


def coupling(phi):
    return np.exp(-2.185*phi**2-3*phi**4-20*phi**6)


def force(phi):
    return -coupling(phi)*phi*(2.185+6*phi**2+60*phi**4)


def field(x, f, pars):
    k = pars[0]**-2
    phi, w, mu, log_e = f
    n = 1-(1-x)*mu
    return np.array([w, (k*force(phi)-(mu-(1-x)*k*coupling(phi))*w)/n,
                     n*w*w+k*coupling(phi), (1-x)*w*w])


def solve(mass, amp, eps, tol, seed=None):
    def boundary(left, right, pars):
        radius = pars[0]
        k = 1/radius**2
        w = left[1]
        phi = left[0]-eps*w
        h = coupling(phi)
        d = 1-k*h
        # First derivative of w at x=0 follows by differentiating N w'.
        w0 = k*force(phi)/d
        derivative = np.imag(force(phi+1.e-15j))/1.e-15
        dw = (k*derivative-2*k*h+2*d*w0**2)*w0/(2*d)
        return np.array([w-w0-eps*dw, left[2]-1-eps*k*h-1.5*eps**2*d*w0**2,
                         right[0], (phi-amp if mass is None else right[2]*radius-2*mass), right[3]])

    x = np.linspace(eps, 1., 150)
    if seed is None:
        r = 1.4122
        phi = amp*(1-x)/(1+x)
        w = -2*amp/(1+x)**2
        mu = 1+x*(2*(mass or M0)/r-1)
        data = np.array([phi, w, mu, (x-1)*amp**2])
    else:
        r = seed.p[0]
        data = seed.sol(x)
    sol = solve_bvp(field, boundary, x, data, p=[r], tol=tol,
                    bc_tol=2.e-13, max_nodes=12000)
    assert sol.success, sol.message
    r = sol.p[0]
    phi, w, mu, l = sol.y[:, 0]
    scalar = phi-eps*w
    redshift = np.exp(l-eps*w*w)
    assert np.all(1-(1-sol.x)*sol.y[2] > 0)
    t = (1-coupling(scalar)/r**2)*redshift/(4*pi*r)
    return sol, np.array([scalar**2, pi*r**2, t])


for off, tol in [(2.e-4, 1.e-7), (5.e-5, 1.e-8)]:
    print(f'horizon offset={off:g}, tolerance={tol:g}')
    for amp, sign in [(0.146, -1), (0.171, 1)]:
        # First constrain the horizon scalar, then release it at fixed mass.
        start, _ = solve(None, amp, off, tol)
        seed, values = solve(M0, amp, off, tol, start)
        z, S, T = values
        def slope(delta):
            high = solve(M0+delta, amp, off, tol, seed)[1]
            low = solve(M0-delta, amp, off, tol, seed)[1]
            _, ds, dt = high-low
            assert abs(T*ds/(2*delta)-1) < 0.0001
            return 4*np.sqrt(pi)*S**1.5*dt/ds
        coarse, fine = slope(1.e-7), slope(5.e-8)
        estimate = (4*fine-coarse)/3
        assert sign*estimate > 15 and abs(fine-estimate) < .001
        assert S > pi*(M0+np.sqrt(M0*M0-1))**2
        print(f'z={z:.9f}  S={S:.9f}  4piT={4*pi*T:.9f}  response={estimate:.6f}')
print('Independent collocation checks passed.')
