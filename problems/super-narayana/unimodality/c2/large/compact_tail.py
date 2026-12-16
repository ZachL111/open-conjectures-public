"""Upper sums for the compact frequency integrals with rational enclosures."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bounds import sqrt_upper, exp_upper, exp_bounds

if not __debug__:raise RuntimeError('Enable assertions')
rows=[(40,55,310,0),(55,70,270,0),(70,85,230,0),(85,100,190,9),
      (100,125,170,14),(125,150,180,26),(150,200,200,40),
      (200,250,200,76),(250,300,180,135),(300,400,150,210),
      (400,600,100,380),(600,1600,60,270)]


def pos_exp(y):
    return 1/exp_bounds(F(y))[0]


def tail(s0,M,E,small):
    E=F(E,100)
    K=13 if small else 31
    hsum=0
    for a,b,c,h in rows:
        if a==600 and small:h=480
        for i in range(max(a,s0),b):
            x,y=F(i,100),F(i+1,100)
            alpha=F(c,1000)*min(1,x*x)
            e=max(E,1/(4*alpha))
            B=sqrt_upper(1+y*y)
            mult=min(B**4,B*(5 if small else 110),B*pos_exp(3*y*B/(2*M)))
            hsum+=mult*sqrt_upper(2*e)*exp_upper(2*(alpha*e+F(h*K,1000)))/100
    print('compact loss',s0,M,float(hsum))
    assert hsum<F('.36') if E==F('4.65') else hsum<F('.25')


if __name__=='__main__':
    assert (1+exp_upper(1))/(1-exp_upper(1))<F('2.17')
    assert F('2.17')**2*(1+exp_upper(4))/(1-exp_upper(4)) < 5
    assert (1+F(180,31))**2*F('2.17')<110
    assert pos_exp(3*16*sqrt_upper(257)/180)<110
    for s0,M,E in [(80,100,465),(75,86,700),(60,65,1000),(45,52,1300),
                   (40,43,1700),(40,31,1700),(40,13,1700)]:
        tail(s0,M,E,M==13)
