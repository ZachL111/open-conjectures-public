"""Finite identities used in the min(k,l)=2 proof. Uses Python 3.9+."""
from functools import lru_cache


def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def add(a,b):
    size=max(len(a),len(b))
    return trim((x+y) for x,y in zip(a+(0,)*(size-len(a)), b+(0,)*(size-len(b))))


def sub(a,b):
    return add(a,tuple(-x for x in b))


def mul(a,b,*rest):
    z = [0] * (len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return mul(trim(z),*rest) if rest else trim(z)


def bracket(n):
    return (1,)*n


def one_plus(n):
    return (1,) + (0,)*(n-1) + (1,)


@lru_cache(None)
def gaussian(n,k):
    if not 0 <= k <= n:
        return ()
    if k in (0,n):
        return (1,)
    return add(gaussian(n-1,k), (0,)*(n-k)+gaussian(n-1,k-1))


def residual(k):
    shapes=set()
    for t in range(2*k+1):
        for d in range(2*k-t+1):
            for p in range(d%2,d+1,2):
                for v in range(p%2,2*t-p+1,2):
                    for y in range((t+p)%2,(p+v)//2,2):
                        P,V=sorted((p,v))
                        if y+1 < (V-P)//2 and (P,V)!=(0,2*t):
                            shapes.add((t,P,V,y))
    return sorted(shapes)


def check():
    print('Remaining (t,P,V,2y):',residual(2))
    if residual(2)!=[(3,1,5,0),(4,0,4,0),(4,0,6,0)]:
        raise ArithmeticError('range')
    if gaussian(5,2)!=mul(bracket(5),one_plus(2)):
        raise ArithmeticError('t=3')
    g=gaussian(4,2)
    h=mul(one_plus(3),bracket(5))
    for v,N,D,period in [(4,mul(g,g),h,30),(6,mul(one_plus(2),one_plus(2)),one_plus(3),6)]:
        if mul(g,gaussian(v,v//2),D)!=mul(h,gaussian(v,v//2+2),N):
            raise ArithmeticError('ratio')
        r=mul(sub(N,D),bracket(period))
        u=[]
        for i in range(period+1):
            u.append(r[i]-sum(a*u[i-j] for j,a in enumerate(D[1:],1) if j<=i))
        if min(u)<0 or mul(u,D)!=r:
            raise ArithmeticError('kernel')
        print(v, u)


if __name__=='__main__':
    check()
