"""Check all strict race certificates with Arb. Python 3.10+, python-flint 0.9.0.
All real comparisons use rigorous balls. Run without -O.
"""
from math import isqrt, perm
from pathlib import Path
from itertools import permutations
from constants import arb, dirichlet_char, const, ctx

if not __debug__:
    raise RuntimeError('Run with assertions enabled')
ctx.prec=105
data={}
for line in Path(__file__).with_name('points.txt').read_text().splitlines():
    q,*pts=map(int,line.split())
    assert pts == sorted(pts, key=abs) and q not in data
    data[q]=pts
assert list(data)==[q for q in range(5,101) if all(q%p for p in range(2,isqrt(q)+1))]

def prime_powers(N):
    # Mark each prime with 1 and each higher prime power with 2.
    a=bytearray([1])*(N+1)
    a[0]=a[1]=0
    powers={}
    for p in range(2,isqrt(N)+1):
        if not a[p]: continue
        a[p*p::p]=bytes((N-p*p)//p+1)
        t=p*p
        while t<=N:
            powers[t]=p
            t*=p
    for t in powers:a[t]=2
    return a,powers

def samples(q,pts,sieve,powers):
    f=q-1
    Z,h=const(q)
    if q == 5:
        assert all(abs(z) < 1 for z in Z) and abs(h) < 1
    A=[arb(0) for _ in range(q)]
    B=A.copy()
    inv=[0]+[pow(i,-1,q) for i in range(1,q)]
    bias=[0]*q
    for i in range(1,q):bias[i*i%q]+=1
    n=1
    for m in sorted(pts,key=abs):
        N=abs(m)
        while n<N:
            i=sieve.find(b'\x01',n+1,N+1)
            j=sieve.find(b'\x02',n+1,N+1)
            if i<0 and j<0:
                n=N
                break
            stop=N if j<0 else j-1
            while 0<=i<=stop:
                t=i%q
                if t:
                    l=arb(i).log()
                    A[t]+=l
                    B[t]+=l/i
                i=sieve.find(b'\x01',i+1,stop+1)
            if j<0:
                n=N
                break
            t=j%q
            if t:
                l=arb(powers[j]).log()
                A[t]+=l
                B[t]+=l/j
            n=j
        x=arb(N)+arb(1)/2
        r=x.sqrt()
        r0=-(1-1/x**2).log()/2
        r1=((x+1)/(x-1)).log()/2
        if m>0:
            V=[A[i]-Z[i-1] for i in range(1,q)]
            V[0]+=h+(x.log()-r0-r1)/2
            V[-1]+=(x.log()-r0+r1)/2
            V=[f*v/r for v in V]
        else:
            V=[-B[inv[i]]-Z[i-1] for i in range(1,q)]
            V[0]+=(r1+r0)/2
            V[-1]+=(r1-r0)/2
            V=[f*v*r for v in V]
        yield m,[arb(0)]+[v-b for v,b in zip(V,bias[1:])]

def obstruction_bounds():
    # Scalar estimates only. This does not test relations among zero ordinates.
    T,H=10**40,10**78
    logmax=arb(40*(T+5)).log()
    assert 1/(arb(35)/32).log() < 20
    assert 20*arb(440).log()<130
    assert 120*logmax*(1+2*(1+arb(T).log())) < 10**7
    assert 60*(T+1)*logmax < 10**45
    assert 6+64*(arb.pi()**2/6-1) < 48
    u=arb(80*(T-1)).log()
    assert 48*2*120**2*(u**2+2*u+2)/(T-1) < arb('1e-28')
    assert arb(H)/(4*10**24) > 10**45*arb(2*H+1).log()
    assert 2*H**2 < 10**157
    assert 1887422*(arb('1e-11').exp()-1)<arb('0.001')
    assert arb('0.003')-2*10**6*arb('1e-11')>arb('0.002')
    print('Scalar bounds for the finite obstruction passed. Relations untested.')

def extra(samples5):
    # A sign change certifies at least one zero. All possible ordinates
    # in this interval and all multiplicities >= 1 are covered.
    c=dirichlet_char(5,4)
    a=arb('6.648453')
    b=arb('6.648454')
    assert c.hardy_z(a).real>0 and c.hardy_z(b).real<0
    g=a.union(b)
    for k in (2,3):
        assert dirichlet_char(5,k).hardy_z(g).real < 0
    for order,m in [('1423',-65729),('1432',1887421),('4132',-67003)]:
        y=(arb(abs(m))+arb(1)/2).log()*(1 if m>0 else -1)
        u=(g*y).cos()
        v=(g*y).sin()
        den=arb(1)/4+g*g
        A=-(u+2*g*v)/den
        B=(2*g*u-v)/den
        # Re[(A+iB)(exp(i theta)-1)] = A(cos theta-1)-B sin theta.
        # Prove the shifted real part positive on the entire arc.
        assert A<0
        for alpha in [arb.pi()*2/3,arb.pi()]:
            gain=A*(alpha.cos()-1)-B*alpha.sin()
            assert gain+A>0
            w=[samples5[m][i]+gain*(1 if i in [1,4] else -1) for i in map(int,order)]
            assert all(x-z>arb('0.003') for x,z in zip(w,w[1:])), (order,w)
        print('Arc',order,m,'margin > 0.003')

def check(q,pts,sieve,powers):
    k=4 if q in (7,11,13,17) else 3
    bits=[[0 for j in range(q)] for i in range(q)]
    R=range(1,q)
    d=arb('0.0005')
    sample5={}
    for t,(m,V) in enumerate(samples(q,pts,sieve,powers)):
        bit=1<<t
        if q==5:sample5[m]=V
        for i in R:
            c=V[i]-d
            row=bits[i]
            for j in R:
                if c>V[j]: row[j]|=bit
    if k==4:
        for a,b,c,e in permutations(R,k):
            assert bits[a][b]&bits[b][c]&bits[c][e],(q,a,b,c,e)
    else:
        for a,b,c in permutations(R,k):
            assert bits[a][b]&bits[b][c],(q,a,b,c)
    print('q',q,'k',k,'orders',perm(q-1,k),'samples',len(pts),flush=True)
    if q==5:
        missing=[]
        for u in permutations(R,4):
            a,b,c,e=u
            name=''.join(map(str,u))
            candidates=bits[a][b]&bits[b][c]&bits[c][e]
            if candidates:
                i=(candidates&-candidates).bit_length()-1
                print(name,pts[i])
            else:missing.append(name)
        assert missing==['1423','1432','4132'],missing
        extra(sample5)
        obstruction_bounds()

if __name__=='__main__':
    import sys
    moduli=[int(x) for x in sys.argv[1:]] or list(data)
    sieve,powers=prime_powers(max(abs(t) for q in moduli for t in data[q]))
    for q in moduli:
        check(q,data[q],sieve,powers)
    print('All requested checks passed.')
