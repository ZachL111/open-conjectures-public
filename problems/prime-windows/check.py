"""Finite stress tests for Recovering elliptic L-functions. Requires Python 3.10+."""
from math import sin, cos, log, sqrt, isqrt, pi, exp, fsum
from fractions import Fraction

def primes(n):
    return [p for p in range(2,n+1) if all(p%j for j in range(2,isqrt(p)+1))]

def curve(A,B,bad):
    ans={}
    for p in primes(2017):
        mult=[0]*p
        for x in range(p):
            mult[(x*x)%p]+=1
        ap=p-sum(mult[(x**3+A*x+B)%p] for x in range(p))
        if p in bad:
            assert abs(ap)<=1
        else:
            assert ap**2<=4*p
        ans[p]=(ap,0 if p in bad else p)
    return ans

def check_product(rows,x):
    # Root-power recursion avoids choosing square roots of complex numbers.
    t=log(x)
    a=log(2)
    direct=[0.,0.]
    base=0.
    atoms=[]
    tails=[0.,0.]
    for p,(ap,det) in rows.items():
        if p>x: continue
        u=log(p)
        for k,z in enumerate([0,a]):
            f=exp(-z*u/t)/p
            direct[k]-=log(1-ap*f+det*f*f)
        if det: base+=log(Fraction(p+1-ap,p))
        last,v=2,ap
        for j in range(1,151):
            z=v/(j*p**j)
            if p**j<=x:
                atoms.append((j*u,z))
            else:
                tails[0]+=z
                tails[1]+=z*(2*exp(-a*j*u/t)-1)
            last,v=v,ap*v-det*last
    S=fsum(c for _,c in atoms)
    B=fsum(u*c for u,c in atoms)
    power=fsum((2*exp(-a*u/t)-1)*c for u,c in atoms)
    allbad=fsum(-log(1-ap/p) for p,(ap,d) in rows.items() if p<=x and not d)
    assert abs(base+S+tails[0]-allbad)<2e-12
    assert abs(direct[0]-S-tails[0])<2e-12
    assert abs(2*direct[1]-direct[0]-power-tails[1])<2e-12
    # Integrate the step functions independently, including a possible terminal atom.
    J=lambda u: 2*(exp(-a*u)-1)/u
    integ=area=V=bs=ss=0.
    prev=0.
    for u,c in sorted(atoms)+[(t,0.)]:
        if prev:
            integ+=bs*(J(u/t)-J(prev/t))/t
            area+=ss*((u*u-prev*prev)-t*(u-prev))
            V+=bs*(u-prev)
        bs+=u*c
        ss+=c
        prev=u
    assert abs(V-area)<1e-10
    assert abs(power-(S-B/t-integ))<2e-12

def spectral(N):
    # Repeated ordinates have already been combined before evaluating moments.
    A=7.
    h=log(2)
    modes=[(1.4,2),(3.2,-1),(2*pi/h,3)]
    def U(t): return sum(2*m*sin(g*t)/g for g,m in modes)
    vals=[]
    for n in range(2,N+1):
        left=A*log(n)
        w=A*log(1+1/n)
        t=left+w*((n*117)%251)/251
        vals.append((w,t,U(t),U(t+h)-U(t)))
    tmax=A*log(N+1)
    def avg(f): return fsum(w*f(t,u,j) for w,t,u,j in vals)/tmax
    p=avg(lambda t,u,j:t*t)
    q=avg(lambda t,u,j:t*t*log(t/tmax))
    r=avg(lambda t,u,j:t*t*log(t/tmax)**2)
    l=avg(lambda t,u,j:u*t)
    k=avg(lambda t,u,j:u*t*log(t/tmax))
    mse=avg(lambda t,u,j:u*u)-(r*l*l-2*q*l*k+p*k*k)/(p*r-q*q)
    band=avg(lambda t,u,j:j*j)
    expected=sum(2*(m/g)**2 for g,m in modes)
    eb=sum(4*(m/g)**2*(1-cos(g*h)) for g,m in modes)
    assert abs(sin(modes[-1][0]*h))<1e-12
    assert abs(expected-mse)<.2*expected
    assert abs(eb-band)<.2*eb
    print("finite model  N=%d  fitted=%.6f (limit %.6f)  band=%.6f (limit %.6f)"%
          (N,mse,expected,band,eb))


def window_checks():
    """Test the local inversion, tent transform and adjoint, then spectral thresholding."""
    import cmath
    for abc in [(-1,0,{2}),(-25,0,{2,5}),(-1,1,{2,23})]:
        for p,(trace,det) in curve(*abc).items():
            u=Fraction(trace,p)*p
            v=Fraction(trace*trace-2*det,p*p)*(p*p)
            assert (u*u-v)/2==det
    def kernel(u):
        return exp(u)*max(0,1-abs(u))
    def quadrature(fun, left, right, count=4096):
        step=(right-left)/count
        return step*sum(fun(left+(j+.5)*step) for j in range(count))
    for z in [0j, .5+3j,-.5-4j,2j*pi/log(2),.26+2j*pi]:
        exact=(2*cmath.sinh((1+z)/2)/(1+z))**2
        approx=quadrature(lambda u: kernel(u)*cmath.exp(z*u),-1,1,32768)
        assert abs(exact)>1.e-5 and abs(exact-approx)<2.e-8
    # A step of height 1/log(p) at log(p) contributes through [H^{-1}(log p),log p).
    alpha=.2
    def atomweight(t):
        h=exp(-alpha*t)
        v=t-h
        for _ in range(8): v=t-exp(-alpha*v)
        assert abs(v+exp(-alpha*v)-t)<2e-13
        T=t-.35
        return quadrature(lambda u: kernel(u-T)*u*exp(alpha*u)/t, v,t)
    costs=[abs(atomweight(t)-kernel(.35)) for t in [10.,20.,30.,40.]]
    assert all(y<x/4 for x,y in zip(costs,costs[1:]))
    # A finite signed mock spectrum with weak true terms and spurious frequencies.
    # Include retained and discarded coefficients and exact cancellations.
    for R in [16,64,256,1024,4096]:
        m={j:(-1)**j*(1 if j%3 else .01) for j in range(1,R+1)}
        q={j:(-1)**(j+1)/j for j in range(1,2*R+1)}
        q[R+1]=.75  # A retained spurious frequency
        vals={j:m.get(j,0)+q[j] for j in q}
        keep={j for j in q if abs(vals[j])>1/sqrt(R)}
        delta=sum((vals[j]*(j in keep)-m.get(j,0))*cmath.exp(1j*j*log(7)) for j in q)
        bound=sqrt(len(q)*fsum(t*t for t in q.values()))+len(m)/sqrt(R)
        assert abs(delta)<=bound and 1<=len(keep-set(m))<=R*fsum(t*t for t in q.values())
    print("PASS: local inversion, five kernel frequencies, four moving cutoffs, five noisy models.")

if __name__=="__main__":
    xs=[5,7,8,9,16,25,31,49,125,169,257,499,1024,2017]
    for abc in [(-1,0,{2}),(-25,0,{2,5}),(-1,1,{2,23})]:
        rows=curve(*abc)
        for x in xs: check_product(rows,x)
    print("PASS: three curves, 42 cutoff tests including primes and prime powers.")
    for n in [20000,200000]: spectral(n)
    print("PASS: finite spectral tests. No inference about actual zero statistics.")
    window_checks()
