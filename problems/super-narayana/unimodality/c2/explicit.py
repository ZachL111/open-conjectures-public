"""Finite certificates for transformed Gaussian rows, uniform in m."""
from sys import argv
from functools import lru_cache
from edge2 import gaussian, mul, add, sub, bracket, one_plus, residual


@lru_cache(1024)
def row(t,p,v,y,i):
    def part(i):
        return mul(gaussian(p,(p+t+y)//2-i),gaussian(v,(v-t+y)//2+i))
    return add(part(i),part(t-i)) if 2*i!=t else part(i)


@lru_cache(None)
def denominator(j):
    return mul(one_plus(j),bracket(2*j-1)) if j else (1,)


def times_L(j,p):
    if not j or not p:return p
    a=add(p,(0,)*j+p)
    result=[]
    width=2*j-1
    z=0
    for k in range(len(a)+width-1):
        if k<len(a):z+=a[k]
        if k>=width:z-=a[k-width]
        result.append(z)
    return tuple(result)


def witness(t,p,v,y):
    # y is twice the offset. Pair positive and negative offsets in i.
    # Move the suffix imbalance of the P-row to the previous i.
    proof={}
    for i in range((t+1)//2+1,t+1):
        a=(p+t+y)//2-i
        b=(v-t+y)//2+i
        B=mul(sub(gaussian(p,a+1),gaussian(p,a-y)),gaussian(v,b+1))
        if i==30 and y==1:
            if (t,p,v)==(54,5,17): B=add(B,(0,)*28+(6,))
            if (t,p,v)==(55,4,16): B=add(B,(0,)*25+(8,8))
            if (t,p,v)==(55,4,18): B=add(B,(0,)*34+(274,))
        if B:proof[i]=B
    return proof


def valid(H,n):
    for k,w in enumerate(H):
        if w<0:return False
        a=min(k-1,n-1-k)
        if a>=0 and w<H[a]:return False
    return True


def check(t,p,v,y,r,proof):
    lo=(t+1)//2
    if any(i<=lo or i>t for i in proof):raise ArithmeticError('index')
    for i in range(lo,t+1):
        j=t-i
        g=row(t,p,v,y,i)
        d=row(t,p,v,y+2,i)
        n=(p*p+v*v-2*(y+2)**2-2*(2*i-t)**2)//4
        B=proof.get(i,())
        prev=proof.get(i+1,())
        if B and (len(B)!=n+1 or not valid(B,n+1)):
            raise ArithmeticError('weight')
        if not d and not prev and not B:continue
        L=denominator(j)
        s=max(0,r-(i+1-j))
        q=sub(times_L(j,sub(g,(0,)*r+sub(d,B))),(0,)*s+times_L(i+1,prev))
        if not q:continue
        # Independent certificate check of W / (1-q). The numerator
        # after clearing L is q (a tuple of coefficients). Compute its
        # partial-fraction series by direct division by (1-q)L.
        period=2*j*(2*j-1) if j else 1
        H=[]
        terms=[(a,x) for a,x in enumerate(mul(L,(1,-1))) if a and x]
        for a in range(max(len(q),n+1)+period+1):
            H.append((q[a] if a<len(q) else 0)-
                     sum(c*H[a-b] for b,c in terms if b<=a))
        if not valid(H,n):raise ArithmeticError(('residual',i))


def run(k):
    shapes=residual(k)
    for t,p,v,y in shapes:
        proof=witness(t,p,v,y)
        for r in (0,2*y+2):
            try:
                check(t,p,v,y,r,proof)
            except ArithmeticError as exc:
                raise ArithmeticError((t,p,v,y,r)) from exc
    print('k through',k,'shapes',len(shapes),'certificates checked',2*len(shapes))


if __name__=='__main__':
    for t,p,v,y in [(54,5,17,1),(55,4,16,1),(55,4,18,1)]:
        proof=witness(t,p,v,y)
        for r in (0,4):check(t,p,v,y,r,proof)
    print('Three adjusted shapes checked')
    run(int(argv[1]) if len(argv)>1 else 6)
