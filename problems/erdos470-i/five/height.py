"""Integer certificate for the last three excess-15 boxes after the exponent search."""
from itertools import product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")
bound = 10**120
tiny = [11,23,29,47,79,149,277,307,647,701,1123,2347,3851,4013,4969,9851,
        12479,21529,26183,30941,104281,293459,3147161,5229043,62060021,778986167,16148168401]

def jac(a,n):
    assert n>0 and n%2
    sign=1
    a%=n
    while a:
        if a%2==0:
            a//=2
            if n%8 in (3,5): sign=-sign
        else:
            if n%4==a%4==3: sign=-sign
            a,n=n%a,a
    return sign if n==1 else 0

def root(x,p):
    """Supply one root, checked by squaring. Nonresidues use Euler's criterion."""
    a=x%p
    assert a
    if pow(a,(p-1)//2,p)==p-1:
        return None
    odd=p-1
    while not odd%2:odd//=2
    s=((p-1)//odd).bit_length()-1
    z=2
    while pow(z,(p-1)//2,p)!=p-1:z+=1
    u=pow(z,odd,p)
    r=pow(a,(odd+1)//2,p)
    t=r*r*pow(a,-1,p)%p
    while t!=1:
        i=1
        while pow(t,1<<i,p)!=1:i+=1
        assert i<s
        v=pow(u,1<<(s-1-i),p)
        u=v*v%p
        r=r*v%p
        t=t*u%p
        s=i
    assert r*r%p==a
    return r

def residues(m,h):
    mod=1
    roots=[0]
    for p in tiny:
        if h%p:continue
        r=root(-15*pow(2*m,-1,p),p)
        if r is None:return 1,[]
        inv=pow(mod,-1,p)
        roots=[x+mod*((y-x)*inv%p) for x in roots for y in (r,-r)]
        mod*=p
    return mod,roots

def geometric(p,b):return (p**(b+1)-1)//(p-1)

bad={3083,16497763013}
with open('roots.txt',encoding='ascii') as file:
    for line in file:
        e,p,a,b=map(int,line.split())
        if e==15:bad.add(b)
assert all(jac(-30,b)==-1 for b in bad)
assert len(set(tiny))==len(tiny)
assert all(p%2 and p>2 and all(p%v for v in range(3,isqrt(p)+1,2)) for p in tiny)

def allowed(p,b):
    j=geometric(p,b)
    if j%5==0 or j%9==0:return False
    if j%3==0:j//=3
    return jac(-30,j)==1 and all(j%v for v in bad)

def sieve(n):
    flags=bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if flags[p]:flags[p*p::p]=bytes(1+(n-p*p)//p)
    return [i for i in range(2,n+1) if flags[i]]

primes=sieve(5338516)
small=prod(p for p in primes if p<=10000)
def check(base,minimum,lower,upper):
    pool=[q for q in primes if lower<=q<=upper]
    m0=prod(p**a for p,a in zip(base,minimum))
    options=[]
    for p,a in zip(base,minimum):
        choices=[]
        power=a
        while m0*lower**6*p**(power-a)<=bound:
            if allowed(p,power):choices.append(power)
            if p in (3,17):break
            power+=2
        options.append(choices)
    steps=total=rough=divisible=0
    for aa in product(*options):
        m=prod(p**a for p,a in zip(base,aa))
        if m*lower**6>bound:continue
        h=prod(geometric(p,a) for p,a in zip(base,aa))
        if h%9==0 or h%5==0 or gcd(h,m)>3:continue
        steps+=1
        mod,roots=residues(m,h)
        last=isqrt(bound//m)
        for r in roots:
            for x in range(r or mod,last+1,mod):
                total+=1
                if gcd(x,small)!=1 or (2*m*x*x+15)%h:continue
                rough+=1
                for q in pool:
                    if x%q:continue
                    divisible+=1
                    a=0
                    y=x
                    while y%q==0:
                        y//=q
                        a+=1
                    if y<=q*q:continue
                    assert (2*m*x*x+15)%(h*geometric(q,2*a))
    print(base,lower,upper,'prefixes',steps,'lifts',total,'rough',rough,'divisible',divisible,flush=True)

check((3,7,13,19,283),(4,10,4,10,12),124255,560313)
check((3,7,17,19,53),(10,10,2,10,6),1777902,5338516)
