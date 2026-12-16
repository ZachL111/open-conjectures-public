"""Integer and rational checks for the signed-length contour estimates."""
from fractions import Fraction as F
from families import parts,family,admissible,partitions,coarsen
from low import cutoff
from bounds import PL,PU,exp_bounds,exp_upper as ex,sqrt_upper as root,log_upper as log,atan,integral_tail
from core import local
from local import certify,family as series,UNIT,SCALE
if not __debug__:raise RuntimeError('Enable assertions')


def shapes():
    ok={l for k in range(1,12) for l in partitions(k) if admissible(l)}
    assert len(ok)==120
    minimal={l for l in ok if not ok.intersection(coarsen(l))}
    assert minimal==set(parts)|{(1,)}
    assert len(parts)==17
    count=0
    for lam in parts:
        K=sum(lam)+1
        assert 2<=len(lam)<=3 and lam[0]<=K//2
        for kind in 'BCD':
            L=cutoff(lam,kind)
            count+=sum(j//(K-1) if kind=='B' else j-(kind=='D') for j in range(1,L))
            N0=K*L
            assert 500<=N0<=960
            scale=2048
            def values(i):
                if kind=='B':return family(lam,(K-1)*scale,i,'B')
                if kind=='C':return family(lam,scale,i,'C')
                return family(lam,i,scale,'C')
            a,b=values(0)
            N=K*scale*(K-1 if kind=='B' else 1)
            for i in range(scale):
                c,d=values(i+1)
                lo=sum(min(j,t)**3 for j,t in zip(a,c))-sum(max(j,t)**3 for j,t in zip(b,d))
                hi=sum(max(j,t)**3 for j,t in zip(a,c))-sum(min(j,t)**3 for j,t in zip(b,d))
                assert 5*lo*N0>=22*36*N**3
                assert F(hi,36*N**3)+F(1,24*N0)<F('.028')
                a,b=c,d
    print('Admissible 120 minimal 18 finite',count)


def lchecks():
    for top,b in [(1,'.148'),(2,'.112')]:
        for a in range(0,top*UNIT,8):
            m,p,_=series(a,a+8,False)
            assert F(p.lo*SCALE,m.hi*m.hi)>F(b)
    assert 6*F('.148')*F('4.4')>F('3.8')
    assert 6*F('.112')*F('4.4')>F('2.9')
    assert F('.50')-F('1.40')*F('.40')**2>F('.27')
    certify(1,2048,1,45,56,10)
    certify(2,3072,2,45,62,25)
    certify(4,768,4,30,57,68,True)
    certify(6,512,6,27,56,100,True)
    certify(1,5120,1,42,None,38)
    for args in [(F('3.8'),45,56,10,True),(F('2.9'),45,62,25,False),
                 (10,30,57,68,False),(32,27,56,100,False),(35,27,73,155,False)]:
        local(*args)
    assert sum(integral_tail(12,F('.18'),j) for j in (0,4))<F('1e-6')


def constants():
    lo=16*atan(F(1,5),14)-4*atan(F(1,239),7)
    hi=16*atan(F(1,5),15)-4*atan(F(1,239),6)
    assert F('1.644934066848')<lo*lo/6 and hi*hi/6<F('1.644934066849')
    a,b=exp_bounds(F('.001'))
    assert F('.999000499833')<a and b<F('.999000499834')
    assert 2*ex(16)/(1-ex(32))<F(1,4000000)
    c=ex(16)/(1-ex(16))**2
    y2=16**2+2*16+2
    y3=16**3+3*y2
    y4=16**4+4*y3
    assert c*y2<F('.0001')
    assert c*(2*y2+y3)<F('.001')
    assert c*(6*y2+y4)<F('.02')
    assert 4*PU**2/3<F('13.2')
    for j,v in enumerate([271,738,2008,5459,14841,40342],1):
        assert ex(j)*v<100
    assert ex(7)*960<1
    print('Moment and scalar enclosures passed')


def tails():
    total=0
    for a,b,g in [(40,45,80),(45,50,150),(50,60,185),(60,75,300),(75,85,220),
              (85,100,290),(100,150,445),(150,175,300),(175,200,400),(200,250,550),
              (250,300,800),(300,500,1000),(500,1600,1060),
              (1600,2400,1100),(2400,3200,1100),(3200,4800,1100)]:
        total+=ex(F(g,100))*F(b-a,100)*(1+F(101*b,10000))
    assert total<F('.24')
    assert PU/22+F('1.01')*PU**2/2<6
    for M,e,g in [(500,9,45),(250,16,78),(125,28,150),(62,51,250),(32,87,450),(25,107,545),(22,119,600)]:
        assert (1+F(1,M)+log(M)/2)/M<F(e,1000)
        assert 6*root(F('13.2')*M)*M*M*ex(F(g*M,1000))<F('.13')
    E=F('3.8')
    assert root(E)*(integral_tail(2,F('.42')*E,0)+F('.384')*E*integral_tail(2,F('.42')*E,4))<F('.05')
    N=960
    assert root(F('.028')*N)*PU*N*(1+F('.057')*PU*N**3)*ex(30)<F('.24')
    print('Integrated costs passed')


if __name__=='__main__':
    shapes()
    constants()
    lchecks()
    tails()
