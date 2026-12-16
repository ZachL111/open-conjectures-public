"""The compact-frequency calculation from ../compact.py, using m >= 130."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from compact import g, tables, W, Z, S, L, GUARD

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def certify(w,v,qlo,qhi,c,squared):
    # w/W..v/W frequency. qlo/Z..qhi/Z range of m/M.
    lo,hi=tables(w,v)
    # total variation upper bound via lobes
    if v<=W:
        tv=g(-(-v*L//W))+GUARD+S//100
    else:
        tv=g(-(-v*L//W))+GUARD+79*v*S//(100*W)+1
    # adaptive rectangle subdivision in u and x
    stack=[(qlo,qhi,0,qhi)]
    while stack:
        a,b,cx,dx=stack.pop()
        if cx>b:continue
        dx=min(dx,b)
        low=lo[a] - (hi[2*dx]-hi[cx]) - (hi[2*b]-hi[a+cx])
        target=c*S
        if squared:target=target*v*v//(W*W)+1
        if low*1000>=(target+1000*tv//130+1)*b:continue
        if max(b-a,dx-cx)<=1:
            return (w,v,a,b,cx,dx,low/(S*b),target/(S*1000),tv/(S*130))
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


verify(300,400,2500,3300,145,False)
verify(300,400,3300,16000,160,False)
verify(400,800,600,1000,36,True)
verify(800,1200,350,1000,98,True)
verify(1200,1600,300,650,138,True)
verify(1200,1600,650,1000,106,True)
verify(400,1600,1000,1500,41,False)
verify(400,1600,1500,3000,75,False)
verify(400,1600,3000,16000,120,False)
