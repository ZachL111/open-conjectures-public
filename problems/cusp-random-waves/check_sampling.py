#!/usr/bin/env python3
"""Finite tests of the two-center covariance and horizontal sampling.

This is a finite standing-wave model. The second test uses a flat spectrum
to illustrate the difference between one wavelength and a growing number.
No Maass eigenfunction is evaluated and no convergence is certified.
"""
from math import pi
import numpy as np


def shared_angles():
    phases = 2*pi*np.arange(16)/16
    worst, count = 0., 0
    for n in (1, 5, 11):
        r = 1.3*n/16
        h = np.sqrt(1-r*r)
        for sign, trig in ((1, np.cos), (-1, np.sin)):
            for x, y in [(0, 0), (.137, .137), (1/6, 5/6), (.01, .37)]:
                for (u,v), (a,b) in [((0,0),(0,0)), ((1.3,-2.1),(-.4,.7))]:
                    f = 2*trig(2*pi*n*x+r*u)*np.sin(phases-v*h)
                    g = 2*trig(2*pi*n*y+r*a)*np.sin(phases-b*h)
                    direct = np.mean(f*g)
                    target = np.cos(h*(v-b))*(
                        np.cos(2*pi*n*(x-y)+r*(u-a))+
                        sign*np.cos(2*pi*n*(x+y)+r*(u+a)))
                    worst = max(worst, abs(direct-target))
                    count += 1
    assert worst < 5e-13
    print(f"Two-center covariances {count}, maximum error {worst:.2e}")


def interval(n, length):
    # E|sum exp(2πij(X-Y))/n|² for independent uniform X,Y on an interval.
    # Evaluate once by frequency differences, then by the Dirichlet kernel
    # with the triangular density of (X-Y)/length.
    j = np.arange(1,n)
    value = 1/n+2*np.sum((n-j)*np.sinc(length*j)**2)/n**2
    x,w = np.polynomial.legendre.leggauss(128)
    u = (x+1)/2
    direct = np.sum(w*(1-u)*(np.sinc(length*n*u)/np.sinc(length*u))**2)
    assert abs(value-direct)<1e-11
    return value


if __name__ == "__main__":
    shared_angles()
    for n in (16,64,256,1024):
        small = interval(n,1/n)
        wide = interval(n,n**(-.5))
        assert small > .6 and wide < n**(-.5)
        print(f"N={n:4d}  squared kernel on length 1/N: {small:.6f}, "
              f"on length 1/sqrt(N): {wide:.6f}")
    print("Finite sampling tests passed. No spectral limit was tested.")
