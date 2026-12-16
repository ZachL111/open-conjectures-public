"""Exact scalar checks for tilted angular tails."""
from fractions import Fraction as F
from local_b import PL,PU,exp_upper as ex,exp_bounds,certify
from bounds import sqrt_upper as root,log_upper as log,atan,integral_tail


def pos(x):
    return 1/exp_bounds(F(x))[0]


def constants():
    lo=16*atan(F(1,5),14)-4*atan(F(1,239),7)
    hi=16*atan(F(1,5),15)-4*atan(F(1,239),6)
    assert F('1.644934066848')<lo*lo/6 and hi*hi/6<F('1.644934066849')
    a,b=exp_bounds(F('.001'))
    assert F('.999000499833')<a and b<F('.999000499834')
    for M,e in [(600,9),(300,16),(150,29),(100,41),(50,74),(40,90)]:
        assert (F('1.73')+log(M)/2)/M<F(e,1000)
    assert log(2)+1+F(1,40)<F('1.73')
    assert 2*ex(16)/(1-ex(32))<F(1,4000000)
    assert 16*16*ex(16)/(1-ex(16))**2<F(1,20000)
    assert (16*16+32+2)*ex(16)/(1-ex(16))**2 < F(1,10000)
    assert (F(256,40)+256+32+2)*ex(16)/(1-ex(16))**2 < F(1,10000)
    print('constant enclosures passed')


def compact():
    rows=[(30,50,340,0),(50,70,270,0),(70,80,230,0),(80,100,190,0),
        (100,125,175,12),(125,150,200,25),(150,200,210,55),(200,250,210,80),
        (250,300,200,120),(300,400,160,300),(400,800,140,400),(800,1600,80,380)]
    for s,E in [(60,18),(50,38),(40,34),(30,60)]:
        total=0
        for a,b,c,h in rows:
            for i in range(max(s,a),b):
                alpha=F(c,1000)*min(F(i,100)**2,1)
                assert alpha*E>F(1,2)
                total+=(1+F('1.01')*F(i+1,100))*root(E)*ex(E*alpha+F(h,1000)*40)
        assert total/100<F('.39')
        print('compact loss',s,E,float(total/100))


def odd():
    assert PL-PL**3/(6*50**2)>F('3.13')
    assert PL/2-PL**3/(48*50**2)>F('1.56')
    log8=6*sum(F(1,3)**(2*i+1)/(2*i+1) for i in range(12))
    coth=(1+ex(F('1.5')))/(1-ex(F('1.5')))
    for s,d,c in [('3.13','.09','.420'),('1.56','.17','.491')]:
        s,d,c=map(F,(s,d,c))
        assert 1/(4*s)+F(1,200)<d
        loss=c*log8+F('.5')-d-d*log(1/(2*d))-log(coth)
        assert loss>F('.672')
    assert F('.5')-1/(4*F('3.13'))>F('.42')
    v=F('.125')
    sh=(pos(v)-exp_bounds(v)[0])/2
    assert 2*v/(PU*sh*coth)>F(1,3)
    ch=(pos('.5')+ex(F('.5')))/2
    for a,d in [('.3125',True),('.5',False)]:
        x=F(a)
        g=(1+((x-x**3/6)/sh)**2)/coth**2
        z=F('.9375')
        t=((z-z**3/6)/ch)**2 if d else 0
        assert g>pos(2*F('.752')-t)
    print('thin Gaussian-type product bounds passed')


def harmonic():
    assert PU/40+F('1.01')*PU**2/2<6
    for M,K,c in [(40,40,'.38'),(200,50,'.38'),(300,75,'.30')]:
        assert 6*root(F('6.6')*M)*M**2*ex(F(c)*K)<F('.05')
    k=50
    assert root(2*k)*F('1.1')*16**2*F(3,16)**k/(k-2)<F('1e-10')
    assert 6*root(F('6.6')*200)*200**2*ex(F('.672')*k)<F('1e-5')
    print('high angle loss below .051')


def sector():
    certify(1,5120,2,42,None,150)
    certify(1,6144,2,20,None,1200)
    certify(2,3072,2,45)
    certify(2,5120,2,30)
    certify(2,6144,2,F(15,2))
    E=18
    assert 2*root(E)*F('13.2')*ex(F('.45')*E)<F('.04')
    # For x<=.25, both sqrt(E) exp(-.42 E s^2) and the
    # same product times E decrease on E>=18 when s>=1.
    assert root(E)*(integral_tail(1,F('.42')*E,0)+
        F('1.515')*E*integral_tail(1,F('.42')*E,4))<F('.04')
    assert root(E)*(1+F('12.12')*E*81)*ex(F('.20')*E*F('2.5')**2)/2<F('.001')
    assert PU**4/16*F(6,5)**4<13
    assert F('7.005')/12<F('.584') and F('4.01')**2<F('16.1')
    assert (F('1.01')+16**2)**2 < 66055
    assert F(3,16)*pos('.292') < exp_bounds(F('.46'))[0]
    def loss(k):
        return root(F('.584')*k)*(F(13,81)+F('1.01')*52/18+F('8.08')*k/3)
    # For beta >= .25 bound k by m.
    assert loss(600)*F('16.1')*600**4*ex(F('.078')*600)<F('.01')
    assert loss(50)*66055*ex(F('.46')*50)<F('.01')
    assert loss(50)*66055*(F(3,16)*pos('.292'))**50<F('.01')
    # For beta smaller, 50<=k<=150 gives m>=600. Need
    # .38 k + .42 k log(150/k) minus 1.5 log k minimized at ends.
    for k in (50,150):
        assert loss(k)*F('16.1')*600**4*ex(F('.38')*k)*F(k,150)**(42*k//100)<F('.01')
    print('sector bounds passed')


if __name__=='__main__':
    constants()
    compact()
    odd()
    harmonic()
    sector()
