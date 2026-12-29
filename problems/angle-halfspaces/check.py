"""Finite checks for the angular half-space paper. Python 3, NumPy and SciPy."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from math import pi

nodes,weights=roots_legendre(256)
theta=(nodes+1)*pi/2
def psi(t):
    if abs(abs(t)-1)<1e-12: return 1j*np.sign(t)*pi/2
    return (1+np.exp(1j*pi*t))/(1-t*t)
def check_fourier():
    errors=[]
    for t in (0.,1.,-1.,-3.5,7.,11.82,96.6):
        for m in range(1,121):
            c=(psi(t+m)-psi(t-m))/(1j*pi)
            direct=np.sum(weights*np.exp(1j*t*theta)*np.sin(theta)*np.sin(m*theta))
            errors.append(abs(c-direct))
    assert max(errors)<3e-12
    print("PASS: 840 Fourier coefficients including removable poles.")
def root(b,delta):
    return brentq(lambda w: w-delta*np.prod(1+b/w),1e-18,5.,xtol=1e-24)
def check_scales():
    count=0
    for d in (1e-4,1e-8,1e-12):
        for eta in (1e-3,1e-6,1e-9):
            for b in map(np.array,[[1],[1,1],[1,0],[1,.01],[1,1e-7,1,.2],[1,.6,.1,0,0]]):
                h=root(b,d)
                v=root(b[1:],eta)
                w=min(h,v)
                assert abs(h/(d*np.prod(1+b/h))-1)<1e-10
                assert abs(v/(eta*np.prod(1+b[1:]/v))-1)<1e-10
                active=b[b>=w]
                box=w**len(active)/np.prod(active)
                assert box*w<=d*2**len(b)*(1+1e-10)
                assert box<=eta*2**(len(b)-1)*(1+1e-10)
                count+=1
    print(f"PASS: {count} tolerance pairs and normal vectors.")
def u(m,z):
    return np.sin(m*z)/(m*np.sin(z))
def du(m,z):
    return (np.cos(m*z)-u(m,z)*np.cos(z))/np.sin(z)
def bump(x):
    q=1-x*x
    B=np.exp(1-1/q)
    E=-2*x/q**2
    return B,B*E,B*(E**2-2/q**2-8*x*x/q**3)
def check_perturbation():
    # phi(s)=s*bump(s), psi(y)=bump(y/L) / normalizer.
    L=.055
    y=L*nodes[None,:]
    a,b,_=bump(nodes)
    Z=L*(weights@a)
    P=a[None,:]/Z
    dP=b[None,:]/(L*Z)
    count=0
    for c,h in [(1.,.04),(.25,.03),(.1,.005),(.01,.01)]:
        moments={}
        for side in [-1,1]:
            s=(nodes[:,None]+side)/2
            z=h*s-c*y
            A,D,H=bump(s)
            phi=s*A
            dg=(2*D+s*H)*P+(h/c)*(A+s*D)*dP
            area=weights[:,None]*weights[None,:]*L*h/2
            assert abs(np.sum(area*dg)+side*h)<1e-11
            for m in (1,2,3,6,29,71):
                for n in (1,2,7,22,39):
                    p,q=pi/2+z,pi/2+y
                    lhs=np.sum(area*dg*u(m,p)*u(n,q))
                    rhs=h*h/c*np.sum(area*phi*P*du(m,p)*du(n,q))
                    moments[m,n]=moments.get((m,n),0)+(lhs-rhs)
        for diff in moments.values():
            assert abs(diff)<2e-11
            count+=1
    print(f"PASS: four central excesses and {count} integrations by parts in two dimensions.")
if __name__=="__main__":
    check_fourier()
    check_scales()
    check_perturbation()
    print("Quadrature diagnostics only. No claim of rigorous interval enclosures.")
