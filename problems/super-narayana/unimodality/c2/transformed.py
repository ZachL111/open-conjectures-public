"""Gaussian intersection transform of the C2 difference. Python 3.9+."""
from functools import lru_cache
from sys import argv


@lru_cache(None)
def g(n,k):
    if not 0 <= k <= n:
        return 0
    if k in (0,n):
        return 1
    return g(n-1,k) + (g(n-1,k-1) << (bits*(n-k)))


@lru_cache(None)
def T(m,i):
    p,r = divmod(g(2*m,m)*g(2*i,i),g(m+i,i))
    if r:
        raise ArithmeticError('T ratio')
    return p


def row(m,t,P,V,y):
    # y denotes twice the offset.
    return sum(T(m,i)*T(m,t-i)*g(P,(P+t+y)//2-i)*g(V,(V-t+y)//2+i)
               for i in range(t+1))


def difference(m,k,l):
    n=m+k+l
    def f(i):
        z,r=divmod(g(2*m,m)*g(n,i)*g(n,i+m),g(n,m))
        if r:
            raise ArithmeticError('F ratio')
        return z
    return f(k)**2-f(k-1)*f(k+1)


def transform(m,k,l):
    r=k+l
    total=0
    for t in range(2*k+1):
        for h in range(max(0,2*k+t-r),k+t//2+1):
            w=2*k+t-h
            for d in range(max(0,2*h-2*t),min(2*h,2*k-t)+1):
                V=2*t-2*h+d
                R=2*k-t-d
                for a in range(max(0,d-h),d//2+1):
                    P=d-2*a
                    scale=g(r,w)*g(w,h)*g(w-h,R)*g(h,d-a)*g(d-a,a)
                    shift=h*(r-w)+m*t-h*d+a*(h-d+a)
                    for x in range(-1,t+d+2):
                        y=2*x-t-d
                        s=shift+x*x+(t+d-x)**2
                        z=scale*row(m,t,P,V,y)*(g(R,k-x)-g(R,k-x-1))
                        if z:
                            if s<0:
                                raise ArithmeticError('negative shift')
                            total+=z << (bits*s)
    return total


@lru_cache(None)
def mask(n):
    return ((((1<<(bits*n))-1)//((1<<bits)-1))<<(bits-1))


def nonnegative(z):
    return z>=0 and not z & mask(1+z.bit_length()//bits)


def check(limit):
    count=check_count=0
    for t in range(limit+1):
        for P in range(t+1):
            for V in range(P,2*t-P+1,2):
                for y in range((t+P)%2,(P+V)//2+1,2):
                    for m in range(limit+1):
                        a=row(m,t,P,V,y)
                        b=row(m,t,P,V,y+2)
                        if not nonnegative(a-b) or not nonnegative(a-(b<<(bits*(2*y+2)))):
                            raise ArithmeticError((m,t,P,V,y))
                        count+=1
    print('Row comparisons:',count,flush=True)
    for n in range(2,min(10,limit)+1):
        for m in range(n-1):
            for k in range(1,(n-m)//2+1):
                l=n-m-k
                if transform(m,k,l)!=difference(m,k,l):
                    raise ArithmeticError((m,k,l))
                check_count+=1
    print('Transform cases:',check_count)


if __name__=='__main__':
    limit=int(argv[1]) if len(argv)>1 else 7
    bits=16*(limit+1)
    check(limit)
