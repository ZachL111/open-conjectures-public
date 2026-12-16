"""Interval verification of compact-frequency attenuation. Integer arithmetic."""
from functools import lru_cache
from math import factorial

S=10**10
Z=400
W=1000
L=10**4
Y=20000


def odd(x,y,kind):
    # sinh(x/y)/(x/y), sin(x/y)/(x/y), or atanh(x/y).
    assert 0<=x<=4*y and (kind!=2 or 3*x<=y)
    t=S
    out=0
    for j in range(21):
        out+=t if kind!=1 or j%2==0 else -t
        if kind!=2:
            t=t*x*x//(y*y*(2*j+2)*(2*j+3))
        else:
            t=t*x*x*(2*j+1)//(y*y*(2*j+3))
    return out if kind!=2 else out*x//y


def atanh(x,y):
    return odd(x,y,2)


log2=2*atanh(1,3)


@lru_cache(None)
def g(i):
    # half log(1+(i/L)^2)
    a=L*L+i*i
    b=L*L
    h=0
    while a>=2*b:
        b*=2
        h+=1
    return h*log2//2+atanh(a-b,a+b)


sinc=[odd(i,Y,1) for i in range(3*Y+2)]
sinhc=[odd(i,2*Z,0) for i in range(8*Z+1)]
GUARD=5000


def tables(w,v):
    # w/W <= angular parameter <= v/W
    lo,hi=[0],[0]
    for i in range(8*Z):
        # range for angular parameter times x/2
        a=w*i*Y//(2*W*Z)
        b=-(-v*(i+1)*Y//(2*W*Z))
        if b<=3*Y:
            # sinc decreases, sinhc increases
            p=(sinc[b]-GUARD)*w*L//(W*(sinhc[i+1]+GUARD))
            r=(sinc[a]+GUARD)*v*L//(W*(sinhc[i]-GUARD))+1
        else:
            # Approximate sine at midpoint, range reduce using pi.
            j=(a+b)//2
            pi=62832
            h=(j+pi//2)//pi
            e=abs(j-h*pi)
            m=sinc[e]*e//Y
            delta=(b-j+h)*S//Y+GUARD
            p=max(0,m-delta)*L*2*Z//((i+1)*(sinhc[i+1]+GUARD))
            r=(m+delta)*L*2*Z//(i*(sinhc[i]-GUARD))+1
        lo.append(lo[-1]+max(0,g(p)-GUARD))
        hi.append(hi[-1]+g(r)+GUARD)
    return lo,hi


def certify(w,v,qlo,qhi,c,squared):
    # w/W..v/W frequency. qlo/Z..qhi/Z range of m/M.
    lo,hi=tables(w,v)
    # total variation upper bound via lobes
    if v<=W:
        tv=g(-(-v*L//W))+GUARD+S//100
    else:
        tv=g(-(-v*L//W))+GUARD+79*v*S//(100*W)+1
    width=Z//200
    # adaptive rectangle subdivision in u and x
    stack=[(qlo,qhi,0,qhi)]
    while stack:
        a,b,cx,dx=stack.pop()
        if cx>b:continue
        dx=min(dx,b)
        low=lo[a] - (hi[2*dx]-hi[cx]) - (hi[2*b]-hi[a+cx])
        target=c*S
        if squared:target=target*v*v//(W*W)+1
        if low*1000>=(target+1000*tv//200+1)*b:continue
        if max(b-a,dx-cx)<=1:
            return (w,v,a,b,cx,dx,low/(S*b),target/(S*1000),tv/(S*200))
        if b-a>=dx-cx:
            x=(a+b)//2
            stack.extend([(a,x,cx,dx),(x,b,cx,dx)])
        else:
            x=(cx+dx)//2
            stack.extend([(a,b,cx,x),(a,b,x,dx)])
    return None


def verify(u,t,start,end,c,sq):
    stack=[(start,end)]
    count=0
    while stack:
        a,b=stack.pop()
        fail=certify(a,b,u,t,c,sq)
        if fail:
            if b-a<=1:raise ArithmeticError(fail)
            w=(a+b)//2
            stack.extend([(a,w),(w,b)])
        else:count+=1
    print((u,t,start,end,c,sq),count,flush=True)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    verify(300,400,2500,3300,150,False)
    verify(300,400,3300,16000,205,False)
    verify(400,800,600,1000,38,True)
    verify(800,1200,350,1000,100,True)
    verify(1200,1600,300,650,140,True)
    verify(1200,1600,650,1000,108,True)
    verify(400,1600,1000,1500,43,False)
    verify(400,1600,1500,16000,80,False)
