"""Additional checks for the large angular and sector bounds."""
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bounds import sqrt_upper as root, exp_upper as ex, exp_bounds, atan, log_upper as log, PL, PU
from local import certify
from far import check_integral, arc
from mini import verify


def pos(x):
    return 1/exp_bounds(F(x))[0]


def constants():
    lo=16*atan(F(1,5),14)-4*atan(F(1,239),7)
    hi=16*atan(F(1,5),15)-4*atan(F(1,239),6)
    assert F('1.644934066848')<lo*lo/6 and hi*hi/6<F('1.644934066849')
    a,b=exp_bounds(F('.001'))
    assert F('.999000499833')<a and b<F('.999000499834')
    for M,err in [(130,28),(100,34),(77,43),(65,49),(32,88),(31,91),(13,182)]:
        assert (F('1.08')+log(M)/2)/M<F(err,1000)
    # Compact tails past 16.
    assert 2*ex(16)/(1-ex(32))<F(1,4000000)
    assert 16*16*ex(16)/(1-ex(16))**2<F(1,20000)
    assert (16*16+32+2)*ex(16)/(1-ex(16))**2+32*ex(16)/(1-ex(32))<F('.001')
    assert 2*ex(8)/(1-ex(16))<F('.001')
    # Integral error table from inner.md.
    assert ex(PL/F('.8'))/(1-ex(PL/F('.8'))) < F('.026')*F('.8')
    assert root(F('2.1'))+F('.026')+F('1.5')/13<F('1.6')
    assert 3*2*F('2.761')*ex(F('2.760'))<F('1.1')
    for M,w in [(43,F('.8')),(13,F('.4'))]:
        B=root(1+w*w)
        assert B*pos(3*w*B/(2*M))<F('1.35')
        assert exp_bounds(3*w*B/(2*M))[0]>F('.95')
    print('scalar constants passed')


def gaussian():
    # sinc bound, numerator bound, and squared-sine sums
    assert (pos(F('.08'))-exp_bounds(F('.08'))[0])/F('.16')<F('1.002')
    assert 2/(PU*F('1.002'))>F('.63')
    assert (1+ex(F('.912')))/(1-ex(F('.912')))<4*F('.63')
    assert PL-PL**3/(6*30**2)>F('3.13')
    assert PL/2-PL**3/(48*30**2)>F('1.56')
    z=F('.456')
    sinh=(1/ex(z)-ex(z))/2
    assert 8*sum(F(1,3)**(2*i+1)/(2*i+1) for i in range(12))>F('2.7725887222')
    for s,d,c,u in [('3.13','.09','.420','.66'),('1.56','.17','.491','.821')]:
        s,d,c,u=map(F,(s,d,c,u))
        assert F('.5')+1/(2*s)<u and 1/(4*s)+F(1,120)<d
        loss=c*(-log(F('.08')*16)+F('2.7725887222'))
        loss+=F('.5')-d-d*log(1/(2*d))-log(1+u/sinh**2)/2
        assert loss>F('.59')
    print('small Gaussian bound passed')


def far_integrals():
    def coth_half(a):
        y=ex(F(a))
        return (1+y)/(1-y)
    assert root(PU**2+F(1,169))<F('3.15')
    assert coth_half('.4')**2*coth_half(1)<56
    assert F('3.15')*coth_half(1)**2*coth_half(4)<F('15.4')
    assert 2*F(32,31)*pos('.4')<F('3.1')
    assert F('3.1')*F('.4')*pos('.8')<3
    for M,c,k,h,target in [(F('77.5'),F('.70'),31,177,'.041'),
                         (13,F('1.12'),13,F('15.4'),'.051'),
                         (31/F('.075'),F('.80'),31,3,'.011')]:
        assert root(F('13.2')*M)*h*PU*M*M*ex(c*k)<F(target)
    assert 31*31*root(31)*16/(59*4**60)<F('1e-10')
    print('far integral bounds passed')


def sector():
    verify(300,300,3333,16000,95,False)
    check_integral(750,620)
    check_integral(650,556)
    arc(F('.48'),69,496)
    arc(F('.55'),130,467)
    assert F('.620')-F('.496')-(F('1.08')+log(69)/2)/69>F('.077')
    assert F('.556')-F('.467')-(F('1.08')+log(130)/2)/130>F('.061')
    # Near sector transition.
    E=F('4.65')
    total=0
    for a,b,c in [('1','1.25',35),('1.25','1.5',27),('1.5','1.65',20),('1.65','1.8',13)]:
        a,b=F(a),F(b)
        certify(3,(3*b*1024).__ceil__(),3,c)
        H=1/(1-(F('2.01')*b)**2/24)
        total+=(b-a)*root(2*E)*H*pos(3*b*H/260)*ex(2*F(c,100)*E*a*a)
    assert total<F('.14')
    # Weighted maximum modulus bounds
    assert (2+F(1,52))**5-1 < 1200*F('.028')
    assert F(2,12)+F(1,12*52)<F('.169')
    assert F('.095')-F('.169')*F('.75')**2/2>F('.047')
    assert F('.047')>(F('.015')+F(2,24)+F(1,24*52))*F('.65')**2
    assert 1+pos(F(1,65))<F('2.02')
    assert 4*(1+F(1,130))*pos(1)+1 < 12
    assert 4*(2+F(1,130))*pos(1) < 23
    assert H*pos(3*b*H/260)<F('2.35')
    assert root(5*ex(1))<F('1.36')

    for w,mult,h in [('2',55,'.14'),('2.5',40,'.19'),('16',3840,'.26')]:
        w=F(w)
        assert (F('1.01')+w*w)*mult*F('1.36')*ex(2*F(h)*31)<F('.14')
        assert 12*root(1+w*w)*pos(3*w*root(1+w*w)/260)<mult
    k=52
    assert root(4*k)*F('4.01')*(k/F('.4'))**2*12*56*F('3.15')*(k/F('.4'))*ex(F('.84')*k)<F('.14')
    k=31
    assert 4*root(k)*F("2.02")*pos(1)*(k+1)*F('4.01')*(k/F('.075'))**2*ex(F('.77')*k)<F('.14')
    assert PU**2*F('.14')/F('7.2')<F('.20')
    print('sector integral bounds passed')


if __name__=='__main__':
    constants()
    gaussian()
    far_integrals()
    sector()
