"""Four bands. Gauss-Legendre integration of ordered shells, independent of orbits.py."""
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander, legint
from scipy.optimize import root

d, L = 1/16, 40.
base = np.array([1.,.5,.25])

def evaluator(n):
    # Matrix for integrating the polynomial interpolant from 0 to each node.
    t,w = leggauss(n)
    x = (1+t)/2
    gram = legvander(t,n-1).T * w
    modal = (np.arange(n)+.5)[:,None]*gram
    mat = .5*legvander(t,n) @ legint(modal,lbnd=-1,axis=0)
    assert np.max(abs(mat@np.ones(n)-x))<1e-12
    weight = np.exp(-1/(x*(1-x)))
    weight = d * weight/(weight@(w/2))
    dm = weight*w/2
    m = .75 + d*np.arange(4)[:,None] + (mat@weight)[None,:]

    def evaluate(y,eps):
        z = np.r_[y/L,eps][:,None]
        u = z/(1+z*x)
        f = 1-2*m*u+.5*u**2
        D = 1-3*m*u+u**2
        inc = u/f
        loss = inc@dm
        cum = (inc*weight)@mat.T
        logN = cum - np.cumsum(loss[::-1])[::-1,None]
        N = np.exp(logN)
        N0 = np.exp(-loss.sum())
        rest = ((np.sqrt(D)/f)@dm).sum()
        g = np.array([loss.sum(),rest-.25,((N*u*inc)@dm).sum()])
        observables = np.array([N0/(8*np.pi),(N0+g[2])/np.sqrt(2),rest])
        # Infinite-radius endpoint is used only to set the three targets.
        ratio = (N0+((N/(u**2*f))@dm).sum())/8 if eps>0 else None
        return g, observables, ratio
    return evaluate

def main():
    ev,other=evaluator(128),evaluator(96)
    targets,obs,_=ev(base,0.)
    print("Four bands. T, Phi and rest mass targets:",*(f"{v:.11f}" for v in obs))
    print("Last inner radius, first three inner radii, V/V_Sch, max target deviation")
    for R in (1.e5,1.e6,1.e7):
        def fun(y):
            return (ev(y,1/R)[0]-targets)*np.array([L,L,L*L])/d
        sol=root(fun,base,tol=1e-10)
        assert np.max(abs(fun(sol.x))) < 2.e-11
        radii=L/sol.x
        assert radii[0]>20 and np.min(np.diff(np.r_[radii,R]))>1
        _,data,ratio=ev(sol.x,1/R)
        _,data2,ratio2=other(sol.x,1/R)
        err=max(np.max(abs(x-obs)) for x in [data,data2])
        assert err<1.e-12 and abs(ratio/ratio2-1)<1.e-11
        assert ratio>.98*d*R*R/8
        print("%.0f  %.8f  %.8f  %.8f  %.10g  %.2g" % (R,*radii,ratio,err))
    print("Four-band checks passed.")

if __name__=="__main__":
    main()
