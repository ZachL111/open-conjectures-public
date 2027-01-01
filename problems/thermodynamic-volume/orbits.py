"""Numerical tests of the mass variation on a smooth Einstein cluster."""
from math import exp, pi, sqrt
from scipy.integrate import solve_ivp, quad

def bump(s):
    return exp(-1/(s*(1-s))) if 0 < s < 1 else 0.

norm = quad(bump, 0., 1., epsabs=1e-15, epsrel=3e-14)[0]
def beta(s):
    return bump(s)/norm

def integrate(fun, init, step=1/40, dense=False):
    sol = solve_ivp(fun,(0.,1.),init,method="DOP853",max_step=step,
                    rtol=2e-13,atol=2e-15,dense_output=dense)
    assert sol.success, sol.message
    return sol.sol if dense else sol.y[:,-1]

primitive = integrate(lambda s,y:[beta(s)],[0.],1/100,True)
Q2, m0, mass = .5, .75, .25
k = 8*pi/3
t0 = 1/(8*pi)

def data(s,R):
    r = R*(1+s)
    m = m0 + mass*primitive(s)[0]
    f = 1 - 2*m/r + Q2/r**2
    D = 1 - 3*m/r + 2*Q2/r**2
    L = (m*r - Q2)/D
    E = f/sqrt(D)
    dm = mass*beta(s)
    return r,m,f,D,L,E,dm,dm/E

def responses(R, step):
    # Start with an unnormalized lapse n(0)=1. Normalize it at the end.
    def rhs(s,y):
        z,ms,mq,ss,sq,qq,X,rest,matter,phi = y
        r,m,f,D,L,E,dm,a = data(s,R)
        w = dm/(r*f)
        rr = (m - 6*m*m/r + 9*m*Q2/r**2 - 4*Q2**2/r**3)/(r**3*E*D)
        rm,rq = (1+3*L/r**2)/(r**2*E), r/E
        mm = -E/(r*f)**2 - rm**2/rr
        mix = E*r/(2*f*f) - rm*rq/rr
        pp = -E*r**4/(4*f*f) - rq*rq/rr
        assert rr>0 and -5/r <= mm < 0 and mix < -r*r/2 and pp<0
        return [w,-w*ms,w*(r**3/2-mq),
                -w*ss+a*mm*ms**2,
                -w*sq+a*ms*(mm*mq+mix),
                -w*qq+a*(mm*mq**2+2*mix*mq+pp),
                exp(z)*w*r**3,a,exp(z)*dm*(1+L/(r*r+L)),exp(z)*w/r]
    z,T,mq,A,sq,qq,X,rest,matter,phi = integrate(
        rhs,[0,t0,.5,4*t0**2,6*t0,0,1,0,0,1],step)
    N = exp(-z)
    X *= N
    assert abs(T-t0*N)<1e-12
    assert abs((2*mq-X)/X) < 1e-11
    assert abs(2*pi*T+N*(Q2*phi+matter)-1) < 1e-11
    cap = (2*R)**3 - ((2*R)**3-1)*sqrt(
        (1-1/R+Q2/(2*R)**2)/(1-m0/R+Q2/(2*R)**2))
    assert .98*R*R/4 < X < cap
    V,B,C = k*mq,k*sq,k*k*qq
    cp,cv = T/A,T/(A-B*B/C)
    kt,ks = (-C+B*B/A)/V,-C/V
    assert cp>cv>0 and kt>ks>0
    return N,X/8,cp,cv,kt,ks

def new_mass(R,q):
    # Re-solve at q>=0 with rest masses and L=ell^2 frozen.
    def rhs(s,y):
        r0,_,_,_,L,_,_,a = data(s,R)
        m,r = y[0],r0
        for _ in range(8):
            g = q*r**6 + m*r**3 - (Q2+L)*r**2 + 3*L*m*r - 2*L*Q2
            gp = 6*q*r**5 + 3*m*r**2 - 2*(Q2+L)*r + 3*L*m
            dr = g/gp
            r -= dr
            if abs(dr)<1e-13*r:
                break
        assert abs(dr)<1e-11*r and .99*r0<r<1.01*r0
        f = 1-2*m/r+Q2/r**2+q*r**2
        return [a*sqrt(f*(1+L/r**2))]
    return integrate(rhs,[m0+.5*q],step=1/70)[0]

def check():
    print("R    N_h          V/V_Sch       C_P         C_V         kappa_T       kappa_S      rel.err.")
    for R in (20,40,100,200):
        row=responses(R,1/80)
        assert max(abs(a/b-1) for a,b in zip(row,responses(R,1/40)))<5e-10
        dq=1.e-4/R**3
        # Five-point forward derivative in q. V/V_Sch = (dM/dq)/4.
        masses=[new_mass(R,i*dq) for i in range(5)]
        assert abs(masses[0]-1)<1.e-12
        ratio=sum(a*(b-masses[0]) for a,b in zip((48,-36,16,-3),masses[1:]))/(48*dq)
        err=abs(ratio/row[1]-1)
        assert err < 5e-7, (R,ratio,row[1])
        print("%-4d %.9f  %12.7f  %.7f   %.7f   %12.4f  %12.4f   %.2g"
              % (R,*row,err))
    print("Equilibrium, Smarr, response and pressure variation checks passed.")

if __name__=="__main__":
    check()
