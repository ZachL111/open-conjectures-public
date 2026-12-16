"""Bounds on the Fourier series of log T for frequencies w >= 16."""
from fractions import Fraction
from functools import lru_cache

B = 12000
S = 10**12
D = 1000
# Lower approximations to exp(-j/D)
step = Fraction(1)
for k in reversed(range(1,8)):
    step = 1-step/(k*D)
expneg=[S]
for i in range(8*D):
    expneg.append((expneg[-1]*step).__floor__())


@lru_cache(None)
def J(i):
    if i==0:return (0,0)
    v=0
    q=S
    for j in range(1,401):
        q=q*expneg[i]//S
        v+=q//(j*j)
    return (16449*S//10000-v-S//400-10**6,1645*S//1000-v)


def check_integral(u,lower):
    # u in thousandths, all x between 0 and u, mesh 1/D
    least=min(J(u)[0]-J(2*u)[1]+J(i)[0]-J(2*i+2)[1]+J(u+i)[0]
              for i in range(u))
    if least<lower*S//1000:
        raise ArithmeticError((u,least/S))
    print('integral lower',u,least/S)


def arc(cap,M,upper):
    # Each bound rounded up in units of 1/S.
    C=[0]+[(3+2*cap**h+cap**(2*h))*S for h in range(1,26)]
    C=[-(-v//1) for v in C]
    worst=0
    for i in range(B//50-1,B//2):
        total=S//25
        for h in range(1,26):
            d=max(0,min(((i+1)*h)%B, (-((i+1)*h))%B)-h)
            b=S//(h*h)+1
            if i<B//50:
                a=C[h]*629*2500//(16*h*h*(628*2500-1040*h*h))+1
                b=min(b,a)
            elif d:
                # 2 sin(pi*d/B) >= (d/B)*(6.28-10.4*(d/B)^2)
                width=min(d*(628*B*B-1040*d*d),B//2*(628*B*B-1040*(B//2)**2))
                top=C[h]*100*B**3
                b=min(b,top//(M*h*width)+1,top*629*(i+1)//(h*width*16*100*B)+1)
            total+=b
        worst=max(worst,total)
    if worst>upper*S//1000:
        raise ArithmeticError((M,worst/S))
    print('harmonics upper',M,worst/S)


if __name__=='__main__':
    for u,lower,cap,M,upper in [(750,620,50,200,456),(1000,750,37,100,480),
                                (2000,1080,14,50,520),(4000,1250,2,25,590)]:
        check_integral(u,lower)
        arc(Fraction(cap,100),M,upper)
