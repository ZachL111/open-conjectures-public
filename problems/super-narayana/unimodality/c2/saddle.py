"""Rational local-integral estimates for the two-product difference."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from core import attenuation


def local(E,c,C,d,small):
    c=F(c,100)
    C=F(C,100)
    d=F(d,100)
    total=0
    for j in range(1200):
        a,b=F(j,100),F(j+1,100)
        if small:
            lo,hi=1,F(21,10)
        else:
            s2=min(F(36,100),b*b/(2*E))
            lo,hi=1-F(3,2)*s2,(1+s2)**2
        val=lo-hi*(d*b**3+F(21,10)*b)**2/(4*E)
        if val>=0:
            t=val*attenuation(C*b*b)[0] if b<=2 else 0
        else:
            t=max(val,-hi)*attenuation(c*a*a)[1]
        total+=t
    lower=total/100-F(1,10**6)
    if lower<F(33,100):raise ArithmeticError(lower)
    print('local lower bound',E,float(lower))


if __name__=='__main__':
    local(18,40,62,50,True)
    local(16,23,56,82,False)
    local(39,18,56,135,False)
    local(48,27,73,210,False)


def low():
    n=2132
    p=[1]+[0]*n
    for a in range(2,n+1):
        for _ in range(2):
            for j in range(a,n+1):
                p[j]+=p[j-a]
    for j in range(130,n+1):
        if p[j] <= 6*sum(p[:j-130])+3*max(1,p[j-130]):
            raise ArithmeticError(j)
    print('low coefficients through',n)


def harmonics():
    from far import check_integral, arc
    from bounds import log_upper
    for u,lower,cap,M,upper,c in [(750,620,50,130,466,125),
                                (1000,750,37,65,497,200),
                                (2000,1080,14,32,554,420),
                                (4000,1250,2,18,630,470)]:
        check_integral(u,lower)
        arc(F(cap,100),M,upper)
        assert F(lower-upper,1000)-(F('1.06')+log_upper(M)/2)/M>=F(c,1000)


def scalars():
    from bounds import sqrt_upper, exp_upper, log_upper, PL, PU, tail
    assert PU**2*2*18**2/3<2132
    assert ((2+F(1,130))**5-1)/1200<F('.0266')
    assert F(1,6)-F('.0266')>F('.14')
    assert (F('2.01')**2/24-1)**4*F('2.10')>1
    assert exp_upper(PL/F('.6')) < F('.006')/F('1.006')
    assert 12*F('1.645')+26+F(20,18)<F('46.9')
    assert 2*F('46.9')*F('.3')**2/(24*F('1.6'))<F('.23')
    assert 2*F('1.645')/F('1.6') < F('2.10')
    for a,b,k,E in [('1','1.04','.144',16),('1.04','1.15','.160',16),
                    ('1.15','1.4','.210',16),('1.4','2','.348',16),
                    ('2','2.5','.796',39),('2.5','3','1.23',39),
                    ('3','3.25','1.65',48),('3.25','4','1.80',48),('4','6','2.35',48),('6','8','3.04',48)]:
        lower=max(F(18),130/F(b))
        assert PL**2/3-2*tail(a)[1]+tail(2*F(a))[0] > F(k)
        assert lower*F(k)-2 >= E
        if F(a)>=3:assert F(k)-2/lower>=F('1.6')
    # u >= 4, compact frequencies
    for u,M,c in [(4,26,'.50'),(5,18,'.81')]:
        assert PL**2*4/30-(F(1,2)+PU/(8*F('.30')))/M-3*tail(u)[1]/2>F(c)
    for a,b,c in [(F('.5'),1,'.17'),(1,2,'.61'),(2,16,'.70')]:
        assert (PL**2*a*a/(6*(1+a*a))-(log_upper(1+b*b)/2+PU*b/8)/18
                -6*exp_upper(4)/(1-exp_upper(8))>F(c))
    print('variance, multiplier and compact bounds passed')


def tails():
    from bounds import sqrt_upper as root, exp_upper as ex, PU
    m=130
    small=root(F('2.02')*m)*2*F('2.72')*(m+1)*(
        ex(F('.081')*m)/2+ex(F('.1215')*m)+PU*m*ex(F('.22')*m))
    assert small < F('.16')
    def first(a,c):
        a,c=F(a),F(c)
        b=2*c*m
        i=1/(2*b*a)
        j=(a+i)/(2*b)
        k=(a**3+3*j)/(2*b)
        return root(F('13.2')*m)*ex(b*a*a)*(i+2*j+k)
    assert max(first('.60','.036'),first('.35','.098'),
               first('.30','.138')+first('.65','.106')) < F('.26')
    mid=root(F('13.2')*m)*(F('3.25')**2*ex(F('.082')*m)/2+
                          150*ex(F('.15')*m)+13*257**2*ex(F('.24')*m))
    assert mid<F('.006')
    for M,c in [(26,F('.50')),(18,F('.81'))]:
        assert root(F('13.2')*M)*F('1.25')**2*ex(F('.18')*c*M)/(F('1.2')*c*M)<F('.18')
    M=18
    assert root(F('13.2')*M)*(2*ex(F('.34')*M)+25*ex(F('1.22')*M)+14*257**2*ex(F('1.4')*M))<F('.07')
    for M,c in [(65,F('.20')),(32,F('.42')),(18,F('.47'))]:
        assert root(F('13.2')*M)*15*M*PU*M*ex(2*c*M)<F('.011')
    print('all tail bounds passed')


if __name__=='__main__':
    low()
    harmonics()
    scalars()
    tails()
